# Gap Report Contract — v1.0 (Experiment 006)

Keep the reusable Evidence Validation v1.0 unchanged. This execution-level extension defines its previously unspecified arrays. All IDs are unique within this validation run; references must resolve. No extra LLM call to build the report.

## validated-evidence.json extensions

`coverageGaps[]` objects require: `gapId` (G001 etc.), `datasetId` (approved plan ID), `affectedAgeGroups` (array of configured labels; empty only for non-age-specific gaps), `gapType` (missing_data, incompatible_population, incompatible_age, incompatible_metric, missing_methodology, missing_uncertainty, unresolved_overlap, access_failure, temporal_mismatch, other), `priority` (high, medium, low), `requiredEvidence` (object with population, frequency, usageContext, description; null for inapplicable or unknown scalars), `reason` (nonempty string), `sourceIds` and `observationIds` (arrays), `resolutionStatus` (open). Do not mark a gap resolved without evidence; this initial report contains open gaps only. D3 is optional; distinguish optional coverage from required D1/D2.

`rediscoveryRequests[]` objects require `requestId` (Q001 etc.), `gapIds` (nonempty array of existing gap IDs), `suggestedSearchQueries` (array of objects with query and language ja/en), `requestedEvidence` (nonempty string). These are suggestions, never executed searches. A gap may have no request if retrieval or human action is needed instead.

## Deterministic output

`evidence-gap-report.json` is an object with `contractVersion: "1.0"`, `researchId`, `runId`, `experimentId: "006"`, `validationStatus`, `validatedEvidenceSha256`, `coverageGaps`, `rediscoveryRequests`, `rediscoveryAuthorized: false`. Copy both arrays exactly, in original order; copy status and researchId from validated evidence. Compute SHA-256 over exact saved bytes. Validate required fields, enums, IDs, references and configured age labels before writing. Do not repair or invent entries silently. On invalid contract, preserve raw output, record error and stop; do not emit a misleading successful report. Empty arrays are valid only when justified by the coverage report. A blocked run is not evidence of complete coverage.

## Coverage and lineage

`coverage-report.json` records every plan dataset × applicable configured age band, required/optional flag, status (direct_supported, restricted, missing, unresolved), observation IDs and reasons. Direct support does not itself authorize normalization. `evidence-lineage.json` maps every observation ID to one or more exact artifact paths, SHA-256, source ID, URL, locator and artifact kind (original_document, publisher_excerpt, other_excerpt). No observation from search snippets alone. Record missing methodology and uncertainty without fabricating values. Retain rejected/incompatible evidence with reasons where actually observed.
