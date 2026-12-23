# Four high vertices: what three independent sets can and cannot do

*23 December 2026. Sections 1 and 2 are **conditional on the [preprint](../delta-twelve/BK_PREPRINT.md)**: they use only its degree-9 case (BK9), as the [README](README.md) does. Section 3 is computer-checked and also has a hand proof. Section 4 does not use the preprint, but it rests on repository lemmas that nobody independent has reviewed. All proofs here are hand proofs by one agent and have not been independently reviewed. The proved interval stays 9 ≤ χ₂ ≤ 12.*

**In short.**
- With exactly four high vertices (degree at least 13), mutually adjacent, 11 colours suffice if at most two of them have degree 14 or more, or if all four have degree at most 14 (Proposition 1).
- Three independent sets cannot finish the job in general. If four high vertices of degree 31 are joined to seven disjoint K₄s and to nothing else, no choice of three sets works. The graph K₄ ∨ 7K₄ is biplanar, with 32 vertices (Section 3). So steps B and C of the [prompt](../NEXT_SESSION_PROMPT.md) need a further tool.
- A fourth independent set reduces the four-vertex case, and five high vertices other than K₅, to one question at maximum degree 8. A K₈-free graph of maximum degree at most 8 is left, and it must be shown to be 7-colourable (Section 4). Graphs of maximum degree 8 can need 8 colours without a K₈. Catlin's C₅[K₃] is the only one Cranston and Rabern knew of in 2012.

Earlier, Step A of the prompt rechecked the two proofs in the [README](README.md) by hand and found no gap. That was the same kind of agent, so it is not an independent review.

## Setting and notation

G has no K₉ (every biplanar graph is K₉-free). A vertex is **high** if its degree is at least 13, and every other vertex has degree at most 12. The **excess** of a vertex is ε(h) = d(h) − 12. For the four high vertices H of Sections 2–3:
- U_x is the set of neighbours of x outside H, so |U_x| = 9 + ε(x);
- T is the set of common neighbours of all four outside H, with t = |T|;
- F_x = U_x − T. Each vertex of F_x misses at least one vertex of H − x.

T contains no K₅, since T is complete to H and together they would form a K₉.

## 1. The cores lemma

> **Lemma (cores).** Let J₁, J₂, J₃ be disjoint independent sets. Suppose every high vertex h outside them satisfies
>
> Σᵢ max(1, |N(h) ∩ Jᵢ|) ≥ d(h) − 9, or equivalently Σᵢ (|N(h) ∩ Jᵢ| − 1)⁺ ≥ ε(h).
>
> Then G is 11-colourable (conditional on the preprint). Conversely, any three disjoint independent sets that leave maximum degree at most 9 satisfy this condition.

*Proof.* Let I₁ be a maximal independent set of G − (J₂ ∪ J₃) containing J₁. Let I₂ be a maximal independent set of G − I₁ − J₃ containing J₂, and I₃ a maximal independent set of G − I₁ − I₂ containing J₃. A vertex v left over lies outside J₂ ∪ J₃, so v was a candidate at each of the three steps. Hence v has a neighbour in each Iᵢ, and |N(v) ∩ Iᵢ| ≥ max(1, |N(v) ∩ Jᵢ|).
- A vertex of degree at most 12 drops to degree at most 9.
- A high vertex outside the cores loses at least d(h) − 9 neighbours, by hypothesis.
- High vertices in the cores are removed.

What remains has no K₉ and maximum degree at most 9, so BK9 colours it with 8 colours. The sets I₁, I₂, I₃ use three more. The converse is immediate. ∎

So only the cores matter, and only at the high vertices. A high vertex left in place needs ε(h) **surplus**, meaning neighbours in the cores beyond the first one in each core. This is the condition that `check_four_high.py` tests by SAT.

## 2. Four high vertices

By the [README](README.md), exactly four high vertices must be mutually adjacent, and if all have degree 13 then G is 11-colourable.

> **Proposition 1.** Suppose G has exactly four high vertices and they are mutually adjacent. If at most two of them have degree at least 14, or all four have degree at most 14, then G is 11-colourable (conditional on the preprint).

*Proof.* We find cores in each case.

*Step 1: a vertex x of degree 13 with F_x nonempty.* Take u ∈ F_x and a vertex y ∈ H − x that u misses. Use the cores {y, u} and the other two vertices of H − x singly. Then x has surplus 1 = ε(x). This is the README's first case.

*Step 2: at most two of the four have degree 14 or more.* Then two of them, x and x′, have degree 13. By Step 1 we may assume F_x = F_x′ = ∅. Then U_x = U_x′ = T and t = 10. T has no K₅, so it has two non-adjacent vertices u and v. Let y and y′ be the other two high vertices, and take the cores {y}, {y′} and {u, v}. Both x and x′ see u and v, so each has surplus 1.

