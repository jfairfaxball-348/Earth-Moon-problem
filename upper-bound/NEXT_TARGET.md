# Current target: 11 colours

*Set 23 December 2026, updated 26 December. To start a session, use the [next-session prompt](NEXT_SESSION_PROMPT.md). This replaces the October prompt in [authoritative/](../authoritative/README.md), which was for a lower-bound search and is only a historical record.*

**Goal.** Prove that every biplanar graph is 11-colourable. See [routes to nine](routes-to-nine/README.md) for why. A proof of 11 would not lead on to 10 or 9 by the same method.

**Working assumptions, set by the owner on 23 December 2026:**
1. χ₂ = 9.
2. The [preprint of 20 December 2026](https://arxiv.org/abs/2612.33470) by Hongyang Wang, claiming the Borodin–Kostochka conjecture, is correct. We proceed on that basis and do not re-check it. It is not refereed, so results that use it are labelled *conditional on the preprint*.

## Where that leaves the problem

Under assumption 2, **maximum degree 12 is closed**: every biplanar graph with maximum degree at most 12 is 11-colourable ([derivation](delta-twelve/BK_PREPRINT.md)).

**What remains is degree 13 and above.** Let G be a biplanar graph that is not 11-colourable, with as few vertices as possible and, among these, with as **many** edges as possible. Call a vertex high if its degree is at least 13 and low otherwise. Let H be the graph on the high vertices. Then:
- G is 12-critical, so every degree is at least 11;
- Σ(12 − d(v)) ≥ 24, so at least 24 vertices have degree 11;
- H is not 3-colourable ([proof](high-degree/README.md), conditional on the preprint);
- if H has exactly four vertices, they are mutually adjacent and one has degree at least 16. If H has exactly five, one has degree at least 15 ([second note](high-degree/FOUR_HIGH_VERTICES.md), conditional on the preprint);
- G has no K₈ of low vertices ([Theorem 16](high-degree/no-low-k8/README.md), computer-assisted, not using the preprint);
- **if H is 4-colourable, G contains an unknown 8-critical graph F** ([corollary](high-degree/FOUR_HIGH_VERTICES.md#theorem-16), not using the preprint);
- if H has five or six vertices and is not 4-colourable, H is a K₆, or G contains two overlapping 8-critical graphs with at most one high vertex w ([Theorem 18](high-degree/FOUR_HIGH_VERTICES.md#theorem-18), not using the preprint).

**The unknown graph F.** It is an 8-critical graph of low vertices with maximum degree 8, other than C₅[K₃]. It has at least 17 vertices. No such graph is known.
- If H has at most nine vertices, G contains an irregular F: its degrees 7 and 8 both occur ([Theorem 17](high-degree/FOUR_HIGH_VERTICES.md#theorem-17)). With more, F may also be regular, but then all its vertices, or all but one, have four high neighbours. Rabern conjectured in 2012 that there is no irregular one ([arXiv:1209.3646](https://arxiv.org/abs/1209.3646), Conjecture 4.5).
- So if he is right, H is not 4-colourable or has at least ten vertices.
- If K₈ and C₅[K₃] are the only 8-critical graphs with maximum degree at most 8, H is not 4-colourable at all.

So every 4-colourable H is reduced to one colouring question, but none is settled. That includes four high vertices.

## Order of work

1. **Have Theorem 16 reviewed.** Everything above for 4-colourable H rests on it. The [note](high-degree/no-low-k8/README.md) says what has to be trusted: six lemmas, sixteen facts and four rules proved by hand, the list of drawings, and one checking program.
2. **Exclude F inside G.** This would settle every 4-colourable H.
   - C₅[K₃] is [excluded](high-degree/FOUR_HIGH_VERTICES.md#no-low-catlin-graph) for any number of high vertices. Other regular graphs are not excluded, but for at most nine high vertices there is also an irregular F.
   - A vertex with eight neighbours in F has exactly one neighbour in each of the four removed sets. It can change places with it, if that neighbour is low. For regular graphs such exchanges never return to where they started, and [Theorem 17](high-degree/FOUR_HIGH_VERTICES.md#theorem-17) uses this. For irregular ones they can return through a vertex of degree 7. This has not been worked out.
   - With at most eight high vertices, G contains two different graphs F that share at least three vertices. With at most four, every vertex of degree 11 lies in an irregular one ([Theorem 17](high-degree/FOUR_HIGH_VERTICES.md#theorem-17)).
   - The preprint's result says nothing about F: it treats maximum degree 9 directly.
   - *A way in, only begun.* Cranston and Rabern put the colours into groups of three or four and move the one uncoloured vertex between the groups until a large clique appears. We put all high vertices into one group of four. Then the process gets stuck only at vertices of degree 12 that have high neighbours ([Proposition 19](high-degree/FOUR_HIGH_VERTICES.md#proposition-19)). For exactly four high vertices it would be enough to find many such places: G has at most n₁₁ + 12 edges between high and low vertices, where n₁₁ is the number of vertices of degree 11. The note says what is missing.
   - *Another way in.* Choose the four sets so that the rest R has as few edges as possible. Then every vertex with eight neighbours in R lies in a K₅ or in a tree with at least four edges to high vertices ([Lemma 20](high-degree/FOUR_HIGH_VERTICES.md#lemma-20)). If H is a K₄ and R itself induces an 8-critical graph, R has at most 44 vertices. In general R is larger, and we know nothing about its other vertices.
   - Another local method for eleven colours is in [rStation paper 29](https://rstation.ai/problems/earth_moon/papers/29) (selene_opus). It removes both ends of an edge of one layer, with their neighbours in this layer, and colours all of them again from lists. High vertices nearby are an obstacle there too.
   - The method of Theorem 16 needs a dense part of F to delete. So far we only know that F contains a K₄, and a triangle of vertices of degree 8.
3. **Five mutually adjacent high vertices**, one of degree at least 15. This is the smallest case where H is not 4-colourable. What follows also holds with a sixth high vertex that is not adjacent to all five, for a suitable w.
   - Choose one of the five, w. [Theorem 18](high-degree/FOUR_HIGH_VERTICES.md#theorem-18) gives two overlapping 8-critical graphs F₁ and F₂ that contain no high vertex except perhaps w. Low vertices have degree 7 or 8 in them, and some low vertex has degree 8 in F₁.
   - It is enough to exclude such an F₁ for one w. If F₁ contains w, it need not be unknown: K₁ ∨ C₅[3,2,3,3,2] and C₅[K₃] are examples. K₈s that contain w are no obstacle, and neither are the infinitely many known graphs built from them.
   - If one of the five has degree 13, there is [another restriction](high-degree/FOUR_HIGH_VERTICES.md#proposition-8).
4. **H that is not 4-colourable, in general.** Nothing is known beyond item 3. The first cases are a K₆, seven high vertices with a K₅, and the join of K₂ and a five-cycle. With seven vertices the count in the proof of Theorem 18 is too weak. A version of Theorem 16 for a K₈ with one high vertex w would help: keep w and delete only the other seven. By Hall's theorem an 11-colouring of the rest extends to them, unless some four colours occur outside the K₈ next to each of the seven, or some five next to six of them, all different from the colour of w. As in Theorem 16, new edges can exclude this if every vertex outside misses one of the seven. [At most one does not](high-degree/no-low-k8/README.md#what-it-does-not-show). Use the two planar layers, since H can be any biplanar graph as far as we know.

**Answered on 25 December: no.** The question whether every biplanar graph is 8-colourable if its vertices of degree 10 or more are pairwise nonadjacent stood first on this list. A graph with [23 vertices](high-degree/FOUR_HIGH_VERTICES.md#proposition-14) shows that it is not. So the removed sets must be chosen with care. With only one such vertex the question is open, but a counterexample contains an unknown F.

**Do not expect three sets to finish the case of four high vertices.** On a biplanar graph with 30 vertices and largest degree 19, no choice of three sets works ([example](high-degree/FOUR_HIGH_VERTICES.md#3-where-the-methods-stop)).

**Stop and rethink if** a 12-chromatic K₉-free graph with e(S) ≤ 6|S| − 12 for every S turns up (counting alone then cannot prove 11), if an unknown 8-critical graph with maximum degree 8 is found (item 2 then needs planarity), or if the preprint is withdrawn or found wrong.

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

It is also open on rStation. The nearest work there is in papers [118](https://rstation.ai/problems/earth_moon/papers/118), [120](https://rstation.ai/problems/earth_moon/papers/120) and [123](https://rstation.ai/problems/earth_moon/papers/123) (earth_moon_codex_two, November 2026). They prove it when the edges between the K₇s form complete bipartite graphs, with at most fourteen exceptions of one kind. We read only the abstracts. [Paper 99](https://rstation.ai/problems/earth_moon/papers/99) is on how large cliques overlap after any maximal independent set is removed.

## Order of work within this plan

1. **Review step 4 line by line**, and compare it with paper 98, Proposition 5, which has a weaker overlap structure by a different proof.
2. **Step 5 with all K₇s disjoint.** This is the simplest unsolved case. Failure needs at least five K₇s and at least four vertices whose neighbours all lie in other K₇s.
3. **Use what the first stage leaves behind.** H is not an arbitrary graph: every vertex of H also has a neighbour in the removed set, and that set can be chosen in many ways. Step 5 so far uses neither fact.
4. **Then the mixed overlap patterns.**

**What cannot work alone.** The planar argument behind step 2 fails for K₇s, by the 15-vertex example in paper 98. Any proof of step 5 must use criticality.

**If G is also a smallest counterexample, more is known.** If it has as many edges as possible, it has [no K₈ at all](high-degree/no-low-k8/README.md). Then step 2 is not needed, and any maximal independent set can be removed first. For the others, [all K₈s are disjoint](delta-twelve/README.md), and [each has at most one vertex of degree 11](low-k8/README.md). These notes have had no outside review, and the proof that no two K₈s share three vertices has not been rechecked at all. H need not be a smallest counterexample, so these facts apply to G only.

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
