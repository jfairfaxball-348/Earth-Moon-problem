# Current target: 11 colours

*Set 23 December 2026. To start a session, use the [next-session prompt](NEXT_SESSION_PROMPT.md). This replaces the October prompt in [authoritative/](../authoritative/README.md), which was for a lower-bound search and is only a historical record.*

**Goal.** Prove that every biplanar graph is 11-colourable. See [routes to nine](routes-to-nine/README.md) for why. A proof of 11 would not lead on to 10 or 9 by the same method.

**Working assumptions, set by the owner on 23 December 2026:**
1. χ₂ = 9.
2. The [preprint of 20 December 2026](https://arxiv.org/abs/2612.33470) by Hongyang Wang, claiming the Borodin–Kostochka conjecture, is correct. We proceed on that basis and do not re-check it. It is not refereed, so results that use it are labelled *conditional on the preprint*.

## Where that leaves the problem

Under assumption 2, **maximum degree 12 is closed**: every biplanar graph with maximum degree at most 12 is 11-colourable ([derivation](delta-twelve/BK_PREPRINT.md)).

**What remains is degree 13 and above.** Let G be a smallest biplanar graph that is not 11-colourable. Then:
- G is 12-critical, so every degree is at least 11;
- Σ(12 − d(v)) ≥ 24, so at least 24 vertices have degree 11;
- the vertices of degree at least 13 cannot be coloured with three colours among themselves ([proof](high-degree/README.md), conditional on the preprint);
- there are at least five such vertices, or exactly four that are mutually adjacent, with at least three of degree 14 or more and one of degree 15 or more ([four high vertices](high-degree/FOUR_HIGH.md), conditional on the preprint).

## What the session of 23 December found

All new results are hand proofs by one agent. None has been independently reviewed.
- **Three independent sets are not enough.** The method so far removes three independent sets and then applies the preprint. That is impossible for four mutually adjacent high vertices of degree 31 joined to seven disjoint K₄s, a biplanar configuration on 32 vertices. So the three-set method alone cannot finish four high vertices, five, or high vertices that are 4-colourable among themselves. Computer-checked and proved by hand ([Section 3](high-degree/FOUR_HIGH.md)). Whether a 12-critical biplanar graph can contain this pattern is open.
- **A fourth set changes the question.** Suppose some high vertex v leaves the others 3-colourable. This holds for four high vertices, and for five not forming a K₅. Then a smallest counterexample would contain an 8-critical graph of maximum degree 8 with no K₈. That is a counterexample to the Borodin–Kostochka bound at Δ = 8, a degree where such graphs exist, for example C₅[K₃]. This reduction does not use the preprint ([Section 4](high-degree/FOUR_HIGH.md#4-a-fourth-set-reduction-to-maximum-degree-8)).

## Order of work

1. **The degree-8 question from the fourth set.** Use the freedom in choosing the four sets, and the fact that every vertex of the leftover F has degree 11 or 12 in G and a neighbour in each set, to make F 7-colourable. Start with C₅[K₃] as the leftover.
2. **Criticality against the K₄ ∨ 7K₄ pattern.** Show that a 12-critical biplanar graph cannot have four mutually adjacent high vertices whose other neighbours lie in disjoint K₄s. More generally, find which local patterns three sets cannot handle (none below hub degree 31 has been found).
3. **Five mutually adjacent high vertices (K₅)** and 4-colourings of the high vertices with no one-vertex colour class. Neither the fourth set nor the linking lemma covers them yet. Five mutually adjacent vertices have at most 12 common neighbours.
4. **The general case.** Use the two planar layers, since high vertices can induce any biplanar graph as far as we know.

**Stop and rethink if** a 12-chromatic K₉-free graph with e(S) ≤ 6|S| − 12 for every S turns up (counting alone then cannot prove 11), or if the preprint is withdrawn or found wrong.

## Set aside: the earlier plan for maximum degree 12

Needed only if the preprint fails.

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

## Order of work within this plan

1. **Review step 4 line by line**, and compare it with paper 98, Proposition 5, which has a weaker overlap structure by a different proof.
2. **Step 5 with all K₇s disjoint.** This is the simplest unsolved case. Failure needs at least five K₇s and at least four vertices whose neighbours all lie in other K₇s.
3. **Use what the first stage leaves behind.** H is not an arbitrary graph: every vertex of H also has a neighbour in the removed set, and that set can be chosen in many ways. Step 5 so far uses neither fact.
4. **Then the mixed overlap patterns.**

**What cannot work alone.** The planar argument behind step 2 fails for K₇s, by the 15-vertex example in paper 98. Any proof of step 5 must use criticality.

**If G is also a smallest counterexample, more is known.** [All its K₈s are disjoint](delta-twelve/README.md), and [each has at most one vertex of degree 11](low-k8/README.md). These notes have had no outside review, and the proof that no two K₈s share three vertices has not been rechecked at all. H need not be a smallest counterexample, so these facts apply to G only.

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
