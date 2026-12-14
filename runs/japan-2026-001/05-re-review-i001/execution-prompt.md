# Experiment 004 — Independent Research Plan Re-evaluation

## Objective

Execute an independent re-evaluation of the revised research plan using the existing reusable reviewer template.

This experiment runs in a separate Codex session with explicit file-based context.

## Execution parameters

- Research ID: japan-ai-adoption-2026
- Run ID: japan-2026-001
- Experiment ID: 004
- Iteration: 1
- Execution environment: IntelliJ IDEA / Codex
- Execution mode: isolated evaluation session

## Input files

Read the following files from the project root:

- `prompts/reviewers/research-plan-reviewer.md`
- `runs/japan-2026-001/01-research-planner/research.yaml`
- `runs/japan-2026-001/04-revision-i001-a002/research-plan.json`
- `runs/japan-2026-001/03-review-i000/research-plan-review.json`
- `runs/japan-2026-001/04-revision-i001-a002/revision-report.json`
- `runs/japan-2026-001/human-decisions.json`
- `runs/japan-2026-001/04-revision-i001-a002/revision-context.json`
- `runs/japan-2026-001/04-revision-i001-a002/revision-response.json`
- `runs/japan-2026-001/migration-log.json`

## Original research question

Selgita välja, kui palju on 2026. aasta seisuga Jaapanis eri vanusegruppide lõikes täiskasvanuid, kes kasutavad AI-mudeleid pidevalt tööalaselt. Lisaks lõpptulemusele esita ka kõik kasutatud promptid ja vestlused, mis viisid Sind selle vastuseni.

## Preflight verification

1. Verify that all required input files exist.
2. Verify research and run identities wherever present.
3. Calculate actual SHA-256 hashes of all inputs.
4. Verify migrated artifact hashes against the migration log wherever applicable.
5. Verify that the revised plan and revision report match the corresponding objects in revision-response.json.
6. Verify that the previous revision completed successfully.
7. Verify approved methodological decisions and revision budget.
8. Verify that the output directory does not already contain experiment artifacts.
9. Stop with a documented blocked status if a mandatory verification fails.

## Template bindings

Bind the four variables of the existing reviewer template:

- `research_config`: complete research.yaml contents.
- `research_question`: original research question above.
- `research_plan`: complete revised research-plan.json contents.
- `review_context`: context constructed from the approved human decisions, previous review and revision report.

The review context must contain:

- runId: japan-2026-001
- iteration: 1
- approvedDecisions: actual approved decisions A1–A6
- policy:
  - maxRevisionCycles: 3
  - completedRevisions: 1
  - remainingRevisionCycles: 2
  - onBudgetExhausted: escalate_to_human
  - requireHumanApproval: true
- previousReview: complete previous independent review
- revisionReport: complete revision report

Save the actual constructed context.

## Independent evaluation

Execute the existing research-plan-reviewer.md template without modifying its instructions or output contract.

- Evaluate the complete revised research plan.
- Reassess all previous findings R01–R06.
- Preserve finding IDs for existing issues.
- Assign new IDs only to genuinely new findings.
- Verify optimizer claims against the actual revised plan.
- Detect methodological regressions.
- Evaluate the application of approved human decisions.
- Verify the bounded revision policy.
- Determine the recommendation according to the existing reviewer contract.

Do not assume that a finding is resolved merely because the optimizer marked it implemented.

## Artifact management

Save all experiment artifacts under:

`runs/japan-2026-001/05-re-review-i001/`

Required artifacts:

- execution-prompt.md
- rendered-prompt.md
- review-context.json
- research-plan-review.json
- execution-log.md
- conversation-history.md
- inputs/manifest.json
- inputs/ — exact snapshots of all input files

Follow ADR-016.

Use a flat input snapshot directory with unique, deterministic filenames. Do not reproduce the original project directory hierarchy inside inputs/.

Record original paths, snapshot paths, artifact roles and actual SHA-256 hashes in the manifest.

Verify snapshot integrity.

Preserve available actual conversation history and explicitly identify unavailable fragments.

## Output validation

- Validate JSON syntax.
- Check required output fields and their types.
- Verify finding ID uniqueness.
- Verify finding lifecycle consistency.
- Verify recommendation consistency with unresolved findings.
- Verify that discoveryAuthorized is false.
- Do not claim formal JSON Schema validation unless an actual schema is available and used.

## Restrictions

- Do not modify the reusable reviewer template.
- Do not modify the revised research plan.
- Do not modify research.yaml.
- Do not modify historical artifacts.
- Do not modify human decisions.
- Do not execute the Optimizer.
- Do not perform Source Discovery.
- Do not estimate AI adoption.
- Do not consume revision budget.
- Do not grant final human approval.
- Do not fabricate metadata.
- Do not overwrite existing files.
- Do not commit automatically.

## Final report

Report:

- Execution status.
- Input integrity verification results.
- Reviewer recommendation.
- Resolved previous findings.
- Remaining open findings.
- New findings.
- Regression findings.
- Revision budget status.
- Validation results and limitations.
- Generated artifact paths.
- Resulting directory tree.

Stop after completing Experiment 004 and wait for human instructions.