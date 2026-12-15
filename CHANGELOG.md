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

## [Unreleased] — 2026-12-14 — Experiment 004

- Independent re-evaluation completed in a separate IntelliJ IDEA / Codex session using the existing reviewer template. R01–R06 resolved; recommendation approve, no open or new findings. One of three revision cycles used.
- Codex reported nine verified snapshots and seven matching migration hashes. Subsequent local verification matched five available artifact hashes and preserved acceptance conditions. Comparison of original and revised plans found unchanged dimensions and methodological risks, with intentional changes to eligibility, denominator and safeguards. This is a targeted comparison, not exhaustive regression testing.
- Clarified ADR-012 and ADR-013: all experiments were performed in separate Codex sessions according to the human operator; independent roles do not imply independent model errors.
- Formal schema, source availability, full runtime audit and original reviewer cryptographic linkage remain unverified. Final human approval and discovery authorization remain pending.


## 2026-12-14 — Experiment 005 and ADR-017/018
- Source Discovery prototype executed for Japan: partial, 24 candidates, 20/40 searches, 25/60 retrievals (5 failed), 3/3 rounds; all 18 coverage entries unresolved, including optional D3. Escalated without a fourth round.
- Archive integrity and 53 manifest hashes checked; no external source authenticity or final evidence validation established.
- ADR-017 accepted for prototype; ADR-018 accepted as design only: validation-first feedback loop with targeted discovery and explicit gates.
- Evidence Validation and additional search not authorized by this documentation update. Formal schema and hard runtime limits remain pending.


## Experiment 006 review / Experiment 007 design

- Record EVR-001–008 and ADR-018 addendum.
- Propose ADR-020; add architecture snapshot v0.4.
- Add reusable targeted discovery prompt and draft bounded policy. No execution.


- 2026-12-14: Experiment 007 accepted with findings; ADR-020 approved, ADR-018/021 addenda, architecture v0.5, Experiment 008 preparation.

## 2026-12-14
- Accepted ADR-022; prepared offline Experiment 009 and architecture v0.6.
- Verified 28 Experiment 008 output hashes and three linked workbook hashes; full independent review pending.

## 2026-12-14
- Accepted joint review 008/009 with findings.
- Updated ADR-022; added architecture v0.7 and offline experiment 010 authorization.
