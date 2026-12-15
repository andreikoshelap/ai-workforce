# Decision log
| ID | Decision | Origin | Status |
|---|---|---|---|
| ADR-001 | Parameterize country | Human | Accepted |
| ADR-002 | Horizontal and vertical scaling | Human | Accepted |
| ADR-003 | Probabilistic estimation | Human | Accepted |
| ADR-004 | YAML configuration, Markdown prompts, JSON/JSONL data | AI | Accepted in principle |
| ADR-005 | Hierarchical Bayesian candidate; baseline first | AI | Provisional |
| ADR-006 | Java/Spring orchestration; optional PyMC | Joint | Provisional |
| ADR-007 | Russian originals and Estonian translations | Joint | Accepted |
| ADR-008 | Weekly threshold and employed denominator | AI | Provisional, verify against evidence |
| ADR-009 | Preserve expanded design rationale as statement of intent, separately from verbatim audit | Human | Accepted |
| ADR-010 | Configuration-driven prompt scalability: one research.yaml as SSOT for reusable templates | Human (principle), AI (design) | Accepted; implementation pending |

- ADR-011: Separate planning, discovery, validation and normalization into four prompt templates; human approval before discovery. Accepted by user; implementation pending.


## ADR-012 — IDE-Based Agent Prototyping
- Date: 2026-12-10
- Origin: Human (IntelliJ IDEA / Codex proposal); AI (workflow design).
- Status: Proposed; user requested documentation. Execution environment not independently verified.
- Decision: Use Codex in IntelliJ IDEA as a temporary research workflow orchestrator, retaining Java/Spring AI as the target architecture.
- Rationale: Direct file access, deterministic template rendering, local JSON validation, Git and run-specific audit artifacts.
- Constraints: Planner only for the first run; no discovery or estimation; preserve inputs, avoid overwrites, stop for human approval. Preserve actual conversations separately from agent-generated logs.
- Evidence: User supplied research-plan.json with status awaiting_approval and requiresHumanApproval=true. This does not constitute approval or proof of the execution environment.
- Consequences: Validate the prototype before implementing Java orchestration; verify runtime audit completeness separately.

## ADR-013 — Independent Evaluation and Feedback Loop
- Date: 2026-12-10
- Status: Accepted by user; manual prototype executed, automation pending.
- Decision: Separate planner generation, methodological review, bounded revision and explicit human approval.
- Inputs: research.yaml, research-plan.json, original research question. Output: research-plan-review.json.
- Rationale: Detect methodological errors beyond syntax and schema checks; preserve traceability. Separate sessions do not guarantee independent errors.
- Gate: No discovery before approval of the revised plan. Revision budget must be configured and approved; no automatic approval.
- First review: approve_with_conditions; discoveryAuthorized=false.

## ADR-014 — Fail-Closed Execution and Input Provenance
- Date: 2026-12-13
- Origin: AI proposal following observed prototype behavior; human approved A1–A6 and the revision budget.
- Status: Adopted in the manual prototype; deterministic implementation pending.
- Decision: Block revision on missing required inputs, ambiguous review selection, unverified linkage or missing approved budget. Never silently substitute a review. Preserve blocked attempts. Human-attested linkage with verified current hashes is permitted as an explicitly qualified exception, not original cryptographic proof.
- Evidence: Experiment 003 attempt 001 returned blocked; attempt 002 returned awaiting_review after explicit selection, human attestation and hash checks. Formal JSON Schema remains unavailable.
- Gate: Three completed revision cycles maximum; blocked preflight does not consume a cycle. One cycle used. Escalate at exhaustion. Separate final plan approval is mandatory; discoveryAuthorized=false.

## ADR-015 — Review Identity and Finding Lifecycle
- Date: 2026-12-13
- Origin: AI proposal following conflicting R01 identifiers in manual and reusable reviews.
- Status: Proposed; contract migration not implemented.
- Decision proposed: Scope finding identifiers to a review identity (reviewId, findingId); maintain explicit predecessor linkage across re-reviews. Only the evaluator confirms resolution; optimizer reports actions, not closure.
- Rationale: Prevent collisions between independent reviews and preserve finding lineage.

