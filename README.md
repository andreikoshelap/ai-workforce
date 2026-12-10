# AI Workforce Adoption Research Agent
**v0.1.2 — Statement of Intent / design proposal**

## Motivation
The recruitment assignment asks for the number of adults in Japan regularly using AI models professionally in 2026, broken down by age, and all prompts and conversations leading to the answer. Rather than deliver a one-off web search, the candidate proposes a reusable research workflow. Japan is the first configured case, not a hard-coded dependency.

## Configuration-Driven Prompt Scalability

**One configuration file. Reusable prompt templates. Multiple research scenarios.**

A central `research.yaml` is the Single Source of Truth (SSOT) for research parameters. All agents consume the same validated configuration; prompt logic is separated from country, year, population, dimensions, metrics and source languages.

- **Horizontal scalability:** different countries and regions.
- **Vertical scalability:** additional demographic, professional and socioeconomic dimensions, such as occupation, industry and education.
- **Temporal scalability:** different reference years and comparable trends.

For supported scenarios, changing only `research.yaml` is intended to be sufficient: no rewriting prompt templates or orchestration code. New unsupported dimensions or data adapters may require implementation changes. Forecasting is a possible extension, not a current deliverable.

```mermaid
flowchart TD
 C[research.yaml  SSOT] --> T[Validated configuration and template engine]
 T --> D[Discovery prompt]
 T --> V[Validation prompt]
 T --> E[Estimation prompt]
 T --> R[Review and reporting prompts]
```

Illustrative template (not yet implemented):

```text
Identify reliable statistical sources for {{country}} concerning regular
professional AI usage in {{reference_year}}, broken down by {{dimension}}.
```

The same template can serve Japan, Estonia or Germany. The template engine must resolve parameters from the actual YAML schema and reject unsupported or missing values. The audit records the configuration version/hash and rendered prompts for each run.

Benefits: DRY, separation of concerns, externalized configuration, consistent agent inputs, maintainability and reproducibility. Japan 2026 is the first configured use case, not a hardcoded scenario.

**Acceptance test:** run the same workflow and unchanged templates with two country configurations; verify that rendered prompts reflect the selected country, year and supported dimensions and that no stale parameters remain. Implementation and tests are pending.

## Architecture
```mermaid
flowchart TD
 C[Research YAML] --> P[Research Planner]
 P --> D[Source Discovery]
 D --> V[Evidence Validation]
 V --> N[Data Extraction and Normalization]
 N --> S[Statistical Engine]
 S --> R[Independent Critic]
 R -->|Bounded revision| D
 R -->|Accepted or limitations documented| F[Report Generator]
 F --> O[Estonian report]
 F --> A[Audit trail]
```
All stages log actual prompts, responses and evidence. The critic uses a separate review context; independence of errors is not guaranteed. Human approval is required for unresolved assumptions.

## Statistical strategy
Start with a transparent baseline U_a = N_a × p_a, where N_a is employed population and p_a the regular professional usage rate for age group a. Survey definitions and denominators must match. Consider a hierarchical Bayesian model to pool sparse age-group evidence and account for source heterogeneity. MCMC is a computational method, not an alternative statistical model. Use credible intervals and sensitivity analysis; do not infer precision from missing sample sizes. See [ARCHITECTURE.md](ARCHITECTURE.md).

## Proposed technology stack
| Component | Choice |
|---|---|
| Orchestration | Java 21, Spring Boot, Spring AI |
| Workflow | Explicit state transitions, bounded review loop |
| Configuration and prompts | YAML, Markdown |
| Contracts | JSON, Java records, JSON Schema |
| Baseline | Java; Apache Commons Math if needed |
| Bayesian inference | Python/PyMC, optional |
| Audit | JSONL and Markdown |
| Tests | JUnit 5; statistical diagnostics and fixtures |
| Packaging | Docker Compose if useful |

No Kafka, Kubernetes, database or frontend is required for the initial PoC. No implementation or empirical estimates exist yet.

## Roadmap
1. Formalize the estimand and definitions.
2. Define prompts and structured contracts.
3. Discover and validate evidence, including GLOCOM and PERSOL as unverified leads.
4. Establish baseline; assess identifiability of Bayesian extension.
5. Implement Java orchestration and audit.
6. Validate and critically review.
7. Deliver Estonian report, methodology, repository and complete bilingual conversation record.

## Documentation
- [Project context](PROJECT_CONTEXT.md)
- [Architecture and statistical rationale](ARCHITECTURE.md)
- [Research configuration](research.yaml)
- [Master prompt draft](MASTER_PROMPT.md)
- [Audit policy](audit/README.md)
- [Decision log](audit/DECISION_LOG.md)
- [Estonian design discussion](audit/translated/001-architecture-discussion.et.md)

The discussion documents are expanded reconstructions, not verbatim transcripts. Complete original messages and translations must be added before submission.

## Evidence acquisition — v0.2.0
Four reusable English prompt templates are available in [prompts/](prompts/README.md). Each consumes the same research.yaml and explicit upstream artifacts. Human approval gates discovery. These are draft contracts; execution and schema validation remain pending.
