# Current target: 11 colours when no vertex has degree above 12

*Set 23 December 2026. To start a session, use the [next-session prompt](NEXT_SESSION_PROMPT.md). This replaces the October prompt in [authoritative/](../authoritative/README.md), which was for a lower-bound search and is only a historical record.*

**Goal.** Prove that every biplanar graph with maximum degree at most 12 is 11-colourable. This does not lower the general bound of 12. It is the first case of 12 → 11, chosen in [routes to nine](routes-to-nine/README.md). Working assumption: χ₂ = 9. A proof of 11 would not lead on to 10 or 9 by the same method.

## The plan and where it stands

Suppose G is a counterexample: 12-vertex-critical, maximum degree 12, no K₉.

| Step | Claim | Status |
| --- | --- | --- |
| 1 | K₈s are disjoint, or in isolated pairs sharing 3 or 7 vertices | Proved. [Sections 2 to 4](agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md) rechecked on 23 December |
| 2 | Some independent set meets every K₈ | **Proved** ([half-page proof](agent-4/FIRST_STAGE_K8_HITTING.md), after [rStation paper 98](https://rstation.ai/problems/earth_moon/papers/98)) |
| 3 | Removing it, enlarged to a maximal independent set, leaves an 11-critical graph H with maximum degree at most 11 and no K₈ | Follows from step 2 |
| 4 | The K₇s of H overlap in a forest pattern | Proved in the repository, [not reviewed](agent-4/RESIDUAL_K7_FOREST.md) |
| 5 | **Some independent set meets every K₇ of H** | **Open.** [Proved for some patterns](agent-4/MATCHING_MATROID_CONFLICT_BOUND.md) |
| 6 | Removing that set too leaves a graph that Cranston–Rabern colours with 9 colours. Total: 11 | Published theorem |

**Step 5 is the whole remaining problem.** It asks for one vertex from each K₇ with no two adjacent, where each vertex has at most five neighbours in other K₇s. General theorems need cliques of ten vertices, and these have seven.

It is also open on rStation. Their nearest work is [paper 99](https://rstation.ai/problems/earth_moon/papers/99), on how large cliques overlap after any maximal independent set is removed.

## Order of work

1. **Review step 4 line by line**, and compare it with paper 98, Proposition 5, which has a weaker overlap structure by a different proof.
2. **Step 5 with all K₇s disjoint.** This is the simplest unsolved case. Failure needs at least five K₇s and at least four vertices whose neighbours all lie in other K₇s.
3. **Use what the first stage leaves behind.** H is not an arbitrary graph: every vertex of H also has a neighbour in the removed set, and that set can be chosen in many ways. Step 5 so far uses neither fact.
4. **Then the mixed overlap patterns.**

**What cannot work alone.** The planar argument behind step 2 fails for K₇s, by the 15-vertex example in paper 98. Any proof of step 5 must use criticality.

**If G is also a smallest counterexample, more is known.** Two notes of 21 and 22 December prove that its K₈s never share seven vertices, and that each has at most one vertex of degree 11. They are `upper-bound/low-k8` and `upper-bound/delta-twelve`, on branch `claude/awesome-hopper-ykr58u` and not merged when this was written. They have had no independent review. H need not be a smallest counterexample, so these facts apply to G only.

**Stop and rethink if** a graph with maximum degree 12, no K₉ and chromatic number 12 turns up (this would also refute the Borodin–Kostochka conjecture), or if step 4 fails review and cannot be repaired.

**Fallback.** The [eight-colours](eight-colours/README.md) drafts attack the same case by exchanging vertices. They do not need step 5.

## What would survive for higher degrees

Read from the stated hypotheses, not re-proved.

| Result | Allows vertices of degree 13 or more? |
| --- | --- |
| [Separator inequality](mixed-cuts/NOTE.md), [nine-neighbour property](eight-colours/README.md), [reachable excess](eight-colours/REACHABLE.md) | Yes |
| [Independent choice from disjoint K₈s](agent-4/FIRST_STAGE_K8_HITTING.md) | Yes |
| Charge counts of agents 2, 3 and 4 written in terms of D and Q | Yes, with high degrees priced in |
| [Degree excess](eight-colours/EXCESS.md) | Two of degree 13, or one of degree 14 |
| [Selection by a matching or star](eight-colours/WEIGHTS.md) | Degree 13 only, under conditions |
| Excluded local configurations (steps 1, 4, 5) | Those certified for arbitrary lists: yes, if the configuration's own vertices have degree at most 12 |
| Step 6 and the two-stage removal | **No.** Each stage relies on the maximum degree falling by one |

So the two-stage plan is a route to this target only. For all degrees, the results in the first three rows are the ones to build on.
