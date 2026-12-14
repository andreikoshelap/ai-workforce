import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.Test;
import org.apache.poi.ss.usermodel.*;
import org.apache.poi.xssf.usermodel.XSSFWorkbook;
import org.apache.poi.hssf.usermodel.HSSFWorkbook;
import java.io.*;
import java.util.Locale;

class ParserTest {
    byte[] fixture(Workbook book) throws Exception {
        try (book; var data = new ByteArrayOutputStream()) {
            var row = book.createSheet().createRow(0);
            row.createCell(0).setCellValue(" text ");
            row.createCell(1).setCellValue(true);
            row.createCell(2).setCellValue(3.25);
            row.createCell(3).setCellErrorValue(FormulaError.NA.getCode());
            row.createCell(5,CellType.BLANK);
            var c = row.createCell(6);
            c.setCellFormula("2+2");
            c.setCellValue(99);
            book.write(data);
            return data.toByteArray();
        }
    }

    @Test void signatures() throws Exception {
        try (var a = Parser.open(fixture(new HSSFWorkbook()));
             var b = Parser.open(fixture(new XSSFWorkbook()))) {
            assertInstanceOf(HSSFWorkbook.class,a);
            assertInstanceOf(XSSFWorkbook.class,b);
        }
    }

    @Test void typedCells() throws Exception {
        try (var book = Parser.open(fixture(new HSSFWorkbook()))) {
            var row = book.getSheetAt(0).getRow(0);
            Object[] expected = {" text ",true,3.25,42};
            for (int i=0;i<4;i++) {
                Cell c = row.getCell(i);
                assertEquals(expected[i], Parser.entry(c,new DataFormatter(Locale.US)).raw());
            }
        }
    }

    @Test void staleCache() throws Exception {
        try (var book = Parser.open(fixture(new XSSFWorkbook()))) {
            var display = new DataFormatter(Locale.US);
            display.setUseCachedValuesForFormulaCells(true);
            var e = Parser.entry(book.getSheetAt(0).getRow(0).getCell(6),display);
            assertEquals("2+2",e.formula());
            assertEquals(99.0,e.cached().raw());
            assertEquals("99",e.formatted());
        }
    }

    @Test void missingVersusBlank() throws Exception {
        try (var book = Parser.open(fixture(new XSSFWorkbook()))) {
            var row = book.getSheetAt(0).getRow(0);
            assertNull(row.getCell(4));
            assertEquals(CellType.BLANK,row.getCell(5).getCellType());
        }
    }

    @Test void malformed() {
        assertThrows(IOException.class,()->Parser.open(new byte[64]));
        assertThrows(Exception.class,()->Parser.open(new byte[]{80,75,3,4,0,0,0,0}));
    }

    @Test void hashMismatch() {
        assertTrue(assertThrows(IOException.class,()->Parser.checked("pom.xml","0".repeat(64)))
            .getMessage().startsWith("hash mismatch"));
    }

    String serialize(byte[] data) throws Exception {
        var text = new StringWriter();
        try (var out = Parser.JSON.newJsonWriter(text)) {
            out.beginObject();
            Parser.extract("test","test","test",data,out);
            out.endObject();
        }
        return text.toString();
    }

    @Test void deterministic() throws Exception {
        var data = fixture(new HSSFWorkbook());
        assertEquals(serialize(data),serialize(data));
    }
}
