# AI Workforce Adoption Research Agent — v0.1.2
## Assignment (original Estonian)
Selgita välja, kui palju on 2026. aasta seisuga Jaapanis eri vanusegruppide lõikes täiskasvanuid, kes kasutavad AI-mudeleid pidevalt tööalaselt.
Lisaks lõpptulemusele esita ka kõik kasutatud promptid ja vestlused, mis viisid Sind selle vastuseni.

## Goal
Deliver an evidence-based Estonian report and a reusable country-parameterized research workflow. No empirical estimates have yet been established.
## Design
All agent prompts are intended to be reusable templates driven by a single research.yaml configuration (SSOT), supporting horizontal, vertical and temporal scaling within implemented capabilities.
Discover sources in local languages and English; validate primary evidence; extract denominators, dates, age bands and frequency definitions; harmonize only compatible observations; compute a baseline; consider hierarchical Bayesian inference only if identifiable; independently review; publish report and audit.
Java 21 / Spring Boot / Spring AI are proposed for orchestration; Python/PyMC is an optional statistical module. No infrastructure beyond local execution is required initially.
## Open questions
Define regular use (weekly as provisional, daily as sensitivity scenario), employed versus all adults, self-employment, AI versus generative AI, and age bands. GLOCOM and PERSOL are leads, not verified evidence. Distinguish publication date from survey date and 2026 observations from extrapolations.
## Acceptance criteria
Trace every number to evidence or explicit assumptions; show counts and uncertainty by age, avoid double counting, document missing evidence and all actual prompts/responses. Provide an Estonian report and original plus translated conversation history.