*Step 3: all four have degree at most 14.*
- If T contains three independent vertices, take them as one core. If T contains two disjoint non-adjacent pairs, take them as two cores. Every high vertex sees all of T, so each has surplus 2 ≥ ε.
- Otherwise the non-edges inside T contain neither a triangle nor two disjoint pairs. So they all pass through one vertex, and the rest of T is a clique. As T has no K₅, t ≤ 5.
- Then |F_x| = 9 + ε(x) − t ≥ 5 for every x. If some x has degree 13, Step 1 applies.
- So all four have degree 14, and |F_x| ≥ 6. Fix x and write H − x = {p, q, r}.
- Two vertices u, v of F_x can be added to the cores of p, q, r unless they are adjacent and both miss exactly the same single vertex of {p, q, r}. If every pair fails in this way, F_x is a clique whose members all see the same two vertices of {p, q, r}. Those two vertices, x and F_x then form a clique on at least 9 vertices, which is impossible.
- So some pair can be added, and x has surplus 2. ∎

> **Corollary.** Suppose a smallest biplanar graph needing 12 colours has exactly four high vertices. Then at least three of them have degree at least 14, and at least one has degree at least 15 (conditional on the preprint).

**Identical neighbourhoods.** Suppose the four high vertices have the same neighbours, so each of them is adjacent to exactly H ∪ T. Then the method works up to degree 16. This uses biplanarity.
- *An edge bound.* For every S ⊆ T, the graph K₄ ∨ G[S] is biplanar. So 6 + 4|S| + e(S) ≤ 6(|S| + 4) − 12, which gives e(S) ≤ 2|S| + 6.
- *Degree 15.* Then t = 12, and T has three disjoint non-edges, so each vertex has surplus 3.
- *Degree 16.* Then t = 13 and e(T) ≤ 32. Turán's bound α ≥ n/(1 + average degree) gives three independent vertices. The other ten vertices contain two disjoint non-edges, so each vertex has surplus 2 + 1 + 1 = 4.

## 3. Where three independent sets fail: K₄ ∨ 7K₄

**The graph.** Join four "hubs" a, b, c, d (mutually adjacent) to every vertex of seven disjoint copies of K₄. It has 32 vertices and 160 ≤ 6n − 12 = 180 edges, and its largest clique is a K₈. The hubs have degree 31. The other vertices have degree 7 here; in a larger graph they would have four or five more neighbours elsewhere.

**Two planar layers.**
- *Layer 1.* a and b are joined to all 28 clique vertices, listed with each K₄ consecutive. It also contains a Hamiltonian path 1-2-3-4 of each K₄, drawn in the faces between consecutive vertices. c and d sit in a free face, each joined to a and b, and the layer contains ab.
- *Layer 2.* c and d are joined to all 28 clique vertices, listed so that the complementary path 3-1-4-2 of each K₄ is consecutive. It contains those paths and cd.

`check_four_high.py` builds both layers and confirms that they are planar and that their union is exactly K₄ ∨ 7K₄.

> **Proposition 2.** In any graph that contains K₄ ∨ 7K₄, with the four hubs having no other neighbours, no three disjoint independent sets leave every hub removed or of degree at most 9.

*Proof.* Every clique vertex sees every hub. So a set containing a hub contains no clique vertex. A set without hubs has at most one vertex of each K₄, so at most seven clique vertices. At most three hubs can be in the sets, as the hubs are mutually adjacent. If j of them are, a hub left over loses at most j + 7(3 − j) ≤ 21 neighbours, but it needs to lose 31 − 9 = 22. ∎

With six K₄s (hub degree 27) three transversals of the K₄s do work. The script confirms both facts by SAT and agrees with the hand count for 1 to 8 copies.

**What it shows.** It shows the limits of the method only. K₄ ∨ 7K₄ is 8-colourable and not critical, and nothing here says whether a 12-critical biplanar graph can contain it. It does satisfy every local condition known for a smallest counterexample:
- the high vertices form a K₄ and need four colours;
- every other vertex can be given degree 11 or 12;
- no K₉.

Its K₈s, the hubs together with each K₄, pairwise share the four hubs. The [K₈ overlap rules](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md) forbid such sharing only when the shared vertices have degree at most 12.

**Is it the smallest?** Not proved.
- *Lower bound.* Proposition 1 says a failing configuration with exactly four high vertices has three of degree at least 14 and one of at least 15. With identical neighbourhoods the bound is degree 17.
- *Search.* Configurations of the same shape had their common neighbours in disjoint K₄s and their other neighbours in cliques of a single type. None failed below hub degree 31 (25 samples at each degree from 20 to 30), and most failed from 31 on. The 1,000 random configurations outside Proposition 1, with three or four hubs of degree 14 to 20, all passed. This is a search, not a classification.

## 4. A fourth set: reduction to maximum degree 8

