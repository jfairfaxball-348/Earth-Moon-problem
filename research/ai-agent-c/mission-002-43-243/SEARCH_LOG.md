# Search log — 7 Dec 2026

Both original ten-words checked. NetworkX verified both partial pages and all 32 failed single-edge insertions (16 per target), with Kuratowski subgraphs. Boost independently checked the two partial splits at search startup.

Exact nine-colour search: all 15 canonical partitions of the left four-port interface, 5 extendible in each target; all 203 partitions of the six-port right interface, 7 extendible for variant 0 and 6 for variant 1. Complete central search found no compatible assignment in 2672 and 3080 recursion nodes respectively. Outer donor search nodes: 2616086 and 1681611; left 143 each. Unused colour permutation symmetry and independent separator gluing justify exhaustive pruning. No timeout in modular enumeration. A preliminary monolithic search was capped and is not used as evidence.

Six 10000-step Kuratowski-guided transfer/ejection runs, each starting from the pinned 235-edge split. No improvement:

- variant 0 seed 1: 101280 tests; seed 2: 101877; seed 3: 101223.
- variant 1 seed 11: 101529 tests; seed 12: 102193; seed 13: 101711.

Total 609813 planarity tests. Bounded result, not a geometry proof. Subsequent exact face argument excludes variant 1. Variant 0 remains unresolved. Later commit summaries checked; no matching improvement or exclusion located in inspected changes. The repo evolves concurrently.

## Continuation: guard-7 variant

Seeds 21–24, 20,000 steps each, tests 203995/203475/202669/203821 = 813960; no gain. Two bounded Z3 attempts timed out. Exact two-hinge deficit and fan argument excludes full target; verifier executed successfully. See variant-a-proof.md. No ongoing computation.
