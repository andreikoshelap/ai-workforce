import java.io.*;
import java.nio.file.*;
import java.security.*;
import java.util.*;
import com.google.gson.*;
import com.google.gson.stream.JsonWriter;
import org.apache.poi.poifs.filesystem.*;
import org.apache.poi.hssf.usermodel.HSSFWorkbook;
import org.apache.poi.xssf.usermodel.*;
import org.apache.poi.ss.usermodel.*;

public class Parser {
    static final Gson JSON = new GsonBuilder().serializeNulls().disableHtmlEscaping().create();
    static final String PRIOR = "runs/japan-2026-001/09-evidence-validation-i001/";
    record Value(CellType type, Object raw) {}
    record Entry(String address, CellType type, Object raw, String formula, Value cached,
                 String formatted, int formatId, String format, String comment) {}
    record Page(String name, List<String> mergedRanges, int physicalCells) {}
    record Document(String artifact, String path, String sha256, String format, List<Page> sheets) {}

    static void require(boolean valid, String reason) throws IOException {
        if (!valid) throw new IOException(reason);
    }

    static Path safe(String name) throws IOException {
        Path root = Path.of("").toRealPath(), path = root;
        for (String part : name.split("/", -1)) {
            require(part.matches("[a-zA-Z0-9._-]+") && !part.equals(".") && !part.equals(".."), name);
            path = path.resolve(part);
            require(!Files.isSymbolicLink(path) && !Files.readAttributes(path,
                java.nio.file.attribute.BasicFileAttributes.class, LinkOption.NOFOLLOW_LINKS).isOther()
                && path.toRealPath().equals(path), name);
        }
        return path;
    }

    static byte[] checked(String name, String hash) throws Exception {
        Path path = safe(name);
        require(Files.size(path) <= 20_000_000, "size limit");
        byte[] bytes = Files.readAllBytes(path);
        require(bytes.length <= 20_000_000 && HexFormat.of().formatHex(
            MessageDigest.getInstance("SHA-256").digest(bytes)).equals(hash), "hash mismatch " + name);
        return bytes;
    }

    static Workbook open(byte[] data) throws IOException {
        var in = new ByteArrayInputStream(data);
        return switch (FileMagic.valueOf(in)) {
            case OOXML -> {
                var book = new XSSFWorkbook(in);
                if (book.isMacroEnabled() || !book.getExternalLinksTable().isEmpty()) {
                    book.close();
                    throw new IOException("macro or external workbook");
                }
                yield book;
            }
            case OLE2 -> {
                try (var fs = new POIFSFileSystem(in)) {
                    var dir = fs.getRoot();
                    require(!dir.hasEntry("EncryptedPackage") && !dir.hasEntry("_VBA_PROJECT_CUR"), "unsupported OLE");
                    // Reject FILEPASS even if POI could unlock it with a default password.
                    try (var stream = dir.createDocumentInputStream(HSSFWorkbook.getWorkbookDirEntryName(dir))) {
                        var records = new org.apache.poi.hssf.record.RecordInputStream(stream);
                        while (records.hasNextRecord()) {
                            records.nextRecord();
                            require(records.getSid() != org.apache.poi.hssf.record.FilePassRecord.sid, "encrypted XLS");
                            if (records.getSid() == org.apache.poi.hssf.record.EOFRecord.sid) break;
                            records.readRemainder();
                        }
                    }
                    yield new HSSFWorkbook(dir, false);
                }
            }
            default -> throw new IOException("unsupported signature");
        };
    }

    static Object raw(Cell c, CellType type) {
        return switch (type) {
            case NUMERIC -> c.getNumericCellValue();
            case STRING -> c.getStringCellValue();
            case BOOLEAN -> c.getBooleanCellValue();
            case ERROR -> Byte.toUnsignedInt(c.getErrorCellValue());
            case BLANK -> null;
            default -> throw new IllegalArgumentException(type.name());
        };
    }

    static Entry entry(Cell c, DataFormatter display) {
        boolean formula = c.getCellType() == CellType.FORMULA;
        boolean absent = formula && c instanceof XSSFCell x && x.getRawValue() == null;
        CellStyle style = c.getCellStyle();
        CellType type = c.getCellType();
        CellType cached = formula && !absent ? c.getCachedFormulaResultType() : null;
        return new Entry(c.getAddress().formatAsString(), type, formula ? null : raw(c,type),
            formula ? c.getCellFormula() : null, cached == null ? null : new Value(cached,raw(c,cached)),
            absent ? null : display.formatCellValue(c), Short.toUnsignedInt(style.getDataFormat()),
            style.getDataFormatString(), c.getCellComment()==null ? null : c.getCellComment().getString().getString());
    }

    static Document extract(String id, String path, String hash, byte[] bytes, JsonWriter out) throws Exception {
        var pages = new ArrayList<Page>();
        var display = new DataFormatter(Locale.US);
        display.setUseCachedValuesForFormulaCells(true);
        int total = 0;
        try (Workbook book = open(bytes)) {
            require(book.getNumberOfSheets()>0, "empty workbook");
            out.name(id).beginObject();
            for (Sheet sheet : book) {
                int start = total;
                out.name(sheet.getSheetName()).beginArray();
                for (Row row : sheet) for (Cell c : row) {
                    require(++total <= 1_000_000, "cell limit");
                    JSON.toJson(entry(c,display), Entry.class, out);
                }
                out.endArray();
                pages.add(new Page(sheet.getSheetName(), sheet.getMergedRegions().stream()
                    .map(r -> r.formatAsString()).toList(), total-start));
            }
            out.endObject();
            return new Document(id,path,hash,book instanceof XSSFWorkbook ? "OOXML/XSSF" : "OLE2/HSSF",pages);
        }
    }

    public static void main(String[] args) throws Exception {
        TimeZone.setDefault(TimeZone.getTimeZone("UTC"));
        Locale.setDefault(Locale.US);
        Path dest = Files.createDirectory(Path.of(args[0]));
        var docs = new ArrayList<Document>();
        var manifest = JsonParser.parseString(Files.readString(safe(PRIOR+"sources/manifest.json"))).getAsJsonObject();
        var ids = new HashSet<>(Set.of("L1","L2","L3"));
        try (var out = JSON.newJsonWriter(Files.newBufferedWriter(dest.resolve("extracted-cells.json")))) {
            out.beginObject();
            for (var item : manifest.getAsJsonArray("files")) {
                var f = item.getAsJsonObject();
                String id = f.get("artifactId").getAsString(), path = f.get("path").getAsString();
                String hash = f.get("responseSha256").getAsString();
                require(ids.remove(id) && path.equals(PRIOR+"sources/"+id+".bin"), path);
                docs.add(extract(id,path,hash,checked(path,hash),out));
            }
            require(ids.isEmpty(),"missing source");
            out.endObject();
        }
        Files.writeString(dest.resolve("parsed-documents.json"), JSON.toJson(docs));
    }
}

