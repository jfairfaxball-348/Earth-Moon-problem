# Hitting every K₈: a partial proof that does not use the external paper

*23 December 2026. Draft, not independently reviewed. It does not change 9 ≤ χ₂ ≤ 12.*

The maximum-degree-12 programme starts from an independent set that meets every K₈. Until now the repository took that from an [external paper](https://rstation.ai/problems/earth_moon/papers/98) it could not open. This note proves it in some cases, by carrying the K₄,₄ argument of [MATCHING_MATROID_CONFLICT_BOUND](MATCHING_MATROID_CONFLICT_BOUND.md) over from K₇s to K₈s.

**Setting.** G is 12-vertex-critical with maximum degree at most 12 and no K₉. Planarity is not used. By [K8 overlap rigidity](K8_OVERLAP_EXTERIOR_RIGIDITY.md), every K₈ is either disjoint from all others, or in an isolated pair sharing 3 or 7 vertices. Let x be the number of single K₈s and y the number of pairs sharing 7.

> **Theorem.** If no independent set meets every K₈ of G, then some x' of the single K₈s and y' of the pairs sharing 7 satisfy both:
> - x' + 2y' ≥ 9;
> - at least (x' + 7)/2 vertices of those single K₈s have degree 12 and have all five of their outside neighbours in other cliques of this collection.
>
> So an independent set meeting every K₈ **exists** if x + 2y ≤ 8, or if every vertex of a single K₈ has degree at most 11 or a neighbour outside its own K₈ that is not a candidate below. In particular it exists when there are no single K₈s.

## Proof

**Candidates.** A pair sharing 3 vertices is met by any shared vertex. Such a vertex has all its neighbours inside the pair, so it never conflicts with another choice. For each single K₈ take its 8 vertices as a group, and for each pair sharing 7 take the 7 shared vertices. Let F be the graph of edges of G between different groups. A vertex of a single K₈ has degree at most 12 − 7 = 5 in F, and a shared vertex at most 12 − 8 = 4. One vertex from each group, independent in F, finishes the job.

**F contains no K₄,₄.** Suppose it does, with shores of four vertices. Each shore vertex has at most one further neighbour outside its own clique. So each shore induces disjoint cliques plus a matching, which leaves nine possible shore graphs and 45 pairs of shores. G has no nonempty induced subgraph R that can be coloured from every choice of lists of size d_R(v) − 1. Otherwise we could colour G − R with 11 colours and extend. That rules out the pairs as follows, by the largest cliques of the two shores:
- *Sum at most 6, 42 pairs.* The certificates for the K₇ case apply unchanged to 41 pairs, since they concern only the induced subgraph. The last pair is two copies of a triangle plus a vertex. The first triangle lies in one K₈, which has five more vertices. The five other shore vertices send at most five edges to those, so one of the five receives at most one. Adding that vertex gives one of the four nine-vertex graphs already certified.
- *Sum 8, one pair.* This would be a K₈ using two groups, which the overlap theorem forbids.
- *Sum 7, two pairs.* One shore is a K₄ inside a single K₈, Q, and the other contains an edge tt'. Each of t and t' has at most one neighbour in the other four vertices of Q. So Q with t and t' induces one of four ten-vertex graphs, all certified in [check_first_stage.py](check_first_stage.py). (Cranston and Rabern's Lemma 12 also covers them.)

**Counting.** Take the union W of x' + y' = k ≥ 1 groups, with p = 8x' + 7y' vertices, q of them of degree 5 in F[W]. Let η be the homotopical connectivity of the independence complex of F[W], plus two. The two bounds of [the K₇ note, section 4](MATCHING_MATROID_CONFLICT_BOUND.md) need only maximum degree 5 and no K₄,₄, so η ≥ p/9 and η ≥ (p − 2q)/7. If η ≥ k for every such W, an independent choice exists, by the standard topological form of Hall's theorem. If there is no choice, some W has η ≤ k − 1. Then:
- 8x' + 7y' ≤ 9(x' + y' − 1), which is x' + 2y' ≥ 9;
- 8x' + 7y' − 2q ≤ 7(x' + y' − 1), which is 2q ≥ x' + 7.

Vertices of degree 5 in F occur only in single K₈s, and all their outside neighbours are then in W. ∎

## What it depends on

- The K₈ overlap theorem, proved in this repository but not independently reviewed.
- The imported topological theorems cited in section 4 of the K₇ note.
- Exact certificates, replayed by `python check_first_stage.py`.

## What is left

Collections of at least nine single K₈s (counting each pair sharing 7 twice), with enough vertices whose neighbours all lie in other K₈s of the collection. Planarity is still unused here, and the external paper is reported to use it. The missing gain is small: η ≥ p/8 in place of p/9 would finish this step.