## ADR-016 — Deterministic Artifact Management and Run Directory Convention
- Date: 2026-12-13
- Origin: Human requested removal of unnecessary nesting; AI proposed flat naming and manifest-based migration.
- Status: Accepted; migration reported completed by user for japan-2026-001. Java implementation pending.
- Decision: Use flat stage directories, embedding iteration and attempt in names (iNNN, aNNN). Keep input snapshots in a single inputs/ directory per attempt, with unique role-based names and manifest.json. Preserve original bytes, historical paths and blocked attempts; record path mapping and hash verification in migration-log.json. Do not rewrite historical artifacts to fit new paths.
- Mapping: 01-research-planner unchanged; 01-review-manual -> 02-review-manual; experiment-002-independent-iteration-0 -> 03-review-i000; direct files of 01-revision/iteration-001 -> 04-revision-i001-a001; its attempt-002 -> 04-revision-i001-a002. Next stage: 05-re-review-i001 (not executed).
- Responsibility: Java ArtifactManager/orchestrator should perform snapshots, hashing, path resolution, schema validation and iteration bookkeeping; LLM performs methodological analysis. Codex currently combines these roles.
- Evidence limitation: User supplied resulting directory tree, not migration-log.json or manifest contents. Byte preservation and migration hash verification are requirements, not independently verified results.
- Consequences: Resolve historical references through migration mapping; use new paths for future executions. Migration consumes no revision budget and does not approve the plan.

## 2026-12-14 — ADR-012 and ADR-013 clarification (supersedes earlier environment assumptions)

- ADR-012 status: adopted for the prototype. Human operator confirms all experiments used separate Codex sessions in IntelliJ IDEA. Experiment 004 execution log records that environment; exact runtime model identifier unavailable. Java/Spring remains the target orchestrator.
- ADR-013: independent evaluation means separate roles, sessions and explicit artifact-based inputs, not mandatory use of another platform. Reviewer writes its own outputs, never modifies the evaluated plan. Shared filesystem access is not a technical isolation guarantee.
- Experiment 004: R01–R06 resolved, approve recommendation, awaiting_approval, discoveryAuthorized=false. One completed revision of three; two remain. No automatic approval.
- ADR-016: re-review directory 05-re-review-i001 created according to execution report; nine snapshots and seven migration matches reported. Five available artifacts independently hash-matched. ADR-015 remains proposed; finding lineage demonstrated without implementing composite identity.
- Limitations: no formal schema, empirical evidence or exhaustive regression test; original review linkage remains human-attested. Targeted comparison of original and revised plans performed after Experiment 004, not part of that experiment.


## ADR-017 — Bounded Tool Execution and Discovery Policy
- Date: 2026-12-14. Status: Accepted — Prototype; hard runtime enforcement pending.
- Origin: AI proposed separate execution policy; human explicitly approved 40 searches, 60 retrievals, 3 rounds and escalation on exhaustion.
- Decision: Keep research parameters and execution policy separate. Check authorization, input hashes and tool availability before execution. Count failed attempts; stop at any exhausted limit or satisfied criteria. No automatic extension. Preserve actual tool records, coverage and stopping reason.
- Experiment 005: partial; 20 searches, 25 retrievals (5 failed), 3 rounds; 24 candidate records; all 18 dataset/age entries unresolved (D3 optional). Escalation required; laterStagesAuthorized=false. Archive CRC and 8 input + 45 operation hashes independently checked. Hashes establish internal integrity, not external authenticity.
- Limitations: web excerpts rather than original documents; session-level accounting, no guaranteed hard cap, no formal schema, process isolation not attested, incomplete conversation export. No evidence validated.
- Target: deterministic Java orchestrator enforces budgets before calls and records outcomes.

## ADR-018 — Evidence Acquisition Feedback Loop
- Date: 2026-12-14. Status: Accepted — Design, Not Implemented.
- Origin: AI proposed alternatives after partial Experiment 005; human selected variant B and agreed to record it.
- Decision: Validate existing candidates before spending more discovery budget. Validator reports evidence gaps; targeted discovery consumes those gaps only after explicit authorization and an approved budget. Revalidate new candidates while preserving earlier evidence and provenance. Orchestrator controls transitions, cycle limits and escalation; human resolves exhaustion or methodological conflicts. No silent budget reset or scope changes.
- Proposed contract: evidence-gap-report.json, with stable gap identity, dataset and affected dimensions, reason, required evidence, priority, candidate references, suggested queries and resolution state. Contract and cycle budget remain to be designed; validator confirms closure.
- Alternatives: immediate discovery extension (A), rejected in favor of validation-first (B). Benefit: search guided by verified gaps rather than speculative coverage; cost: additional coordination and artifact versioning.
- Gate: design acceptance is not execution authorization. Experiment 006 requires separate permission. Further discovery requires separate budget authorization. If gaps cannot be resolved, report limits/bounds or non-identifiability; never fabricate estimates.

