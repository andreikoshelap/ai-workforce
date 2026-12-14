# Changelog

## [Unreleased] — 2026-12-13

### Added
- Reusable research-plan reviewer and revision prompts; Experiment 002 returned revise (three required revisions, two human decisions, one retain-and-strengthen finding).
- Human decision record for A1–A6 and a maximum of three completed revision cycles, with escalation at exhaustion.
- ADR-014: fail-closed execution and qualified input provenance; ADR-015: proposed review-scoped finding identity; ADR-016: deterministic artifact management and flat run directory convention.

### Changed
- Experiment 003 attempt 001 blocked on missing expected review input, unverified selection/linkage and absent approved budget. Attempt 002 returned awaiting_review; one of three cycles used. Revised plan addresses uncertainty propagation, overlapping users and samples, actual conversation history, approved definitions and per-band discovery coverage.
- Run directory migration reported complete for japan-2026-001: flat stages 01-research-planner, 02-review-manual, 03-review-i000, 04-revision-i001-a001 and 04-revision-i001-a002. Input snapshots flattened with role-based names and manifest.json; migration-log.json reported present. Historical references must resolve via migration mapping.

### Verification and limitations
- Revised plan and revision report supplied; independent re-evaluation remains pending. Original reviewer input digest absent; linkage human-attested and hash-checked.
- Migration tree supplied by user; manifest and migration log contents and byte-level integrity not independently verified.
- Formal JSON Schema and Java ArtifactManager not implemented. ADR-015 remains proposed.
- No final plan approval or Source Discovery authorization. Next stage: 05-re-review-i001.

This changelog starts with the current update; no earlier CHANGELOG.md was available in the working copy. Merge this entry into any existing local changelog rather than replacing its history.