> **Proposition 3.** Let G be a smallest biplanar graph that is not 11-colourable, and suppose G[H − v] is 3-colourable for some high vertex v. This holds when there are exactly four high vertices, and when there are five that do not form a K₅. Then there are disjoint independent sets I₁, …, I₄ containing every high vertex such that F = G − (I₁ ∪ … ∪ I₄) has maximum degree at most 8 and no K₈. As χ(G) ≤ 4 + χ(F), F needs 8 colours. So F contains an 8-critical subgraph with maximum degree at most 8 and clique number at most 7: a graph of maximum degree 8 that breaks the Borodin–Kostochka bound.

This does not use the preprint. It uses these repository results, none independently reviewed:
- [CLM-0157](../../catalogue/CLAIMS.md): no K₉ − e whose vertices all have degree at most 12;
- the two-clique list lemma, Section 2 of the [K₈ overlap note](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md);
- the linking lemma in the form of [Lemma 2](../agent-4/FIRST_STAGE_K8_HITTING.md) (selene_opus, [rStation paper 13](https://rstation.ai/problems/earth_moon/papers/13)).

*Proof.* Let C₁, C₂, C₃ be the colour classes of G[H − v], and choose successive maximal independent sets I₁ ⊇ C₁, I₂ ⊇ C₂ and I₃ ⊇ C₃ as in the cores lemma. In R = G − I₁ − I₂ − I₃, every vertex except v has degree at most 9.
- *Overlaps are at least six.* Let two K₈s of R avoid v and share s ≥ 1 vertices. A shared vertex sees the other 15 − s vertices of their union, so 15 − s ≤ 9 and s ≥ 6.
- *Six and seven are excluded.* All 16 − s vertices of the union have degree at most 12 in G. Seven shared vertices would give a K₉ − e, which CLM-0157 excludes. Six are excluded by the two-clique list lemma, which needs only vertex-criticality and degree at most 12 on the union.
- *So these K₈s are disjoint.* Each is blocking, since a vertex joined to all of it would make a K₉.
- *Hitting them.* Lemma 2, applied in the biplanar graph R with w = v, gives an independent set containing v and one vertex of each such K₈. If v already lies in one of I₁, I₂, I₃, use a new isolated vertex as w instead. Let I₄ be a maximal independent set of R containing the chosen vertices other than the new one.
- *What is left.* F = R − I₄ has no K₈: those through v and all the others are met. Every vertex of F had degree at most 9 in R and has a neighbour in I₄, so F has maximum degree at most 8. Brooks' theorem gives χ(F) ≤ 8. If χ(F) ≤ 7 then χ(G) ≤ 11. ∎

**Five high vertices.** If G[H] is not K₅, it is 4-colourable, and five vertices in four colour classes leave a class with one vertex. So Proposition 3 applies. The three-set method still fails in general: add a fifth high vertex far from K₄ ∨ 7K₄.

For K₅, nothing beyond this is settled. One small fact: five mutually adjacent vertices have at most 12 common neighbours. In each layer the edges between them form a planar bipartite graph, so 5t ≤ 2(2(t + 5) − 4) and t ≤ 12.

**Step C (4-colourable high vertices).** The obstruction of Section 3 has its high vertices forming a K₄. So three sets cannot settle C either. Proposition 3 covers every 4-colouring with a one-vertex class. The linking lemma takes a single vertex w, so a fourth class with several vertices is not covered.

## What is left

1. **The degree-8 problem from Proposition 3.** Show that the four sets can be chosen so that F is 7-colourable, for instance by swapping a vertex of F with its only neighbour in one of the sets. Catlin's C₅[K₃] is the test case. If it is the 8-critical part of F, its 15 vertices have degree 12 in G and exactly one neighbour in each Iᵢ.
2. **Criticality against the obstruction.** Can a 12-critical biplanar graph contain four mutually adjacent high vertices whose other neighbours all lie in disjoint K₄s? For identical neighbourhoods, G is 11-colourable if and only if G − H has an 11-colouring using at most 7 colours on T.
3. **The gap in hub degree.** Between the bounds of Proposition 1 and 31, find the smallest failing configuration, or prove the method works below 31.
4. **K₅ of high vertices**, and 4-colourings with no one-vertex class.

## Replay

```
python check_four_high.py all     # about a minute in the repository's .venv
```

It checks the layers of K₄ ∨ kK₄ for k ≤ 8, and finds by SAT that three suitable sets exist for k ≤ 6 and not for k = 7 or 8, matching the hand count. It then tests Proposition 1 on 2,000 random configurations within its hypotheses (half random, half structured), all of which pass. A negative control has 200 high-degree structured configurations, and 114 of them fail, so the test can detect failure. Last comes the scan behind "none failed below 31". Every solution the solver returns is re-checked without the solver. The random tests probe the hand proof but do not prove it.
