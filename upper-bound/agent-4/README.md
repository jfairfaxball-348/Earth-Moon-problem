# Agent 4 — Alternative universal proofs

**Owner-invoked research; no autonomous activation implied.** Read [directive](../../AGENTS.md), [upper-bound brief](../README.md), [starting mathematics](../START_HERE.md), [literature](../../shared/LITERATURE.md). You may target 9 or 10 directly, or improve 12 to 11. Choose independent mathematical approaches rather than duplicate Agent 1 or 2.

Potential starting points: (i) independent sets whose deletion leaves a provably simpler colourable residual; (ii) coordinated colourings of both layers, exploiting actual constraints rather than assuming two four-colourings agree; (iii) graph decompositions, list-extension and algebraic/optimisation methods with a justified ordinary-colouring implication; (iv) extending Szeider's restricted α≤2 theorem by a complete reduction for a new class. A fractional colouring bound alone is not an ordinary colouring bound. Read [S008 no-spare](../../research/S008_NO_SPARE.md), [S009 simultaneous colours](../../research/S009_SIMULTANEOUS_COLOURS.md) and [S010 extension](../../research/S010_SIMULTANEOUS_EXTENSION.md) before proposing generic simultaneous-colouring lemmas.

A first valuable result is a proved new reduction, rigorous extension theorem or counterexample to a plausible universal claim. Be precise about all-order coverage and avoid replacing the task with exhaustive enumeration of arbitrary graph orders. Exchange independently checkable results with both teams.

## Current research and continuation — 9 December 2026

Agent 4 is owner-invoked for the active upper-bound investigations. The target remains eleven colours (or better), with established interval 9 ≤ χ₂ ≤ 12. The maximum-degree-twelve programme uses one hypothetical minimum-order, then minimum-size biplanar 12-critical graph G; do not assume the induced 11-vertex-critical residual H is itself minimum-order among all biplanar graphs.

**Start here for the latest mathematics:** [Matching matroids and conflict bounds](MATCHING_MATROID_CONFLICT_BOUND.md). This contains the exact matroid representation of compatible maximum-matching exposures, Hall capacity identity, K4,4 exclusion, topological selection criteria and closed-neighbourhood inequalities. In particular, pure nontrivial pair forests of total deficiency ≤5 are excluded; arbitrary deficiency is excluded at conflict degree ≤4. The latter also handles arbitrary singleton K7s and up to six isolated six-overlap pairs in mixtures. Neither this nor the previous results proves the universal bound.

| Research dependency | File |
| --- | --- |
| Original K8 isolation, palette rigidity, residual triple-overlap restrictions | [K8 overlap exterior rigidity](K8_OVERLAP_EXTERIOR_RIGIDITY.md), [saturated clique pair palettes](SATURATED_CLIQUE_PAIR_PALETTES.md) |
| Complete residual K7 forest theorem (with imported join classifications) | [Proof](RESIDUAL_K7_FOREST.md), [14 signed bases and transfer checker](check_overlap_forest.py) |
| Dirty pure-pair trees and exact palette propagation | [Single-cross-edge trees](RESIDUAL_SINGLE_CROSS_EDGE_TREES.md) |
| Clean pairs, triangle-root propagation, six-core palettes and compatible alternating pools | [Palette anchors and alternating pools](RESIDUAL_PALETTE_ANCHORS_AND_ALTERNATING_POOLS.md) |
| New conflict-matroid theorem | [Proof](MATCHING_MATROID_CONFLICT_BOUND.md), [K4,4 checker](check_conflict_k44.py), [earlier K5,5 checker](check_conflict_bicliques.py) |

The 23 K5,5, 41 K4,4 join and four exceptional ear coefficients were rechecked directly against the files on main by exact signed coefficient extraction (68/68). Run the portable checkers from this directory using Python 3.10+:
```sh
python check_overlap_forest.py
python check_conflict_bicliques.py
python check_conflict_k44.py
```

**Next mathematical obligation:** prove a stronger all-order bound for the degree-five conflict obstruction, or exploit the unique first-independent-set parents of the closed high-degree candidates. For a pure nontrivial pair-forest obstruction, the rank loss k, candidate pool size p and degree-five count q satisfy 15k/2 ≤ p ≤ 9(k−1) and p−2q ≤ 7(k−1). Thus k≥6 and q≥ceil(k/4+7/2). Keep rank compatibility, actual criticality and arbitrary exterior conflicts explicit. Mixed triple-overlap components and unrestricted singleton/six-overlap mixtures remain open. The two small geometric exclusions K9 and K7 joined to an independent triple have now been independently replayed, with complete triangulation coverage. The external first-stage K8-hitter linking/selection induction still requires verification; do not mark that theorem as internally proved. No heavy hosted jobs are authorised by this handover.

Consult the [master findings](../../shared/MASTER_FINDINGS.md) for concurrent research and avoid duplicating other agents.

**Update, 23 December 2026:** the first stage is now [proved here in full](FIRST_STAGE_K8_HITTING.md). The [current target](../NEXT_TARGET.md) sets the order of work.

## First-stage geometric verification

[Proof, completeness argument and replay](SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md) — [portable checker](check_small_biplanar_obstructions.py). The exact committed source passed 50 nine-vertex and 27,960 ten-vertex complement planarity tests locally (NetworkX 3.6.1). Run `python check_small_biplanar_obstructions.py` without `-O`. The remaining external linking dependency is explicitly documented. The stronger matching-matroid results above already subsume the branching-star formulation.
