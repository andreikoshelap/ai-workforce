# User

Execute Experiment 011 — Final Targeted Discovery, strictly according to:

runs/japan-2026-001/12-final-targeted-discovery/execution-prompt.md

Perform all fail-closed preflight checks.

Respect ADR-018, ADR-020, ADR-021 and ADR-022.

Authorized budget:
- Search queries: 20
- Document retrievals: 30
- Search rounds: 2
- Maximum linked artifact depth: 1

Prioritize G002. Treat G001 as secondary. Keep G003 deferred.

Preserve all historical artifacts, 102 observations and 28 unpromoted candidates.

This is the final discovery cycle.

Do not perform evidence promotion, gap closure, normalization or statistical estimation.

Record all actual prompts, responses, tool operations, retrieved artifacts and limitations for the final research audit.

Do not create a Git commit.

Return control to the human reviewer.

# Assistant updates

I’ll read the execution prompt and check the repository against its preflight requirements before starting any discovery.

The four approval hashes and all 210 input digests match. I’ll now check the historical manifests against their original bases and verify the plan approval chain. No network requests have been made.

All 1,589 local checks passed, including the approved plan, historical manifests, and ADR-021 reconciliation. The built-in search interface doesn’t expose retry or redirect controls. I’ll use a single-request HTTPS client that logs each attempt before dispatch and stops on redirects.

Several search services returned no results or blocked access. Google News surfaced Japanese leads, including the October labour force release and reports that may duplicate prior sources. I’ll check which links reach original documents and keep headline-only leads separate.

The 20 searches are complete. All seven retrievals redirected to a consent page, so I stopped each one before following it. I’ll record the leads as unverified, cross-reference the prior register, and verify the audit files and preservation counts.

# Transcript limits

The execution instruction is reproduced in rendered-prompt.md. Network requests and responses are recorded separately. Local shell transcripts are summarized, not captured verbatim. Later messages including the final reply are absent at sealing.
