# Current target: 11 colours

*Set 23 December 2026, updated 24 December. To start a session, use the [next-session prompt](NEXT_SESSION_PROMPT.md). This replaces the October prompt in [authoritative/](../authoritative/README.md), which was for a lower-bound search and is only a historical record.*

**Goal.** Prove that every biplanar graph is 11-colourable. See [routes to nine](routes-to-nine/README.md) for why. A proof of 11 would not lead on to 10 or 9 by the same method.

**Working assumptions, set by the owner on 23 December 2026:**
1. χ₂ = 9.
2. The [preprint of 20 December 2026](https://arxiv.org/abs/2612.33470) by Hongyang Wang, claiming the Borodin–Kostochka conjecture, is correct. We proceed on that basis and do not re-check it. It is not refereed, so results that use it are labelled *conditional on the preprint*.

## Where that leaves the problem

Under assumption 2, **maximum degree 12 is closed**: every biplanar graph with maximum degree at most 12 is 11-colourable ([derivation](delta-twelve/BK_PREPRINT.md)).

**What remains is degree 13 and above.** Let G be a smallest biplanar graph that is not 11-colourable. Call a vertex high if its degree is at least 13 and low otherwise. Let H be the graph on the high vertices. Then:
- G is 12-critical, so every degree is at least 11;
- Σ(12 − d(v)) ≥ 24, so at least 24 vertices have degree 11;
- H is not 3-colourable ([proof](high-degree/README.md), conditional on the preprint);
- if H has exactly four vertices, they are mutually adjacent and one has degree at least 16. If H has exactly five, one has degree at least 15 ([second note](high-degree/FOUR_HIGH_VERTICES.md), conditional on the preprint);
- **if H is 4-colourable, G contains one of two things** ([Theorem 13](high-degree/FOUR_HIGH_VERTICES.md#theorem-13), not using the preprint): an unknown 8-critical graph F, or a low K₈ that sends at least 23 edges to H. If H has at most seven vertices, there is always an F.

**The unknown graph F.** It is an 8-critical graph of low vertices with maximum degree 8, other than C₅[K₃]. It has at least 17 vertices. No such graph is known.
- If H has at most six vertices, F is irregular: its degrees 7 and 8 both occur. Rabern conjectured in 2012 that there is no irregular one ([arXiv:1209.3646](https://arxiv.org/abs/1209.3646), Conjecture 4.5).
- So if he is right, G has five mutually adjacent high vertices or at least seven high vertices.

The case of four high vertices is therefore reduced to a colouring question, but not settled.

## Order of work

1. **The question about large vertices.** Is every biplanar graph 8-colourable if its vertices of degree 10 or more are pairwise nonadjacent? A yes would show that [H is not 4-colourable](high-degree/FOUR_HIGH_VERTICES.md#proposition-14), however many high vertices there are.
   - It is open even for a single such vertex. A counterexample of that kind has at least 18 vertices and contains an unknown 8-critical graph.
   - A counterexample would close this route, so it is worth looking for one. Random searches on up to 20 vertices found none.
2. **Exclude F inside G.** This would settle four high vertices for every degree, and up to seven if H is 4-colourable.
   - C₅[K₃] is [excluded](high-degree/FOUR_HIGH_VERTICES.md#no-low-catlin-graph) for any number of high vertices. Other regular graphs are excluded only for at most six.
   - A vertex with eight neighbours in F has exactly one neighbour in each of the four removed sets. It can change places with it, if that neighbour is low. For regular graphs such exchanges never return to where they started. For irregular ones they can return through a vertex of degree 7. This has not been worked out.
   - With at most four high vertices, G contains [two such graphs that share at least four vertices](high-degree/FOUR_HIGH_VERTICES.md#theorem-6), and [every vertex of degree 11 lies in a low K₈ or in an irregular F](high-degree/FOUR_HIGH_VERTICES.md#theorem-7).
   - The preprint's result says nothing about F: it treats maximum degree 9 directly.
3. **Five mutually adjacent high vertices**, one of degree at least 15. This is the smallest case where H is not 4-colourable. If one of them has degree 13 and there is no irregular F, its nine other neighbours are [adjacent to all five](high-degree/FOUR_HIGH_VERTICES.md#proposition-8).
4. **The low K₈ with many edges to H.** The smallest case has eight high vertices. There each vertex of the K₈ has neighbours of all four colours in every 4-colouring of H ([Theorem 11](high-degree/FOUR_HIGH_VERTICES.md#theorem-11)). Two disjoint K₄s with at most one edge between them are settled, and 186 graphs H are left. In general, [a set that contains ℓ given vertices](high-degree/FOUR_HIGH_VERTICES.md#theorem-12) needs to miss at most 2(ℓ − 1) of the low K₈s.
5. **H that is not 4-colourable, in general.** Nothing is known beyond item 3. Use the two planar layers, since H can be any biplanar graph as far as we know.

**Do not expect three sets to finish the case of four high vertices.** On a biplanar graph with 30 vertices and largest degree 19, no choice of three sets works ([example](high-degree/FOUR_HIGH_VERTICES.md#3-where-the-methods-stop)).

**Stop and rethink if** a 12-chromatic K₉-free graph with e(S) ≤ 6|S| − 12 for every S turns up (counting alone then cannot prove 11), if an unknown 8-critical graph with maximum degree 8 is found (items 1 and 2 then need planarity), or if the preprint is withdrawn or found wrong.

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
| [Independent choice from disjoint K₈s](agent-4/FIRST_STAGE_K8_HITTING.md), also [with several given vertices](high-degree/FOUR_HIGH_VERTICES.md#theorem-12) | Yes |
| Charge counts of agents 2, 3 and 4 written in terms of D and Q | Yes, with high degrees priced in |
| [Degree excess](eight-colours/EXCESS.md) | Two of degree 13, or one of degree 14 |
| [Selection by a matching or star](eight-colours/WEIGHTS.md) | Degree 13 only, under conditions |
| Excluded local configurations (steps 1, 4, 5) | Those certified for arbitrary lists: yes, if the configuration's own vertices have degree at most 12 |
| Step 6 and the two-stage removal | **No.** Each stage relies on the maximum degree falling by one |

So the two-stage plan is a route to this target only. For all degrees, the results in the first three rows are the ones to build on.
