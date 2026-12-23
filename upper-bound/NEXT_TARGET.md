# Current target: 11 colours when no vertex has degree above 12

*Set 23 December 2026. This replaces the October prompt in [authoritative/](../authoritative/README.md), which was for a lower-bound search and is only a historical record.*

**Goal.** Prove that every biplanar graph with maximum degree at most 12 is 11-colourable. This does not lower the general bound of 12. It is the first case of 12 → 11, chosen in [routes to nine](routes-to-nine/README.md). Working assumption: χ₂ = 9. A proof of 11 would not lead on to 10 or 9 by the same method.

## The plan and where it stands

Suppose G is a counterexample: 12-vertex-critical, maximum degree 12, no K₉.

| Step | Claim | Status |
| --- | --- | --- |
| 1 | K₈s are disjoint, or in isolated pairs sharing 3 or 7 vertices | Proved in the repository, [not reviewed](agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md) |
| 2 | **Some independent set meets every K₈** | **Partly proved** ([first stage](agent-4/FIRST_STAGE_K8_HITTING.md)). Claimed in full by an [external paper](https://rstation.ai/problems/earth_moon/papers/98) we have not read |
| 3 | Removing it, enlarged to a maximal independent set, leaves an 11-critical graph H with maximum degree at most 11 and no K₈ | Follows from step 2 |
| 4 | The K₇s of H overlap in a forest pattern | Proved in the repository, [not reviewed](agent-4/RESIDUAL_K7_FOREST.md) |
| 5 | **Some independent set meets every K₇ of H** | **Open.** [Proved for some patterns](agent-4/MATCHING_MATROID_CONFLICT_BOUND.md) |
| 6 | Removing that set too leaves a graph that Cranston–Rabern colours with 9 colours. Total: 11 | Published theorem |

**Steps 2 and 5 are the whole problem.** Both ask for one vertex from each clique with no two adjacent, where each vertex has at most five neighbours in other cliques. General theorems need cliques of ten vertices, and these have eight and seven.

## Order of work

1. **Settle step 2.** Read and check the external paper. If it fails or stays unavailable, close the remaining case in the first-stage note.
2. **Review steps 1 and 4 line by line.** Everything else rests on them.
3. **Step 5, using planarity.** So far no part of steps 4 and 5 uses the two layers. The simplest unsolved case is H with all its K₇s disjoint: failure needs at least five of them and at least four vertices whose neighbours all lie in other K₇s. Look for a contradiction with the two planar layers there first.

**Stop and rethink if** a graph with maximum degree 12, no K₉ and chromatic number 12 turns up (this would also refute the Borodin–Kostochka conjecture), or if step 1 or 4 fails review and cannot be repaired.

**Fallback.** The [eight-colours](eight-colours/README.md) drafts attack the same case by exchanging vertices. They do not need step 2.

## What would survive for higher degrees

Read from the stated hypotheses, not re-proved.

| Result | Allows vertices of degree 13 or more? |
| --- | --- |
| [Separator inequality](mixed-cuts/NOTE.md), [nine-neighbour property](eight-colours/README.md), [reachable excess](eight-colours/REACHABLE.md) | Yes |
| Charge counts of agents 2, 3 and 4 written in terms of D and Q | Yes, with high degrees priced in |
| [Degree excess](eight-colours/EXCESS.md) | Two of degree 13, or one of degree 14 |
| [Selection by a matching or star](eight-colours/WEIGHTS.md) | Degree 13 only, under conditions |
| Excluded local configurations (steps 1, 2, 4, 5) | Those certified for arbitrary lists: yes, if the configuration's own vertices have degree at most 12 |
| Step 6 and the two-stage removal | **No.** Each stage relies on the maximum degree falling by one |

So the two-stage plan is a route to this target only. For all degrees, the results in the first two rows are the ones to build on.