## ADR-021 — Artifact Identity, Path Resolution and Reconciliation

Date: 2026-12-14
Status: Accepted — design; runtime implementation pending.

### Context
Experiment 007 iteration 001 attempt 001 blocked on 65 missing snapshot paths and five changed hashes. Comparison of the original Experiment 006 archive and reconciliation archive confirms relocation of 65 inputs, 32 lineage paths, two script base paths and three dependent hashes. Migration actor and time are unknown.

### Decision
Separate logical artifact identity (producer run, stage, role and version), content identity (SHA-256 of exact bytes), and storage location. A physical snapshot and a reference are distinct storage modes. Each manifest entry declares storage mode, path base, relative path and expected digest. Resolve paths deterministically against the declared base; reject absolute paths, repository escapes and unsafe symlink resolution. Never infer a snapshot prefix or silently fall back to another location. Verify raw bytes, not normalized text. Deduplication may share immutable content but must preserve provenance and availability. Historical manifests and approvals are immutable; relocation produces a new version and reconciliation record with old/new paths and hashes, reasons and dependent changes. A changed approved binding requires explicit human reauthorization. Preserve blocked attempts and use a new attempt identity without resetting consumed budget. Fail closed on missing, ambiguous or mismatched artifacts. Implement resolution and verification in deterministic Java components, not LLM prompts.

### Consequences
Less duplication and explicit provenance, at the cost of manifest versioning and retention management. Existing Experiment 006 versions must be preserved; current reconciliation is not execution approval. ADR-016 is refined, not replaced. No runtime enforcement is claimed.

## ADR-018 — Evidence Acquisition Feedback Loop: Experiment 006 addendum

Status: design accepted; partially exercised. Source assessment and observation classification remain distinct. The validator emitted coverageGaps and rediscoveryRequests; a deterministic builder projected them into a hash-bound gap report. Experiment 006 stopped partial at the round cap; D1/D2 remain unresolved. The return edge from targeted discovery to validation is not yet exercised. Separate stage budgets and explicit authorization remain mandatory. See audit/reviews/experiment006-independent-review.md.

## ADR-020 — Linked Artifact Retrieval Policy

Status: Proposed; not implemented or authorized for execution. Context: Experiment 006 retrieved a catalogue but its linked tables were outside the approved URL scope. Distinguish search, direct retrieval and linked artifact retrieval. Proposed linked retrieval: only explicit links in an authorized retrieved original, same publisher verified (same domain alone is insufficient), depth <= 1 from an approved root, relevant table/questionnaire/methodology, HTTPS only, no credentials or private network targets. Record parent URL, artifact hash, exact link locator, target URL, publisher, depth and outcome. Check redirects individually before following; deny unknown destinations, count each HTTP attempt including failures and redirects against shared retrieval cap. No crawling or guessed URLs. Uncertain publisher or scope: stop and request authorization. No automatic budget extension. Enforce at tool boundary in future Java runtime; IDE counters alone are not enforcement. Existing Experiment 006 authorization is unchanged. Consequence: fewer unnecessary discovery cycles, with auditable bounded traversal; requires explicit policy approval and tests for redirect, depth, scope and budget failures.

## ADR-021 — Artifact Identity, Path Resolution and Reconciliation

Date: 2026-12-14
Status: Accepted — design; runtime implementation pending.

### Context
Experiment 007 iteration 001 attempt 001 blocked on 65 missing snapshot paths and five changed hashes. Comparison of the original Experiment 006 archive and reconciliation archive confirms relocation of 65 inputs, 32 lineage paths, two script base paths and three dependent hashes. Migration actor and time are unknown.

### Decision
Separate logical artifact identity (producer run, stage, role and version), content identity (SHA-256 of exact bytes), and storage location. A physical snapshot and a reference are distinct storage modes. Each manifest entry declares storage mode, path base, relative path and expected digest. Resolve paths deterministically against the declared base; reject absolute paths, repository escapes and unsafe symlink resolution. Never infer a snapshot prefix or silently fall back to another location. Verify raw bytes, not normalized text. Deduplication may share immutable content but must preserve provenance and availability. Historical manifests and approvals are immutable; relocation produces a new version and reconciliation record with old/new paths and hashes, reasons and dependent changes. A changed approved binding requires explicit human reauthorization. Preserve blocked attempts and use a new attempt identity without resetting consumed budget. Fail closed on missing, ambiguous or mismatched artifacts. Implement resolution and verification in deterministic Java components, not LLM prompts.

