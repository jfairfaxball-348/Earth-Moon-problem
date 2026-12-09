# Agent 3 — Computational reducibility and proof verification

**Owner-invoked ad hoc research.** Read [directive](../../AGENTS.md), [upper-bound brief](../README.md), [starting mathematics](../START_HERE.md), [shared findings](../../shared/MASTER_FINDINGS.md), [Agent 2 brief](../agent-2/README.md). Agent D searches for positive construction witnesses; this role certifies finite mathematical lemmas supporting universal upper-bound proofs.

First assignment: develop an exact reproducible checker for a precisely specified local configuration and its boundary colour partitions/lists under 11 colours. Start with a small known reducible control and a known nonreducible fixed-colouring control ([S004](../../research/S004_KEMPE_LOCK.md)); compare [S005](../../research/S005_UPPER_ROUTES.md) and [S009](../../research/S009_SIMULTANEOUS_COLOURS.md). State whether the requirement is extension for every proper exterior colouring, existence of a suitable exterior recolouring, or another valid quantified predicate. Do not treat fixed-boundary failure as noncolourability of the graph. Distinguish actual extendable boundary patterns from a safe overapproximation; a counterexample to an overapproximation may not occur in a critical graph.

For bounded local checks, enumerate colour partitions up to valid symmetry, generate literal proper extensions or checked proof traces, and document completeness and independent verification. Do not claim a universal theorem without Agent 2 or another proof of unavoidability and a sound bridge from the finite result. Reuse existing tools when suitable; no assumption that construction SAT encodings directly prove reducibility. Ask for/verify owner authorisation before heavy GHA use; coordinate finite budgets across teams. Retain counterexamples and inputs so proposed configurations can be refined mathematically.

## Current research

- [Single-hub colour budgets and signed-block bounds](HUB_COLOUR_BUDGET.md).
- [Multi-hub rigidity theorem and exact exceptional-clique classification](MULTI_HUB_RIGIDITY.md), with `multi_hub.js`, exhaustive test records and a literal planar obstruction. The nonzero-signature regime has a complete abstract list-extension decision procedure; unavoidability and the all-zero-signature regime remain open.

## Latest handover — signed conservation and interacting closures

The current work continues one fixed minimum-order, then edge-minimal, hypothetical non-11-colourable biplanar graph. Established interval remains 9 <= chi_2 <= 12.

- [Rainbow locks and low-neighbour capacity](RAINBOW_LOCKS_AND_LOW_CAPACITY.md): exact local lock and neighbourhood excess constraints.
- [Closed-star exterior rigidity](CLOSED_STAR_EXTERIOR_RIGIDITY.md): balanced Kempe components, saturated exterior cliques, and overlap-aware attachment charge.
- [Partial-rim signed conservation](PARTIAL_RIM_SIGNED_CONSERVATION.md): exact signed palette conservation and edge-critical support coverage.
- [Dirty-rim coverage and mixed closure packing](DIRTY_RIM_COVERAGE_AND_MIXED_CLOSURE_PACKING.md): exact clique-support 2-SAT, cycle separation, joint defect budget; [checker](dirty_rim_2sat.cpp).
- [Signed singleton transfer and odd-rim contacts](SIGNED_TRANSFER_AND_ODD_RIM_CONTACTS.md): active transfer, four-colour stability, legal late reductions, cycle waves, odd contact parity; [checker](check_signed_transfer.py), replayed successfully.
- **[General signed batch transfer](GENERAL_SIGNED_BATCH_TRANSFER.md)**: arbitrary ordinary admissible batches carry all-colourings signed invariants by an explicit rational coefficient matrix, with new forced-rainbow boundary sets. Common-domain merging is proved for mutually containing seed closures; merely overlapping closures and arbitrary restricted odd-rim colouring families remain open. Section 6 gives an analytic unit-coefficient proof excluding all-odd-gap odd--odd matching contacts of size >=3, complementary to [Agent 2's stronger all-parity contact forest](../agent-2/ALL_WHEEL_CONTACT_FOREST.md).
- [Exact batch-transfer checker](check_batch_transfer.js): 25,944 labelled list grids checked against the entire invariant-weight space, plus 1,247 unit witnesses across 283 odd contact supports. Run with `node check_batch_transfer.js`. Earlier control: `python check_signed_transfer.py`.

Latest proof commit: [dc4883c](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/dc4883cfc5a05dc8479356e1f30e7d38ef027346). Checker commit: [94cd55e](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/94cd55ec6db7d5ef453bb61c6c9e0e03e147d4b9).

Next obligation: apply vector transfer through ordinary canonical batch closures to force a legal late planar reduction or overlap-safe charge, not simply accumulate more local conditions. Two adjacent low seed invariants become opposites after merging, so count independent constraints rather than seeds blindly. Restricted colouring domains need separate lifting/saturation proofs. Do not infer the universal four-unit-per-seed inequality from the batch theorem.
