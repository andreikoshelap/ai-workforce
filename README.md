# AI Workforce Adoption Research Agent
**v0.1.1 — Statement of Intent / design proposal**

## Motivation
The recruitment assignment asks for the number of adults in Japan regularly using AI models professionally in 2026, broken down by age, and all prompts and conversations leading to the answer. Rather than deliver a one-off web search, the candidate proposes a reusable research workflow. Japan is the first configured case, not a hard-coded dependency.

## Scaling
Horizontal: other countries and local source languages. Vertical: age, occupation, industry, education and frequency. Temporal: reference years and trends. Forecasting is a possible extension, not a current deliverable.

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