### Consequences
Less duplication and explicit provenance, at the cost of manifest versioning and retention management. Existing Experiment 006 versions must be preserved; current reconciliation is not execution approval. ADR-016 is refined, not replaced. No runtime enforcement is claimed.


## ADR-018 — Experiment 007 addendum (2026-12-14)
Accepted design, partially exercised. The gap report → human gate → targeted discovery edge was exercised; six candidates returned, G001/G002 remain open, G003 deferred. The return to validation is approved for Experiment 008 but not yet executed. No automatic feedback iteration or budget reset.

## ADR-020 — Approval addendum (2026-12-14)
Accepted — design; authorized only for Experiment 008 under its policy. Maximum linked depth 1 from an authorized root, same verified publisher (domain alone insufficient), explicit link in original artifact, relevant tables/questionnaires/methodology only. HTTPS; reject credentials, private/local/reserved destinations, unsafe redirects, guessed URLs and crawling. Every request including failure or redirect counts against shared 40 retrievals. Redirects require explicit independent scope and safety verification before following; do not follow automatically. Record root and parent IDs, exact parent hash, link locator, target, publisher evidence, depth, outcome and body hash. Unknown scope or publication cutoff: restrict or escalate. No searches. Runtime controller remains future work; no retroactive permission.

## ADR-021 — Experiment 007 addendum (2026-12-14)
Accepted design, prototype exercised. Attempt 001 blocked; authorized reconciliation of 65 paths and five hashes enabled attempt 002, with 98 bindings and 101 physical snapshots. Preserve both attempts. Explicit path bases and storage mode are required; verify exact bytes and canonical repository containment. Historical reference paths resolve against their original declared stage, never the copied manifest directory. No silent fallback or mutation. Java preflight reported, reusable implementation not retained. Production implementation pending.

## ADR-022 — Deterministic Document Parsing and Structured Evidence Extraction
Date: 2026-12-14. Status: Accepted — Design; implementation pending.
Context: Experiment 008 retrieved L1/L2 XLSX and L3 OLE/XLS; legacy cells were not verified. Separate byte integrity, format detection, parsing, extraction and methodological validation.
Decision: Java 21, Maven, Apache POI HSSF/XSSF, JUnit 5 for prototype. Use read-only original bytes, exact SHA-256, format signatures and workbook validation. Preserve sheet/cell coordinates, raw typed values, display format, formula and cached result, merged ranges, labels, units and footnotes. Never evaluate formulas or external links, execute macros, infer missing cells or change evidence classifications. Apply resource limits and fail closed on unsupported/encrypted/malformed input. Parsing is deterministic; LLM remains responsible for methodological interpretation, not runtime extraction. PDF/HTML/CSV adapters deferred. No Spring dependency in prototype.
Consequences: reproducible cell-level evidence; additional format-specific tests and resource controls. Experiment 009 tests this decision offline. Experiment 008 review remains pending; no gap closure or estimation authorized.

## ADR-022 — implementation status addendum (2026-12-14)
Accepted — Prototype exercised, reviewed with findings. Human accepts joint review 008/009 with stated limitations. Java 21/POI HSSF and XSSF perform deterministic extraction; Python still controls preflight and observation verification. Keep original ADR and all historical records. DPR-001–008 remain open. Research track prioritized; no production readiness claim. Experiment 010 authorized for local methodological revalidation only; zero network, no normalization or estimation. ADR-018 loop exercised; ADR-020 bounded retrieval exercised in 008, disabled in 010; ADR-021 remains mandatory.

## Research closure decision — 2026-12-15
Review 010 accepted with findings. Final discovery 011 authorized with 20/30/2/depth 1; G002 primary, G001 secondary, G003 deferred. No further discovery cycles. Final validation requires separate approval. No unsupported estimate.

## 2026-12-15 — Research closure authorization
Independent Review 011 accepted with findings FDR-001–006. Final search exhausted; no new originals. Experiment 012 authorized for two offline assessment passes, no estimation or normalization. ADR-022 remains prototype exercised with findings. Search/retrieval provider separation deferred to future engineering work. Closure pending execution and human review.
