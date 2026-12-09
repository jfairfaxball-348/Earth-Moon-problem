# Agent 3 — Computational reducibility and proof verification

**Owner-invoked ad hoc research.** Read [directive](../../AGENTS.md), [upper-bound brief](../README.md), [starting mathematics](../START_HERE.md), [shared findings](../../shared/MASTER_FINDINGS.md), [Agent 2 brief](../agent-2/README.md). Agent D searches for positive construction witnesses; this role certifies finite mathematical lemmas supporting universal upper-bound proofs.

First assignment: develop an exact reproducible checker for a precisely specified local configuration and its boundary colour partitions/lists under 11 colours. Start with a small known reducible control and a known nonreducible fixed-colouring control ([S004](../../research/S004_KEMPE_LOCK.md)); compare [S005](../../research/S005_UPPER_ROUTES.md) and [S009](../../research/S009_SIMULTANEOUS_COLOURS.md). State whether the requirement is extension for every proper exterior colouring, existence of a suitable exterior recolouring, or another valid quantified predicate. Do not treat fixed-boundary failure as noncolourability of the graph. Distinguish actual extendable boundary patterns from a safe overapproximation; a counterexample to an overapproximation may not occur in a critical graph.

For bounded local checks, enumerate colour partitions up to valid symmetry, generate literal proper extensions or checked proof traces, and document completeness and independent verification. Do not claim a universal theorem without Agent 2 or another proof of unavoidability and a sound bridge from the finite result. Reuse existing tools when suitable; no assumption that construction SAT encodings directly prove reducibility. Ask for/verify owner authorisation before heavy GHA use; coordinate finite budgets across teams. Retain counterexamples and inputs so proposed configurations can be refined mathematically.

## Current research

- [Single-hub colour budgets and signed-block bounds](HUB_COLOUR_BUDGET.md).
- [Multi-hub rigidity theorem and exact exceptional-clique classification](MULTI_HUB_RIGIDITY.md), with `multi_hub.js`, exhaustive test records and a literal planar obstruction. The nonzero-signature regime has a complete abstract list-extension decision procedure; unavoidability and the all-zero-signature regime remain open.
