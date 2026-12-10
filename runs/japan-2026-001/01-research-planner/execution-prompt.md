# Research Planner — Experimental Run

Execute the first stage of the AI Workforce Adoption Research Agent workflow.

## Execution parameters

- Run ID: japan-2026-001
- Stage: 01-research-planner
- Execution mode: manual-agent-assisted
- Working directory: project root

## Input files

- `research.yaml`
- `prompts/01-research-planner.md`

## Instructions

1. Read both input files completely.
2. Create the directory `runs/japan-2026-001/01-research-planner/`.
3. Save unchanged copies of the input configuration and prompt template in the run directory.
4. Replace the `{{research_config}}` placeholder with the complete contents of `research.yaml`.
5. Save the resulting prompt as `rendered-prompt.md`.
6. Execute the rendered Research Planner prompt.
7. Save the complete structured result as `research-plan.json`.
8. Validate that the generated JSON is syntactically correct.
9. Save this execution instruction as `execution-prompt.md`.
10. Create `execution-log.md` containing the actual execution steps, input files, generated files, validation results, model identifier if available, and unresolved issues.

## Restrictions

- Do not modify the original configuration or prompt templates.
- Do not modify existing project documentation.
- Do not execute subsequent research stages.
- Do not perform internet searches.
- Do not perform statistical estimation.
- Do not invent missing information.
- Do not automatically approve the generated research plan.
- Do not overwrite an existing research run.
- Do not fabricate conversation transcripts or execution logs.

Stop after completing the Research Planner stage.

Present a concise execution summary and wait for human approval.
