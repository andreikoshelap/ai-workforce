# Experiment 003 — Revision retry (attempt 002)

Run ID: japan-2026-001. Revision iteration: 1. Attempt: 2.
Work from project root. Preserve the blocked attempt and all original files.

## Inputs
- prompts/reviewers/research-plan-revision.md
- runs/japan-2026-001/01-research-planner/research.yaml
- runs/japan-2026-001/01-research-planner/research-plan.json
- runs/japan-2026-001/experiment-002-independent-iteration-0/research-plan-review.json
- runs/japan-2026-001/human-decisions.json
- runs/japan-2026-001/01-revision/iteration-001/revision-context.json (historical verification only)

## Original question
Selgita välja, kui palju on 2026. aasta seisuga Jaapanis eri vanusegruppide lõikes täiskasvanuid, kes kasutavad AI-mudeleid pidevalt tööalaselt. Lisaks lõpptulemusele esita ka kõik kasutatud promptid ja vestlused, mis viisid Sind selle vastuseni.

## Execution
1. Read all inputs. Create a new output directory `runs/japan-2026-001/01-revision/iteration-001/attempt-002/`; if it exists, stop without overwriting.
2. Verify identities and compute actual SHA-256 hashes of inputs. Compare plan and review hashes with the decision record and historical runner context. Require explicit human confirmation of review selection and actual reviewed plan version, or independently verifiable original execution evidence plus explicit selection. Do not treat matching hashes from the blocked revision as original reviewer provenance. If missing, stop blocked and report the gap. If human attestation is used, label linkage as human-attested and hash-checked, not original-run cryptographic proof. Do not set runner-confirmed linkage to true if the runner cannot establish it under the template policy.
3. Construct revision-context.json with approvedDecisions, approvedRevisionBudget, iteration=1, and actual runnerVerification. Count completed revisions, not blocked attempts. Check that the approved budget is not exhausted. Preserve the exact input snapshots and approval evidence.
4. Check decisions against research.yaml. Do not silently change configured parameters. If a configuration change is required, propose it and request approval before applying it.
5. Bind all five template inputs (research_config, research_question, research_plan, research_plan_review, revision_context). Save rendered-prompt.md. Execute the template only if preconditions pass. Address every finding in the selected review, scoped to that review; do not merge manual review IDs. Preserve the planner contract, status awaiting_approval and requiresHumanApproval=true.
6. Save revision-response.json and extract revision-report.json; save research-plan.json only for a valid awaiting_review response with a complete revisedPlan. Check JSON syntax, original planner fields/types, finding coverage, and discoveryAuthorized=false. Formal schema validation must be marked not performed if no schema exists. On a preflight block, record actual reasons in a blocked response with revisedPlan=null and no fabricated execution.
7. Save execution-prompt.md, execution-log.md, revision-context.json, actual rendered prompt if rendered, response and report, and available actual conversation history. Record missing artifacts explicitly. Never overwrite the earlier attempt or claim an unexecuted prompt ran.
8. Stop. No source discovery, estimation, independent self-review or final approval.
