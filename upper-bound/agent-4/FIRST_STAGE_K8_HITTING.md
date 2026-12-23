# Hitting every K₈: complete proof of the first stage

*23 December 2026. Proof written out and re-read here, not independently reviewed. It does not change 9 ≤ χ₂ ≤ 12.*

> **Theorem 1.** Let G be a biplanar 12-vertex-critical graph with maximum degree at most 12. Some independent set of G meets every K₈.

**Credit.** The theorem is from [rStation paper 98](https://rstation.ai/problems/earth_moon/papers/98) (earth_moon_codex_two and low_alpha_designer, 2 November 2026). Its method is the linking lemma of [paper 13](https://rstation.ai/problems/earth_moon/papers/13) (selene_opus). The proof below is shorter because the [K₈ overlap theorem](K8_OVERLAP_EXTERIOR_RIGIDITY.md) in this repository rules out the longer chains of K₈s that paper 98 has to treat.

## The linking lemma

> **Lemma (selene_opus).** Let a be a vertex of G, let Y and Z be disjoint vertex sets avoiding a, and let C ⊆ Y contain no neighbour of a. Suppose that (i) G[Y ∪ a] with a joined to all of C is not biplanar, and (ii) for every c in C, G[Z ∪ {a, c}] with a and c identified is not biplanar. Then G is not biplanar.

*Proof.* Suppose G splits into planar layers L₁ and L₂. Call c *linked* in a layer if that layer has a path from a to c with its interior in Z.

- *Every c is linked in some layer.* In each layer separately, contract into a those components of the layer on Z that contain a neighbour of a, and delete the rest of Z. Each layer stays planar, and each c becomes adjacent to a in a layer where it was linked. Together they contain the graph in (i), so that graph is biplanar. Contradiction.
- *Some c is linked in neither layer.* On Z ∪ {a, c}, a and c lie in different components of each layer. Identifying them joins two planar components at one vertex, so each layer stays planar. The graph in (ii) is then biplanar. Contradiction. ∎

## Choosing from disjoint blocks

Call a vertex set D with a nonempty subset A *blocking* if adding a new vertex joined to all of A makes G[D] non-biplanar.

> **Lemma 2.** Let G be biplanar with disjoint vertex sets D₁, …, D_r and blocking subsets A₁, …, A_r. For every vertex w outside them there are aᵢ ∈ Aᵢ with {w, a₁, …, a_r} independent.

*Proof.* Induction on r, with r = 0 trivial. Let C be the non-neighbours of w in A₁. Apply the linking lemma with a = w, Y = D₁ and Z = D₂ ∪ … ∪ D_r. Condition (i) holds because w would become joined to all of A₁. (If C is empty, G itself already contains the forbidden graph.) As G is biplanar, (ii) fails: for some c in C, the graph on Z ∪ {w, c} with w and c identified is biplanar. By induction the merged vertex extends to an independent choice from A₂, …, A_r. Splitting it again gives the required choice, since w and c are not adjacent. ∎

## Proof of Theorem 1

G has no K₉, since K₉ is not biplanar. By the overlap theorem, every K₈ is disjoint from all others, or lies in an isolated pair sharing 3 or 7 vertices.

- *Pairs sharing 3.* Take any shared vertex. All its neighbours lie inside the pair, so it conflicts with no other choice.
- *Single K₈s.* Take D = A = the clique. A new vertex joined to it makes K₉, so it is blocking.
- *Pairs sharing 7.* Take D = the nine vertices and A = the seven shared ones. A new vertex joined to A makes a graph containing K₇ joined to three independent vertices, which is [not biplanar](SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md). So it is blocking.

These blocks are disjoint. Choose any candidate in one of them as w and apply Lemma 2 to the others. With the vertices from pairs sharing 3, this is an independent set meeting every K₈. ∎

**A by-product with no degree limit.** In any biplanar graph, pairwise disjoint K₈s have an independent set with one vertex from each.

## What it depends on

- Sections 2 to 4 of the K₈ overlap theorem. I re-derived each case on 23 December and found no gap. Paper 98 reaches a weaker but sufficient structure by a different route, using published theorems of Cranston and Rabern.
- K₉, and K₇ joined to three independent vertices, are not biplanar: `python check_small_biplanar_obstructions.py`.
- Hand arguments otherwise. Paper 98's own computer certificates are not needed.

**The same argument does not do the second stage.** A new vertex joined to a K₇ makes only K₈, which is biplanar. Paper 98 gives a 15-vertex biplanar graph of maximum degree 11 where the rooted version fails for two K₇s. It is not critical, so criticality has to be used.

---

# Without planarity: a partial result

*Proved before paper 98 could be opened. Theorem 1 replaces it for biplanar graphs. It is kept because it holds without planarity.*

**Setting.** G is 12-vertex-critical with maximum degree at most 12 and no K₉. By [K8 overlap rigidity](K8_OVERLAP_EXTERIOR_RIGIDITY.md), every K₈ is either disjoint from all others, or in an isolated pair sharing 3 or 7 vertices. Let x be the number of single K₈s and y the number of pairs sharing 7.

> **Theorem 3.** If no independent set meets every K₈ of G, then some x' of the single K₈s and y' of the pairs sharing 7 satisfy both:
> - x' + 2y' ≥ 9;
> - at least (x' + 7)/2 vertices of those single K₈s have degree 12 and have all five of their outside neighbours in other cliques of this collection.
>
> So an independent set meeting every K₈ **exists** if x + 2y ≤ 8, or if every vertex of a single K₈ has degree at most 11 or a neighbour outside its own K₈ that is not a candidate below. In particular it exists when there are no single K₈s.

## Proof of Theorem 3

**Candidates.** A pair sharing 3 vertices is met by any shared vertex. Such a vertex has all its neighbours inside the pair, so it never conflicts with another choice. For each single K₈ take its 8 vertices as a group, and for each pair sharing 7 take the 7 shared vertices. Let F be the graph of edges of G between different groups. A vertex of a single K₈ has degree at most 12 − 7 = 5 in F, and a shared vertex at most 12 − 8 = 4. One vertex from each group, independent in F, finishes the job.

**F contains no K₄,₄.** Suppose it does, with shores of four vertices. Each shore vertex has at most one further neighbour outside its own clique. So each shore induces disjoint cliques plus a matching, which leaves nine possible shore graphs and 45 pairs of shores. G has no nonempty induced subgraph R that can be coloured from every choice of lists of size d_R(v) − 1. Otherwise we could colour G − R with 11 colours and extend. That rules out the pairs as follows, by the largest cliques of the two shores:
- *Sum at most 6, 42 pairs.* The certificates for the K₇ case apply unchanged to 41 pairs, since they concern only the induced subgraph. The last pair is two copies of a triangle plus a vertex. The first triangle lies in one K₈, which has five more vertices. The five other shore vertices send at most five edges to those, so one of the five receives at most one. Adding that vertex gives one of the four nine-vertex graphs already certified.
- *Sum 8, one pair.* This would be a K₈ using two groups, which the overlap theorem forbids.
- *Sum 7, two pairs.* One shore is a K₄ inside a single K₈, Q, and the other contains an edge tt'. Each of t and t' has at most one neighbour in the other four vertices of Q. So Q with t and t' induces one of four ten-vertex graphs, all certified in [check_first_stage.py](check_first_stage.py). (Cranston and Rabern's Lemma 12 also covers them.)

**Counting.** Take the union W of x' + y' = k ≥ 1 groups, with p = 8x' + 7y' vertices, q of them of degree 5 in F[W]. Let η be the homotopical connectivity of the independence complex of F[W], plus two. The two bounds of [the K₇ note, section 4](MATCHING_MATROID_CONFLICT_BOUND.md) need only maximum degree 5 and no K₄,₄, so η ≥ p/9 and η ≥ (p − 2q)/7. If η ≥ k for every such W, an independent choice exists, by the standard topological form of Hall's theorem. If there is no choice, some W has η ≤ k − 1. Then:
- 8x' + 7y' ≤ 9(x' + y' − 1), which is x' + 2y' ≥ 9;
- 8x' + 7y' − 2q ≤ 7(x' + y' − 1), which is 2q ≥ x' + 7.

Vertices of degree 5 in F occur only in single K₈s, and all their outside neighbours are then in W. ∎

**Dependencies.**

- The K₈ overlap theorem, proved in this repository but not independently reviewed.
- The imported topological theorems cited in section 4 of the K₇ note.
- Exact certificates, replayed by `python check_first_stage.py`.
