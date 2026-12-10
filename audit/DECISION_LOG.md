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
