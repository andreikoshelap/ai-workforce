# Experiment 006 — independent review addendum

Recommendation: accept with findings, not statistical sufficiency. User agreed to proceed with design and documentation; no new execution authorization.

Saved execution summary: partial; 24 candidates, 41 observations, 3 open gaps; 0/0 searches, 10/60 retrievals (8 HTTP 200, 2 HTTP 404), 2/2 rounds. D1 and D2 have no direct observations; all 17 direct observations are D3 original strata, not harmonized target bands. G001/D1 and G002/D2 cover all six age bands; G003/D3 is optional. The saved gap report arrays match validated evidence and its SHA-256. In this packaging pass ZIP CRC and all 13 output hashes were checked. Earlier review reported builder reproduction; this pass did not rerun it or independently verify every statistic against original documents.

| Finding | Priority | Disposition |
|---|---|---|
| EVR-001 hardcoded builder parameters | Medium | Open: generalize in Java |
| EVR-002 no formal JSON Schema | Medium | Open |
| EVR-003 lineage not semantic verification | High | Open: verify original tables/items |
| EVR-004 composite G002 | Medium | Open: use separate search facets without rewriting gap |
| EVR-005 incomplete conversation export | Medium | Open |
| EVR-006 linked tables outside retrieval allowlist | High | ADR-020 proposed |
| EVR-007 PDF text can omit charts | High | Open: inspect original pages |
| EVR-008 no independent runtime budget controller | Medium | Open |

No normalization, estimation or rediscovery authorized by this review. All historical artifacts remain unchanged.
