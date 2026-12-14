# Available conversation

User

Execute Experiment 009 — Deterministic Document Parsing Prototype, strictly according to:

runs/japan-2026-001/10-deterministic-document-parsing/execution-prompt.md

Respect ADR-021 and ADR-022.

Perform all fail-closed preflight checks.

Implement the standalone Java 21 document-parser module using Maven, Apache POI HSSF/XSSF and JUnit 5.

Process L1, L2 and L3 locally. Independently verify observations O42–O96.

Use Maven offline mode. Do not download dependencies or make network requests.

Verify deterministic extraction through two independent process executions.

Preserve all historical artifacts.

Do not perform normalization, statistical estimation or evidence reclassification.

Do not create a Git commit.

Assistant progress messages

- I’ll read the execution prompt and both ADRs first, then run the preflight checks before making changes. I’ll keep all work local and use Maven offline.
- The default `java` command points to Java 17. Maven and `JAVA_HOME` both point to JDK 21.0.2, so I’ll use that JDK explicitly. I’ll test offline dependency resolution in a temporary project before creating the module.
- Preflight passed all 64 digest comparisons, including the 30 bindings, 28 prior manifest entries and three source bodies. The offline Maven probe also passed. I’ll now implement extraction and compare each historical locator against the workbook’s raw cells.
- All seven JUnit tests passed. The formula test used a deliberately stale cached result and confirmed the parser returned it without recalculation. I’ll now run the parser in two separate JVMs and compare both output files byte for byte.
- All 55 observations matched on raw value, original label, age and unit. Both JVMs produced identical SHA-256 hashes for the cell data and workbook inventories. L3 contributed 24 sheets to the inventory and no new observations. I’ll recheck the original files and verify the final manifest.

Scope excludes environment metadata, tool traffic, earlier sessions and messages after this file was prepared, including the final response.
