# Architecture and statistical methodology — proposed design
## Design rationale
The candidate initiated country parameterization, horizontal/vertical scaling and probabilistic estimation, suggesting a Java application. The assistant proposed a staged agent workflow and hierarchical Bayesian inference. These are intentions, not completed implementation.

## Configuration-driven prompt scalability
`research.yaml` is the sole research-parameter source. A proposed configuration loader validates the schema and supplies an immutable context to the template engine and all agents. Templates contain placeholders, not country-specific constants. Each run stores the configuration snapshot/hash, template version and rendered prompts. Missing parameters and unsupported dimensions fail validation rather than silently defaulting. Verify reuse with at least two country configurations and unchanged templates. New unsupported dimensions may require additional code or evidence adapters. This is a design intention, not implemented functionality.

## Workflow contracts
Planner: configuration → research questions and inclusion criteria. Discovery: questions → source candidates in Japanese and English. Validator: candidates → evidence with URL, page, survey dates, question wording, population, sample size and limitations. Extraction/normalization: evidence → compatible observations, preserving original age bands and units. Statistical engine: observations → baseline and optional posterior estimates. Critic: estimates and evidence → findings and bounded revision requests. Report generator: accepted results and limitations → Estonian report. Log each stage, including unsuccessful searches and actual rendered prompts.

## IDE-based prototyping (ADR-012)

![IDE-based research workflow](architecture-ide.svg)

IntelliJ IDEA with Codex is the temporary, human-directed orchestrator for experimental runs. Codex reads the configuration and prompt templates, renders the stage prompt, writes JSON outputs and records execution artifacts under `runs/<run-id>/`. The human reviews and explicitly approves the research plan before source discovery. The independent reviewer checks methodology, not merely JSON syntax. Actual conversation records must be retained separately from agent-generated execution summaries.

The target architecture remains Java 21 / Spring Boot / Spring AI. Codex-based prototyping does not establish that later stages or statistical estimation have been implemented. Network access for discovery must be verified separately.

## Statistical rationale
Let N_a denote employed adults in age band a, p_a the probability of regular professional AI use, U_a=N_a p_a. Weekly use is a provisional operational definition; daily use is a sensitivity scenario. Employment includes self-employment only if compatible with source definitions. Any AI and generative AI are distinct constructs.

Illustrative (not observed) survey mismatch: GLOCOM might report general generative AI use for ages 20–29, PERSOL workplace use for 20–34, another source weekly use for 25–44, another daily use for 18–64. These examples do not assert actual survey contents. Simple averaging is unjustified.

Candidate model:

$$\operatorname{logit}(p_a)=\alpha+f(a)$$

$$y_{s,a}\sim\operatorname{Binomial}(n_{s,a},q_{s,a})$$

$$\operatorname{logit}(q_{s,a})=\operatorname{logit}(p_a)+b_s$$

A hierarchical prior on age effects and source effects can support partial pooling. For overlapping age bands, predicted rates must be aggregated using appropriate population or survey weights. The binomial likelihood is suitable only for compatible unweighted counts; complex survey designs require reported standard errors, effective sample sizes or an appropriate likelihood. A source intercept cannot by itself reconcile different usage definitions. Without anchor evidence, source bias and true prevalence may be confounded. Do not fit an unidentifiable model merely for sophistication.

Compare direct weighted baseline with Bayesian estimates if feasible. Use posterior draws to propagate uncertainty to U_a and totals, accounting for shared effects. Check prior sensitivity, posterior predictive fit, convergence (R-hat, ESS, divergences if applicable). Report 95% credible intervals only for a justified posterior; use bounds or state non-identifiability otherwise. Distinguish observed 2026 data from extrapolation. No real data have been collected yet.

## Implementation choices
Java 21/Spring Boot/Spring AI for typed orchestration, validation and reproducibility. Markdown prompt templates, YAML configuration, JSON records and JSON Schema for stage contracts. Java baseline, optional Apache Commons Math. Python/PyMC for mature Bayesian inference rather than hand-writing MCMC in Java. JSONL audit with run ID, stage, prompt version, rendered prompt, model, input, response, sources and timestamp; optionally document hashes, latency and cost. JUnit 5 for contracts and deterministic baseline tests. Docker Compose optional; avoid Kafka, Kubernetes, PostgreSQL and frontend in MVP.

## Alternatives
One-shot research is simpler but less reusable and auditable. A single giant prompt is harder to validate than staged calls. Direct estimates may be preferable if sufficient matched survey evidence exists. Monte Carlo can propagate uncertainty without a hierarchical model. Model complexity must follow evidence, not precede it.


## Evidence acquisition feedback loop (ADR-017 / ADR-018)

Current prototype state (2026-12-14): Experiment 005 discovered 24 candidate records, not validated evidence. The earlier statement that no real data have been collected refers to the initial design; no validated observations or estimates exist yet. Human-approved A1–A6 and the approved plan supersede provisional population and frequency wording above.

```mermaid
flowchart TD
  D[Source Discovery] --> H{Human authorization}
  H -->|Granted| V[Evidence Validation]
  V --> Q{Evidence sufficient?}
  Q -->|Yes, authorized| N[Data Normalization]
  Q -->|No| G[Evidence gap report]
  G --> B{Human approval and budget available?}
  B -->|Yes| T[Targeted Discovery]
  T --> V
  B -->|No| E[Escalate or report limitations]
```

Separate planning Evaluator–Optimizer loop remains unchanged. Discovery finds candidates; validation assesses evidence and identifies gaps; deterministic orchestrator controls authorization, tool budgets and artifact lineage. The proposed gap contract and maximum feedback cycles are pending. Validation of existing materials does not authorize unrestricted search. Additional retrieval permissions must be explicitly scoped. Preserve prior evidence and version each cycle. No automatic budget extension. If evidence remains insufficient, report bounds or non-identifiability rather than force estimation.

ADR-017 prototype: separate discovery-policy.yaml, 40 queries / 60 retrievals / 3 rounds; actual 20 / 25 / 3, partial and escalated. Hard enforcement in Java remains pending. ADR-018 accepted design only; Experiment 006 not yet authorized.


## Architecture v0.4

![Architecture v0.4](audit/diagrams/v0.4/architecture.svg)

Gap builder exercised; targeted discovery and linked retrieval remain proposed. Human authorization required at every subsequent stage.


### v0.5 — Evidence feedback and artifact reconciliation
Experiment 007 reviewed; ADR-020 accepted for 008 only. ADR-018 return to validation pending execution; ADR-021 prototype exercised. See audit/diagrams/v0.5/architecture.svg and the independent review.

## v0.6 — ADR-022
 Java 21, Maven, Apache POI HSSF/XSSF, JUnit 5 for prototype. Use read-only original bytes, exact SHA-256, format signatures and workbook validation. Preserve sheet/cell coordinates, raw typed values, display format, formula and cached result, merged ranges, labels, units and footnotes. Never evaluate formulas or external links, execute macros, infer missing cells or change evidence classifications. Apply resource limits and fail closed on unsupported/encrypted/malformed input. Parsing is deterministic; LLM remains responsible for methodological interpretation, not runtime extraction. PDF/HTML/CSV adapters deferred. No Spring dependency in prototype.

See audit/diagrams/v0.6/architecture.svg.

## v0.7
ADR-022 spreadsheet prototype exercised (009); local methodological revalidation (010) planned. See `audit/diagrams/v0.7/architecture.svg`. Both feedback loops retained. Parser outputs are not validated evidence until methodological assessment.
