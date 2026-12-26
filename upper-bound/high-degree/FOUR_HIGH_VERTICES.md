# Few vertices of high degree

*24 December 2026, extended on 26 December. Continues [the first note](README.md). **Not independently reviewed.** The proved interval stays 9 ≤ χ₂ ≤ 12.*

Throughout, G is a biplanar graph that needs 12 colours and has as few vertices as possible. So G is 12-critical, every degree is at least 11, and at least 24 vertices have degree 11. A vertex is **high** if its degree is at least 13 and **low** otherwise. H is the set of high vertices, and "low" graphs consist of low vertices of G.

"8-critical" means that the chromatic number is 8 and that deleting any vertex lowers it. An 8-critical graph of low vertices is **unknown** if it has maximum degree 8 and is not C₅[K₃]. It then has at least 17 vertices ([proof](#order-of-f)), and nobody knows such a graph. A graph is **irregular** if its degrees are not all equal. "Conditional" means conditional on the [preprint](../delta-twelve/BK_PREPRINT.md), used only through (BK9): a graph with maximum degree at most 9 and no K₉ is 8-colourable.

## Results

**If G also has as many edges as possible** among all graphs of this kind. These results do not use the preprint, but they rest on a [large computation](no-low-k8/README.md).

| If | then | Proof |
| --- | --- | --- |
| *no assumption on H* | G has no K₈ of low vertices | [Theorem 16](#theorem-16) |
| **H is 4-colourable** | **G contains an unknown low 8-critical graph** | [Corollary](#theorem-16) |
| H is 4-colourable and has at most nine vertices | G contains an irregular one | [Theorem 17](#theorem-17) |
| H is 4-colourable and has at most eight vertices | G contains two different unknown ones that share at least three vertices | [Theorem 17](#theorem-17) |
| \|H\| ≤ 4 | every vertex of degree 11 lies in an irregular one | [Theorem 17](#theorem-17) |
| H is 4-colourable | in a suitable split of G, exchanges of one uncoloured vertex get stuck only next to high vertices | [Proposition 19](#proposition-19) |
| \|H\| = 4 | if four independent sets that contain H leave as few edges as possible, and what they leave is 8-critical, then it has at most 44 vertices | [Lemma 20](#lemma-20) |
| \|H\| is 5 or 6, five vertices of H are mutually adjacent, but not six | for some w in H, G contains two different 8-critical graphs that share at least three vertices. They contain no high vertex except perhaps w, and one of them has a low vertex of degree 8 | [Theorem 18](#theorem-18) |

**For every G.**

| If | then | Status |
| --- | --- | --- |
| \|H\| ≤ 6 and no five vertices of H are mutually adjacent | G contains an irregular low 8-critical graph with maximum degree 8 | Not using the preprint. Hand proof for \|H\| ≤ 5 ([Theorem 4](#theorem-4)); for \|H\| = 6 it needs two computer proofs as well ([addition](#addition)) |
| \|H\| ≤ 4 | G contains two different unknown low 8-critical graphs that share at least four vertices | Not using the preprint. Computer-assisted ([Theorem 6](#theorem-6)) |
| \|H\| = 5, all mutually adjacent, and one of them, w, has degree 13 | the conclusion of the first row holds, but w may be a vertex of F; or all nine neighbours of w outside H are adjacent to all of H | Not using the preprint. Hand proof ([Proposition 8](#proposition-8)) |
| \|H\| = 4 | some vertex of H has degree at least 16 | Conditional. Computer check ([Proposition 2](#proposition-2)), with a hand proof up to degree 14 |
| \|H\| = 4 and one of them has degree 13 | the other three have degrees at least 14, 15 and 16 | Conditional. Hand proof ([Proposition 1](#proposition-1)) |
| \|H\| = 5 | some vertex of H has degree at least 15 | Conditional. Hand proof ([Proposition 3](#proposition-3)) |
| H is 4-colourable | G contains an unknown low 8-critical graph, or for every 4-colouring of H some low K₈ sends at least 23 edges to H. The second is excluded if H − w is 3-colourable for some w, and in some other cases | Not using the preprint. Computer-assisted, but without the large computation ([Theorems 4, 11 and 13](#theorem-13)) |
| *no assumption on H* | G has no low C₅[K₃], Catlin's graph | Not using the preprint. Computer-assisted ([Proposition 5](#no-low-catlin-graph)) |
| *no assumption on H* | G has no four disjoint K₄s, each joined completely to the next, with the middle two low | Not using the preprint. Computer-assisted ([Theorem 10](#theorem-10)) |

**Why this matters.** Take the G with as many edges as possible. If four independent sets contain all high vertices, the rest needs eight colours, and its maximum degree is at most 8 if the sets are maximal. Only two 8-critical graphs with maximum degree at most 8 are known, K₈ and C₅[K₃], and G has neither on low vertices.
- If there are no others, H is not 4-colourable.
- [Rabern conjectured in 2012](https://arxiv.org/abs/1209.3646) (Conjecture 4.5) that no irregular one exists. If he is right, then H is not 4-colourable or has at least ten vertices.

So the case of a 4-colourable H, however large, is not settled. It is reduced to a question about colouring that does not mention planarity.

**A shortcut that fails.** If H is 4-colourable, three maximal sets can be removed so that all remaining vertices of degree 10 or more are pairwise nonadjacent. That does not give an 8-colouring of the rest: [Proposition 14](#proposition-14) is a biplanar graph on 23 vertices where it fails.

## 1. Removing three sets

> **Lemma 1** (conditional). Suppose some set S of vertices is 3-colourable, and every high vertex v outside S has at least d(v) − 9 neighbours in S. Then G is 11-colourable.

*Proof.* Let C₁, C₂, C₃ be the colour classes of S. Take a maximal independent set I₁ containing C₁, then I₂ in G − I₁, maximal and containing what is left of C₂, then I₃ in the same way. Every remaining low vertex has a neighbour in each of the three sets, so its degree is now at most 9. So is that of every remaining high vertex, by assumption. The rest has no K₉, and (BK9) colours it with 8 colours. ∎

### Proposition 1

> Conditional. If G has exactly four high vertices and one of them has degree 13, then the other three have degrees at least 14, 15 and 16.

*Proof.* Let a, b, c, d be the high vertices, with d(d) = 13. Let X be the ten neighbours of d other than a, b, c.
- *Some x in X misses one of a, b, c, say a.* Take S = {a, b, c, x} with classes {a, x}, {b}, {c}. Then d has lost four neighbours, and Lemma 1 applies whatever the other degrees are.
- *Otherwise* all of X is adjacent to all four. X has no K₅, since G has no K₉. So X contains three disjoint pairs of nonadjacent vertices: with at most two such pairs, the six or more vertices left over would form a clique. Now try three choices of S:
  - the three pairs: each high vertex loses six, which is enough if all degrees are at most 15;
  - a high vertex of largest degree and two of the pairs: the others lose five, enough if they have degree at most 14;
  - the two high vertices of largest degree and one of the pairs: the other two lose four, enough if both have degree 13.

  If all three fail, the largest degree is at least 16, the second at least 15 and the third at least 14. ∎

### Proposition 2

> Conditional, computer-checked. If G has exactly four high vertices, one of them has degree at least 16.

*Proof.* Suppose all four have degree at most 15. We look for S as in Lemma 1 among the four and their neighbours.

*It is enough to treat degree 15.* If a high vertex has degree d < 15, add 15 − d new vertices adjacent to it alone. This creates no K₉. A suitable S for the enlarged graph contains at least 6 − (15 − d) = d − 9 old neighbours of that vertex, so its old part is suitable too.

*Degree 15.* Each high vertex has 12 neighbours outside the four. Let N be the number of vertices adjacent to at least one of the four, so 12 ≤ N ≤ 48. For each N, [check_small_degrees.py](check_small_degrees.py) shows that every graph on these vertices has a K₉ or a suitable S. A SAT solver proposes the adjacencies, and each proposal is answered by a K₉ or a set S, which is added as a new clause. At the end every added clause is checked again from its definition, and a second solver with a different encoding confirms that the clauses are contradictory. All 37 values of N pass. ∎

*By hand up to degree 14.* As above, let all four have degree 14, so each has 11 outside neighbours and must lose five. Let T be the set of vertices adjacent to all four, and let M_v be the outside neighbours of v that miss at least one of the other three.
- If |T| ≥ 7, then T contains two disjoint nonadjacent pairs, since it has no K₅. Take S to be these pairs and one high vertex.
- If |T| ≤ 6, then |M_v| ≥ 5 for each v. Try S made of the other three high vertices and two vertices x, y of M_v, each put in the class of a high vertex that it misses. This works unless all of M_v misses the same single vertex f(v) and M_v is a clique. Then M_v and the three high vertices other than f(v) form a clique, so |M_v| = 5 exactly, for each v. Take a high vertex d and let z = f(d). The set M_d is contained in M_v for each v ≠ z, so it equals M_v. But the vertices of M_z miss only f(z) ≠ z, so M_z is contained in M_v for some v ≠ z, and therefore in M_d. All of M_d misses z, and all of M_z is adjacent to z. Contradiction. ∎

### Proposition 3

> Conditional. If G has exactly five high vertices, one of them has degree at least 15.

*Proof.* Suppose all five have degree at most 14. As in the proof of Proposition 2, it is enough to treat the case that all degrees are 14. Then each high vertex has to be in S or lose five neighbours. The five are not 3-colourable among themselves, and a graph on five vertices that is not 3-colourable contains a K₄. Let a, b, c, d be mutually adjacent and e the fifth.

1. *e misses one of the four and is adjacent to another.* Say e misses a and is adjacent to d. Then d has ten neighbours that are not high.
   - If one of them, x, misses b, take the classes {a, e}, {b, x}, {c}. Then d has lost all five. The same works with b and c exchanged.
   - Otherwise all ten are adjacent to b, c and d. They contain no K₆, so there are two disjoint pairs of nonadjacent vertices among them. Take these pairs and {a, e} as classes. Then b, c and d have each lost a and the two pairs.
2. *e misses all four.* The hand proof of Proposition 2 finds a suitable S for a, b, c and d. One of its classes is a single high vertex. Add e to that class.
3. *All five are mutually adjacent.* Each has ten neighbours that are not high. Let T be the set of vertices adjacent to all five. It has no K₄. If T contains two disjoint pairs of nonadjacent vertices, take these pairs and {a} as classes: the other four high vertices have each lost five. So suppose it does not. Then |T| ≤ 5. Call the vertices outside H and T *outside vertices*. Each of them misses a high vertex, and each high vertex has at least five outside neighbours.
   - (i) *Two high vertices, say d and e, have two common outside neighbours x and y.* Put each of x and y into a class with one of a, b, c that it misses. Then d and e have lost a, b, c, x and y. This is possible unless x and y are adjacent and both miss the same one of a, b, c, and no other high vertex.
   - (ii) *At least two outside vertices miss a and no other high vertex.* Let X be the set of these. By (i) we may assume that X is a clique. With b, c, d and e it forms a larger clique, so |X| ≤ 4. Also by (i), we may assume that every other outside vertex is adjacent to at most one of b, c, d, e. So d has at least 10 − 5 − 4 = 1 outside neighbour y that misses b, c and e, and e has one, z, that misses b, c and d. Take the classes {a, x}, {b, y}, {c, z} with x in X.
   - (iii) *Otherwise,* by (i), any two high vertices have at most one common outside neighbour. Each has at least five outside neighbours and shares at most four of them, so each high vertex v has an outside neighbour p_v that misses the other four. Suppose that two high vertices, say d and e, have a common outside neighbour s. It misses one of a, b, c, say a. Take the classes {a, s}, {b, p_d}, {c, p_e}.
   - (iv) *Otherwise* no outside vertex is adjacent to two high vertices. Together d and e have at least ten outside neighbours, and some two of these are not adjacent. Choose two outside neighbours of d and two of e, including this pair. Put the pair in the class of a, and the other two in the classes of b and c. ∎

## 2. Removing four sets

Take four independent sets that contain all high vertices, and let R be the rest. If every vertex of R has a neighbour in each of the four sets, then G[R] has maximum degree at most 8. It is not 7-colourable, since G is not 11-colourable. So it contains an 8-critical graph F, and by Brooks' theorem F is a K₈ or has maximum degree 8. This section chooses the four sets so that F is neither a K₈ nor regular.

### The imported theorem

> **(BKT)** Let B be a connected graph. Give each vertex v numbers f₁(v), …, f_p(v) ≥ 0 whose sum is at least the degree of v. Then the vertices of B can be divided into sets V₁, …, V_p such that every nonempty subgraph of B[V_i] has a vertex v of degree less than f_i(v). The only exceptions arise as follows. The numbers f_i(v) are sums of numbers given on the blocks of B that contain v. On each block D, the given numbers add up to the degree in D at every vertex, and
> - one f_i is the degree in D and the others are 0, or
> - D is complete and every f_i is constant on it, or
> - D is an odd cycle, two of the f_i are 1 and the others are 0.

This is a theorem of Borodin, Kostochka and Toft ([2000](https://doi.org/10.1016/S0012-365X%2899%2900221-6)). We use the statement in [Schweser and Stiebitz](https://arxiv.org/abs/1804.04894), Theorem 2.

### Lemma 2

> Let I₁ be a maximal independent set of G, and let A₂, A₃, A₄ be disjoint independent sets in G − I₁. Let L be the graph that remains when these four sets are removed. Suppose that L contains no K₈ and that every high vertex in L has at most 8 neighbours in L. Then L contains an induced 8-critical graph F with maximum degree 8, and
> - F is irregular, or
> - F is regular and each of its vertices, with at most one exception, has a neighbour in each of A₂, A₃ and A₄.

*Proof.* For a vertex v of L, let a(v) be the number of the sets A₂, A₃, A₄ in which v has a neighbour. Then v has at most 11 − a(v) neighbours in L. This is clear if v is high. If v is low, at most 12 neighbours are available, one of them is in I₁, and at least a(v) are in the other three sets.

For j = 2, 3, 4 put f_j(v) = 0 if v has a neighbour in A_j, and f_j(v) = 1 if not. Put f_R(v) = 8. The sum is 11 − a(v), so (BKT) applies to every component B of L.
- *B can be divided* into V₂, V₃, V₄ and V_R. Then V₂, V₃ and V₄ are independent, and no vertex of V_j has a neighbour in A_j. Every nonempty subgraph of B[V_R] has a vertex of degree less than 8.
- *B cannot be divided.* Let D be a block of B that contains at most one cut vertex z of B. On D − z the numbers f are the ones given on D. D is not an odd cycle, since f_R = 8. It is not complete, since it would then have at least nine vertices. So every vertex of D − z has degree 8 in B, and f₂, f₃ and f₄ are 0 there: **every vertex of D − z has a neighbour in each of A₂, A₃ and A₄.** Choose a vertex x of D − z. The graph B − x is connected, and at the neighbours of x the sum now exceeds the degree. So B − x can be divided. Divide it, and add x to V_R.

Let I_j consist of A_j and the sets V_j of all components, for j = 2, 3, 4. Let R be the rest. As long as some vertex of R has no neighbour in some I_j, move it there. At the end G[R] has maximum degree at most 8. It is not 7-colourable and has no K₈, so it contains an induced 8-critical graph F, with maximum degree 8 by Brooks' theorem.

Suppose F is regular. Then F is a component of G[R]. Let B be the component of L that contains it. B cannot be divided and F contains the vertex x of B, because every nonempty subgraph of a set V_R has a vertex of degree less than 8. The vertices of D − z have never left R, since they have a neighbour in each A_j. They induce a connected graph containing x, so they all belong to F. As F has no cut vertex, it lies inside one block, which is D. So z is the only possible exception. ∎

[check_partition.py](check_partition.py) tests this argument on random small graphs, with smaller numbers in place of 12 and 8.

**Counting.** Suppose F is regular and has n vertices. Let A = A₂ ∪ A₃ ∪ A₄, with e(A) edges inside. Then F and A together span at least 4n + 3(n − 1) + e(A) edges, and at most 6(n + |A|) − 12. So

n ≤ 6|A| − 9 − e(A).  (1)

We have n ≥ 15 ([below](#order-of-f)).

### Theorem 4

> Suppose that H is empty, or that H − w is 3-colourable for some vertex w of H. Then G has an induced 8-critical subgraph F of low vertices with maximum degree 8, and
> - F is irregular, or
> - G has at least six high vertices, F is regular, and each of its vertices, with at most one exception, has at least three neighbours in H − w.

*Proof.* Some independent set contains w (if H is not empty) and meets every K₈ of low vertices. This is the proof of Theorem 1 in the [K₈-hitting note](../agent-4/FIRST_STAGE_K8_HITTING.md), with w as the first vertex. That proof rests on the linking lemma of selene_opus, and on the fact that two such K₈s are disjoint or form an isolated pair. The [overlap note](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md) assumes maximum degree 12 everywhere, but for this fact it uses only the degrees of the vertices in the K₈s. Enlarge the set to a maximal independent set I₁ of G.

Let A₂, A₃, A₄ be the classes of a colouring of H − I₁ with as few colours as possible; some of them may be empty. L consists of low vertices and has no K₈, so Lemma 2 applies. If F is regular, then no A_j is empty. So H − I₁ is not 2-colourable, and it has at least three edges. By (1), 15 ≤ n ≤ 6|H − I₁| − 12. So H − I₁ has at least five vertices, and H at least six. ∎

**When the hypothesis holds.** It holds if H has at most six vertices and no five of them are mutually adjacent. For H is then 4-colourable, because a 5-critical graph on at most six vertices is a K₅. Some colour is used at most once, and w can be the vertex with this colour. So if there are at most five high vertices, and not five mutually adjacent ones, then F is irregular. This contradicts Rabern's conjecture.

<a id="order-of-f"></a>
**The order of F.** An 8-critical graph with maximum degree 8 has at least 15 vertices. If it has 15 or 16, it is C₅[K₃], Catlin's graph: a five-cycle with each vertex replaced by a triangle. To see this, delete edges from such a graph as long as it still needs eight colours. The result F′ has the same vertices. It is not K₈, since the graph has a vertex of degree 8. If F′ is C₅[K₃], nothing was deleted, since every further edge would create a vertex of degree 9.
- *If F′ is a join, it is K₈.* Let it be the join of a p-critical and a q-critical graph with p + q = 8. A vertex of the first part has at least p − 1 neighbours there and is joined to the whole second part. So the second part has at most 9 − p = q + 1 vertices, and there is no q-critical graph on q + 1 vertices. So the second part is K_q, and in the same way the first is K_p.
- *At most 14 vertices.* By Gallai's theorem F′ would be a join.
- *15 or 16 vertices.* F′ is not a join, and it has at most 60 or 64 edges. An [earlier search](../../validation/lower-bound/m1-below-19/ONE_MISSING_EDGE.md) lists all 8-critical graphs that satisfy this: C₅[K₃], and 67 + 10 graphs that contain a K₇. Those 77 all have a vertex of degree 9 or more ([check_limits.py](check_limits.py)). The search is an unreviewed exhaustive computation. Theorem 4 needs only the bound 15, which does not depend on it.

<a id="no-low-catlin-graph"></a>
### No low C₅[K₃]

C₅[K₃] is regular, and it is the only 8-critical graph with maximum degree 8 that anyone knows ([Haxell and Naserasr 2023](https://doi.org/10.1007/s00373-023-02696-y)). It does not occur among the low vertices of G, however many high vertices there are.

> **Proposition 5** (computer-assisted). G has no induced C₅[K₃] whose vertices are all low.

*Proof.* Let M be one. It has 15 vertices, all of degree 8 in M.

1. *In every 11-colouring of G − M, each vertex of M has exactly four neighbours outside M, and these have the same four colours for every vertex of M.* Each vertex of M has at most four outside neighbours, so at least seven colours are free at it. G is not 11-colourable, so M cannot be coloured from these lists. The claim follows from this fact: **C₅[K₃] can be coloured from any lists of at least seven colours, unless all lists are the same 7-set.**
   - To prove the fact, shrink the lists to seven colours each, not all equal. Then some neighbours x and y have different lists. Give x a colour that is not in the list of y. It remains to colour M − x, where y and the non-neighbours of x still have seven colours and the other neighbours of x at least six.
   - By the theorem of Alon and Tarsi this is possible if the product of (x_u − x_v) over the edges uv of M − x contains a monomial with nonzero coefficient whose exponents are less than these list sizes. [check_catlin.py](check_catlin.py) confirms this for both kinds of edge xy.
2. *K₁ ∨ C₅[K₃] would be biplanar.* Take a vertex s outside M with a neighbour y in M. We use the [identification step](../delta-twelve/README.md#1-the-identification-step) with R = M. Suppose some x in M is free for s. Then G − M has an 11-colouring in which no neighbour of x has the colour of s. But s is a neighbour of y, so this contradicts step 1. So no vertex of M is free, and part (a) of the identification step says that M with a new vertex joined to all of it is biplanar.
3. *It is not biplanar,* by a separate [computer proof](catlin-cone/README.md). ∎

<a id="addition"></a>
### Addition to Theorem 4: six high vertices

> If G has exactly six high vertices, F can be chosen irregular in Theorem 4.

*Proof.* Suppose that there is no irregular F. By Proposition 5 and the [order of F](#order-of-f), n ≥ 17. By (1), H − I₁ has five vertices and at most four edges. It is not 2-colourable, so it consists of a triangle abc, two more vertices, and at most one more edge.
- *All 3-colourings of H − I₁ lead to the same F.* The graph L does not depend on the colouring. In Lemma 2, F lies in a block D of L and contains D − z. The vertices of D − z have eight neighbours in D, so if F is regular it cannot be D − z, and F = D. Suppose two colourings lead to different blocks, with n₁ and n₂ vertices. They share at most one vertex and no edge. As in (1), all their vertices but at most two have three neighbours in H − I₁, and counting gives n₁ + n₂ ≤ 21. But both numbers are at least 17.
- *So the three neighbours in H − I₁ of a vertex v of F − z have different colours in every 3-colouring of H − I₁.* Suppose that one of them is d, not in the triangle. It has at most one neighbour in H − I₁, so it is not adjacent to one of the other two, say p. Identify d and p. The result has four vertices and at most four edges, so it is 3-colourable. Contradiction.
- So all vertices of F − z are adjacent to a, b and c. Then (1) holds with A = {a, b, c}, and n ≤ 6. Contradiction. ∎

**With seven high vertices** a regular F is not excluded in this way. If it exists, (1) gives n ≤ 24, so it is an unknown graph on 17 to 24 vertices. [Theorem 17](#theorem-17) excludes it by moving a leftover vertex from place to place.

<a id="cone-or-overlap"></a>
### Theorem 6: two unknown graphs that overlap

By Proposition 5, every low 8-critical graph with maximum degree 8 in G is unknown, so it has at least 17 vertices.

<a id="theorem-6"></a>
> **Theorem 6** (computer-assisted, through Proposition 5). If G has at most four high vertices, then G contains two different induced 8-critical graphs of low vertices with maximum degree 8 that share at least four vertices.

*Proof.* As in Theorem 4, let I₁ be a maximal independent set that meets every low K₈ and contains a high vertex if there is one. Let 𝓕 be the set of all induced 8-critical subgraphs of G − I₁ that consist of low vertices and have maximum degree at most 8. They are all unknown. Colour H − I₁, which has at most three vertices, with the colours 2, 3 and 4, using as few as possible, and let H₂, H₃, H₄ be the classes. For a vertex v of a member of 𝓕, call the pair (v, j) *open* if v has no neighbour in H_j.

1. *Every member F of 𝓕 has at least eight open pairs.* This is clear if some H_j is empty. Otherwise H − I₁ is a triangle. If F had n vertices and at most seven open pairs, then F and the triangle would span at least e(F) + 3n − 7 + 3 edges, and at most 6(n + 3) − 12. By Kostochka and Yancey, e(F) ≥ (27n − 20)/7. Together this gives n ≤ 15, but n ≥ 17.
2. *Two members share a vertex.* Suppose not. Join the open pairs (v, j) and (v′, j) if v and v′ are adjacent and lie in different members. A vertex v of a member has at most 11 neighbours in G − I₁, and at least 7 of them in its own member. So each open pair is joined to at most four others. Each member has at least 2 · 4 open pairs. By Haxell's theorem we can choose one open pair from each member such that no two are joined. For each chosen pair (v, j) add v to H_j. The three sets stay independent. Extend them one after the other to maximal independent sets I₂, I₃, I₄. The rest consists of low vertices and has maximum degree at most 8, and it contains no member of 𝓕. So it is 7-colourable, and G is 11-colourable. Contradiction.
3. A shared vertex has at least 7 + 7 − 11 = 3 neighbours in both graphs. So they share at least four vertices. ∎

**With more high vertices.** Suppose only that H − w is 3-colourable for some w, as in Theorem 4. If two members of 𝓕 overlap, nothing changes. If not, then some F in 𝓕 has fewer than eight open pairs. The same count gives 6n ≤ 42h − 15 − 7e, where H − I₁ has h vertices and e edges. For h = 4 this is n ≤ 22.

**The sets in another order.** The set containing w can also be chosen last. Let I₂, I₃, I₄ be disjoint independent sets that contain the three colour classes of H − w, but not w, and suppose that every low vertex outside them has a neighbour in each. Let 𝓕 now be the set of all induced 8-critical subgraphs with maximum degree at most 8 in the rest without w. If they were pairwise disjoint, and K₁ ∨ F were not biplanar for any of them, then Lemma 2 of the K₈-hitting note would give an independent set that contains w and meets them all. So for every choice of the three sets,
- *either* two members of 𝓕 overlap, and at least one of them is unknown. The K₈s among them are disjoint: K₈s sharing 7 vertices do not occur in G ([Theorem 1 here](../delta-twelve/README.md)), and of two K₈s sharing 3 vertices at least one loses a vertex, because a shared vertex has all its neighbours in the pair and one of them in I₂;
- *or* K₁ ∨ F is biplanar for some F in 𝓕. Then F is unknown, and K₁ ∨ F is a nine-chromatic biplanar graph with at least 18 vertices.

### Theorem 7

> Suppose G has at most four high vertices. Then every vertex u of degree 11 lies in an induced 8-critical subgraph F of low vertices with maximum degree at most 8, and u has degree 7 in F. So F is a K₈ or irregular.

*Proof.* Colour G − u with 11 colours. At most four colours occur on high vertices. Let I₁, …, I₄ be four colour classes that contain all high vertices, and let R be the other seven classes together with u. While some vertex of R has no neighbour in some I_i, move it to I_i. During this, R − u stays 7-colourable. R itself never becomes 7-colourable, since G is not 11-colourable, so u stays in R. At the end every vertex of R has a neighbour in each I_i, so G[R] has maximum degree at most 8, and u has degree at most 7 in it. An 8-critical subgraph F of G[R] contains u, and its minimum degree is at least 7. If its maximum degree is 7, it is a K₈ by Brooks' theorem. ∎

This is close to the proof of Theorem 4.4 in [Rabern's paper](https://arxiv.org/abs/1209.3646). In the same way, every low vertex of degree 12 lies in an induced low 8-critical graph with maximum degree at most 8, but it can have degree 8 in it.

*Consequence.* A K₈ of low vertices contains at most one vertex of degree 11 ([low-K₈ note](../low-k8/README.md)), and a K₈ in a pair sharing 3 contains none. So all vertices of degree 11 that lie in no irregular F lie in disjoint K₈s of low vertices, one in each.

<a id="five-sets"></a>
*Five sets.* The proof also works with five sets instead of four. If G has at most five high vertices, every vertex of degree 11 lies in an induced 7-critical graph of low vertices with maximum degree at most 7, and has degree 6 in it. So this graph is a K₇ or irregular. This includes five mutually adjacent high vertices. But neither kind is excluded: irregular 7-critical graphs with maximum degree 7 exist, for example C₅[3,2,3,3,2].

### Proposition 8

Five mutually adjacent high vertices need five sets. With four sets one of them, w, has to stay in the rest. This is possible if w loses enough neighbours.

> Suppose H consists of five mutually adjacent vertices, and one of them, w, has degree 13. Then all nine neighbours of w outside H are adjacent to all five high vertices, or G contains an induced irregular 8-critical graph with maximum degree 8 whose vertices are low or equal to w.

*Proof.* Let N be the set of the nine neighbours of w outside H, and suppose that some vertex of N misses a high vertex.

*Some vertex y of N misses a high vertex and lies in every K₇ of G[N].* This is clear if there is no K₇ in N. Otherwise consider the pairs {p, q} in N for which N − {p, q} is a K₇. Each of them contains an end of every non-edge of G[N], and no single vertex does, since G has no K₉. If two non-edges are disjoint, all these pairs lie in the union of the two. If not, the non-edges form a triangle, and the pairs lie in it. So at least five vertices of N lie in none of the pairs, that is, in every K₇ of G[N]. They are mutually adjacent. Since G has no K₉, not all of them are adjacent to all of H.

*Four sets.* Let u₂ be a high vertex that y misses, and let u₁, u₃, u₄ be the other three besides w. As in Theorem 4 there is a maximal independent set I₁ of G that contains u₁ and meets every K₈ of low vertices. Put A₂ = {u₂, y} − I₁, A₃ = {u₃} and A₄ = {u₄}. Now L consists of w and low vertices. At least five neighbours of w have been removed, so it has at most 8 in L. A K₈ in L would contain w, and its other vertices would be a K₇ in N − y. So there is none, and Lemma 2 applies. If F were regular, (1) with |A| ≤ 4 and e(A) ≥ 3 would give n ≤ 12. ∎

### Proposition 9

The next two results concern eight high vertices, where the method meets a new obstacle. Let A, Q₁, Q₂, B be disjoint K₄s, each joined completely to the next, with all vertices of the K₈ on Q = Q₁ ∪ Q₂ low. We call this a **chain**.

> Suppose that G contains a chain. Then every vertex q of Q has degree 12, so it has exactly one further neighbour y(q). The vertices y(q) with q in Q₁ are a single vertex or pairwise nonadjacent. The same holds for Q₂.

*Proof.* Take a vertex a of A. By the [identification step](../delta-twelve/README.md#1-the-identification-step) there are a vertex x of Q that is not adjacent to a, and an 11-colouring φ of G − Q in which no neighbour of x has the colour φ(a). So x lies in Q₂. For q in Q let P(q) be the set of colours on the neighbours of q outside Q. It has at most five colours. Since φ does not extend to Q, Hall's condition fails for some subset X of Q: the sets P(q) with q in X have at least 12 − |X| colours in common. So |X| ≥ 7.
- *If X = Q,* the sets P(q) have four common colours. They do not include φ(a), which is missing from P(x). But φ(a) is in P(q) for every q in Q₁. So P(q) consists of the four common colours and φ(a) for every q in Q₁.
- *If |X| = 7,* the sets P(q) with q in X are all the same five colours. X contains a vertex of Q₁, so φ(a) is one of them. So x is the vertex missing from X, and all of Q₁ is in X.

In both cases the four sets P(q) with q in Q₁ are the same five colours. Four of them occur on A. So each q in Q₁ has a neighbour y(q) with the fifth colour. The case of Q₂ follows by symmetry. ∎

### Theorem 10

> **Theorem 10** (computer-assisted). G contains no chain.

The [proof](k4-chain/README.md) uses Proposition 9 to reduce the chain to three cases. In each case, a computer search shows that every split of the chain into two planar layers allows Q to be contracted into A and B, separately in each layer, so that every 11-colouring of the smaller graph gives one of G. The chain itself is biplanar ([check_limits.py](check_limits.py) has two layers), so it is not enough to use planarity.

<a id="theorem-11"></a>
### Theorem 11: eight high vertices

If H has eight vertices, every 4-colouring of H may use each colour exactly twice. Then Theorem 4 does not apply. A count of edges leaves one obstruction, and it settles the two sparsest cases.

> **Theorem 11** (computer-assisted). Suppose H has eight vertices and is 4-colourable. Then
> - G contains an [unknown](#cone-or-overlap) low 8-critical graph, or
> - in some low K₈, every vertex has neighbours of all four colours in every 4-colouring of H.
>
> If H consists of two disjoint K₄s with at most one edge between them, the first holds.

*Proof.* If some 4-colouring of H uses a colour at most once, Theorem 4 and Proposition 5 give the first alternative. So suppose that every 4-colouring uses every colour twice. Suppose also that G contains no unknown low 8-critical graph. By Proposition 5, K₈ is then the only low 8-critical graph with maximum degree at most 8.

There are 188 graphs H of this kind. Two disjoint K₄s have 12 edges, and with one edge between them 13. All others have at least 14 edges ([check_two_k4.py](check_two_k4.py) `eight`). Let H have 12 + t edges.

**Step 1: the choice.** Fix a 4-colouring π of H. Suppose we find four independent sets that contain the four colour classes and together meet every low K₈. Enlarge them, one after another, to maximal independent sets. The rest consists of low vertices, has maximum degree at most 8 and contains no K₈. So it is 7-colourable, and G is 11-colourable. Hence there are no such sets, for any π.

Two low K₈s that meet form an isolated pair and share exactly three vertices (see the proof of Theorem 4; pairs sharing seven [do not occur in G](../delta-twelve/README.md)). A shared vertex has all its neighbours in the pair, so it can be added to any of the four sets. The other low K₈s are pairwise disjoint. From now on we consider only these.

Let q be a vertex of such a K₈ and c a colour class. The pair (q, c) is *open* if q has no neighbour in c. Open pairs (q, c) and (q′, c) with the same class *conflict* if q and q′ are adjacent and lie in different K₈s. What we have shown is that no choice of one open pair from every K₈ is free of conflicts.

**Step 2: the count.** Take m of the K₈s. Together with H they have 8m + 8 vertices. So the number of edges from these K₈s to H, plus the number of edges between them, is at most

6(8m + 8) − 12 − 28m − (12 + t) = 20m + 24 − t.  (2)

**Step 3: what prevents the choice.** For each π, one of the following holds.
- (i) Some K₈ is *blocked*: it has no open pair.
- (ii) There are two K₈s Q₁ and Q₂ and a class c such that all open pairs of Q₁ and Q₂ are with c. The sets X₁ ⊆ Q₁ and X₂ ⊆ Q₂ of vertices that have no neighbour in c are nonempty and completely joined to each other. This is possible only for t ≤ 1.

*Haxell's theorem* says: if there is no conflict-free choice, there are m ≥ 1 of the K₈s and a set D of at most 2(m − 1) of their open pairs such that every open pair of these m K₈s conflicts with a member of D. If D is empty, we have (i). Otherwise m ≥ 2. Let K be the set of the k vertices that occur in D, and e(K) the number of edges inside K between different K₈s. A vertex q has h(q) neighbours in H and r(q) ≤ 5 neighbours in the other m − 1 K₈s.
- Each q is in at least 4 − h(q) open pairs, and a member (q, c) of D conflicts with at most r(q). So 32m − Σ h(q) is at most the sum of r(q) over the members (q, c) of D.
- At least Σ_{q ∈ K} r(q) − e(K) edges run between the K₈s.
- Together, the number in (2) is at least 32m − 5(|D| − k) − e(K) ≥ 22m + 10 + 5k − e(K). So 2m ≤ 14 − t − 5k + e(K).
- The members of D conflict with each other, so k ≥ 2. And e(K) is at most k(k − 1)/2 and at most 5k/2. So m = k = 2 and t ≤ 1.

So D consists of two pairs (q₁, c) and (q₂, c), and all open pairs of the two K₈s Q₁ ∋ q₁ and Q₂ ∋ q₂ are with c. Moreover q₁ is joined to all of X₂, and q₂ to all of X₁. Suppose that some x₁ in X₁ and x₂ in X₂ are not adjacent. Choose (x₁, c) and (x₂, c), and delete all open pairs of other K₈s that conflict with them. If the choice cannot be completed, Haxell's theorem gives m′ other K₈s and a set D′ for the remaining open pairs. The count above holds for them, because each deleted pair (q, c) comes with an edge from q to x₁ or x₂. So these K₈s contribute at least 22m′ + 10 to the number in (2). Q₁ and Q₂ contribute at least (32 − |X₁|) + (32 − |X₂|) + (|X₁| + |X₂| − 1) = 63. But 22m′ + 73 is more than 20(m′ + 2) + 24. So the choice can be completed, which contradicts step 1. This proves (ii).

**Step 4: the same K₈s for every π.** A blocked K₈ sends at least 32 edges to H. For t ≥ 1, (2) does not allow two such K₈s, even if they are blocked for different π. So for t ≥ 2 a single K₈ is blocked for every π. This is the second alternative.

*From now on t ≤ 1,* so H consists of two disjoint K₄s, A and B, with t edges between them. A 4-colouring is a bijection π from A to B with classes {a, π(a)}. There are 24, or 18 if one pair (a, b) is adjacent.

In (ii), a vertex of X₁ has at least three neighbours in H and |X₂| in Q₂, so |X₂| ≤ 2, and likewise |X₁| ≤ 2. So Q₁ and Q₂ each send at least 30 edges to H, and together they contribute at least 64 − |X₁| − |X₂| + |X₁||X₂| ≥ 63 to the number in (2).
- *At most 12 bijections have type (i).* Let Q be blocked for some π. If every vertex of Q were joined to all of A or to all of B, there would be four of each kind, since G has no K₉. That is a chain, which Theorem 10 excludes. So some q in Q misses i ≥ 1 vertices of A and at least one of B. It is low, so it has at most i + 1 neighbours in B. If Q is blocked, π maps the i vertices to neighbours of q. At most 12 bijections do this, and at most 6 if q has only i neighbours in B. Now suppose two K₈s are blocked, each for some bijection. By (2), t = 0 and each sends exactly 32 edges to H, so each of its vertices has exactly four neighbours in H. So each of the two is blocked for at most 6 bijections. Three K₈s cannot be blocked, since 96 > 84.
- So some π has type (ii), with two K₈s Q₁ and Q₂. A third K₈ that is blocked, or that occurs in (ii), for any bijection would send at least 30 edges to H, and 63 + 30 > 84. So **for every π, Q₁ is blocked, or Q₂ is blocked, or (ii) holds for Q₁ and Q₂.**

**Step 5: cells.** Let T_i be the set of vertices of Q_i that are joined neither to all of A nor to all of B. For q in T₁ ∪ T₂ let α(q) ⊆ A and β(q) ⊆ B be the vertices not adjacent to q. A *cell* of q is a nonadjacent pair (a, b) with a ∈ α(q) and b ∈ β(q). For a bijection with π(a) = b, this means that q and the class {a, b} form an open pair. Every nonadjacent pair (a, b) belongs to some π.
- (F1) |α(q)| + |β(q)| = 8 − h(q) is 3, 4 or 5: q is low, and by (ii) it has neighbours in three classes. So q has at least one cell.
- (F2) If x ∈ T₁ and y ∈ T₂ have a common cell (a, b), they are adjacent. Take π with π(a) = b. Neither Q₁ nor Q₂ is blocked, so (ii) holds.
- (F3) If (a, b) is a cell of x ∈ T₁ and (a′, b′) one of y ∈ T₂, then a = a′ or b = b′. Otherwise some π contains both, neither Q₁ nor Q₂ is blocked, and there are open pairs with two classes.

By (2), the sum of h(q) − 4 over q in T₁ ∪ T₂, plus the number of edges between Q₁ and Q₂, is at most −t. There is at least one such edge, by (ii). So some x in T₁, say, has h(x) = 3.

**Step 6: ten graphs.**
- *α(x) is a single vertex a and β(x) = B, or the same with A and B exchanged.* Otherwise α(x) × β(x) has two rows and three columns, or three and two, and at most one of the six pairs is not a cell. No pair shares a row or a column with all cells of x. This contradicts (F3), since T₂ is not empty. By symmetry we assume the first.
- *Every y ∈ T₂ has only cells of the form (a, b), and is adjacent to x.* This follows from (F3) and (F2), as x has at least three cells (a, b). So x has 7 + 3 + |T₂| ≤ 12 neighbours, and |T₂| ≤ 2.
- *A smaller sum.* In the sum of step 5, x contributes −1 and each of its edges to T₂ contributes 1. We move this 1 to the end y of the edge. So the numbers h(y) − 3 for y in T₂ and h(x′) − 4 + d(x′) for the other x′ in T₁ have a sum of at most 1 − t, where d(x′) is the number of neighbours of x′ in T₂. None of them is negative: if h(x′) = 3, then x′ is adjacent to all of T₂, as x is.
- *Every y ∈ T₂ is joined to A − a and not to a, and has at least three cells.* If h(y) = 3, this holds as for x. Otherwise h(y) = 4 and t = 0. Then all pairs in α(y) × β(y) are cells, so α(y) = {a} and |β(y)| = 3.
- *Every other x′ ∈ T₁ is joined to A − a and not to a, and is adjacent to all of T₂.* By (F3) all its cells have the form (a, b). If t = 0, then α(x′) = {a}, and x′ has at least two cells. So it shares one with each y, and (F2) applies. If t = 1, every y has all cells of the form (a, b), so x′ shares one with it and is adjacent to it. As the sum is at most 0, h(x′) = 3, and the claim holds as for x.
- So T₁ and T₂ are completely joined, and |T₁| ≤ 2 as well, by the degree of a vertex of T₂.
- Let Y_i consist of T_i and the vertices of Q_i that are joined to all of A, and let Z_i = Q_i − Y_i, which is joined to all of B. Then Y_i ∪ (A − a) and Z_i ∪ B are cliques, so |Y_i| ≤ 5 and |Z_i| ≤ 4.

So |Y_i| is 4 or 5 and |T_i| is 1 or 2. Up to isomorphism this describes ten graphs on the 24 vertices of A, B, Q₁ and Q₂, and G contains one of them. They have 131 or 132 edges. A biplanar graph on 24 vertices has at most 132, so the two layers would be triangulations of the sphere with at most one edge missing. An exact search in [check_two_k4.py](check_two_k4.py) shows that none of the ten graphs is biplanar. ∎

For the other 186 graphs H the count does not exclude the K₈. [Theorem 16](#theorem-16) does.

<a id="theorem-12"></a>
### Theorem 12: one set for several high vertices

Theorem 4 uses an independent set that contains one given high vertex and meets every low K₈. If the set has to contain several given vertices, it may miss some K₈s, but only a few.

> **Theorem 12.** Let L be an independent set of ℓ ≥ 1 vertices in a biplanar graph, and let 𝒬 be a family of disjoint K₈s that avoid L. Some independent set contains L and meets all members of 𝒬 except at most 2(ℓ − 1). This is best possible for every ℓ.

*Proof.* Delete all other vertices and fix two planar layers. We treat the K₈s one after another and change the graph as we go. L remains an independent set of ℓ vertices, but its vertices may come to stand for several vertices of the original graph. For each layer, count the components that contain a vertex of L, and let p be the sum of the two numbers. So 2 ≤ p ≤ 2ℓ throughout.

Call a vertex x of a remaining K₈ Q *linked* if some layer has a path from x to L that avoids the rest of Q.
1. *Some x in some Q is not linked.* Then x has no neighbour in L. Delete Q − x and identify x with a vertex of L. In each layer this joins two components at one vertex, and one of them contains no vertex of L. So both layers remain planar, and p does not drop. We have chosen x for Q. Vertices chosen later are not adjacent to the identified vertex, so they are not adjacent to x.
2. *All vertices of all remaining K₈s are linked.* Then give up any one of them, Q, and delete it. We claim that p increases. If not, take a layer, and consider its components on Q and its components outside Q that contain a vertex of L. No component on Q has edges to two of the others, since these two would be connected before the deletion and not after it. Contract each of the components outside Q that contain a vertex of L, and delete everything else outside Q. The points that result lie in different components, so we can identify them all to one vertex z, and the layer stays planar. In this layer z is adjacent to all vertices of Q that are linked there. So in the two layers together it is adjacent to all of Q. But K₉ is not biplanar.

So we give up at most 2ℓ − 2 of the K₈s.

*Best possible.* K₉ without an edge uy is biplanar. Add a vertex u′ adjacent only to y, in layer 1. Then u and u′ are not adjacent, and every vertex of the K₈ not containing u or u′ is adjacent to one of them. For L = {w₁, …, w_ℓ} and each i < ℓ take two such graphs with u = w_i and u′ = w_{i+1}, the second with the layers exchanged. In each layer the pieces are glued along a tree, so both layers are planar. No independent set that contains L meets any of the 2(ℓ − 1) K₈s. ∎

[check_hitting.py](check_hitting.py) builds these examples and tests the theorem and its proof on random graphs.

For G this means: if a colour class of H has ℓ vertices, then a set containing this class can meet all low K₈s except at most 2(ℓ − 1).

<a id="theorem-13"></a>
### Theorem 13: any number of high vertices

> Suppose that H is 4-colourable. Then G contains an unknown low 8-critical graph, or for every 4-colouring of H some low K₈ sends at least 23 edges to H.
>
> If H has h vertices and at least 6h − 23 edges, the first holds.

At most 40 edges leave a low K₈.

*Proof.* Suppose that G contains no unknown low 8-critical graph, and fix a 4-colouring of H. Step 1 of the proof of Theorem 11 works for every 4-colourable H. So there is no choice of one open pair from each of the disjoint low K₈s that is free of conflicts. An open pair (q, c) conflicts with at most five others, since q has at most five neighbours outside its K₈. By Haxell's theorem there would be such a choice if every K₈ had at least ten open pairs. So some low K₈ has at most nine. In each of its other 23 pairs (q, c), the vertex q has a neighbour with colour c.

For the second part, repeat the count of steps 2 and 3 there. In place of (2) we have 20m + 6h − 12 − e(H). If D is not empty, then m ≥ 2, and the number of edges is at least 22m + 10 + 5k − e(K) ≥ 22m + 19. So e(H) ≤ 6h − 31 − 2m ≤ 6h − 35. If D is empty, some K₈ is blocked and sends at least 32 edges to H. So e(H) ≤ 6h − 24. ∎

So two obstacles are left in the 4-colourable case, whatever the number of high vertices: an unknown 8-critical graph, and a low K₈ that sends more than half of its outside edges to high vertices. [Theorem 16](#theorem-16) removes the second one.

## 3. Where the methods stop

**Three sets.** If four mutually adjacent high vertices have degree at most 15 and there is no K₉, a set S as in Lemma 1 always exists ([Proposition 2](#proposition-2)). For larger degrees it need not.

- *A biplanar example with degrees 18 and 19.* Take four mutually adjacent vertices a, b, c, d and five disjoint cliques: six vertices joined to a and c, six joined to b and d, four joined to c and d, five joined to a, b and c, and five joined to a, b and d. This graph has 30 vertices and is biplanar ([check_limits.py](check_limits.py) has the two layers).
  - A colour class of S contains at most one vertex of each clique, and none if it contains a high vertex joined to that clique. So S contains at most 3 − k vertices of a clique that is joined to k high vertices in S.
  - Take S = {a, b, …} with c and d outside, for example. Then c keeps d, four of the first clique, one of the third and four of the fourth: ten neighbours, one too many. In the same way some high vertex outside S keeps at least ten neighbours, whichever high vertices S contains.
- *Fewer vertices.* The same kind of graph exists on 23 vertices, with degrees 16, 16, 17 and 22.
- *Degree 16.* If we ask only for no K₉, S can already fail to exist when all four degrees are 16, for example on a graph with 22 vertices. That graph is not biplanar, since 21 of its vertices span 119 edges and the limit is 114. **We do not know whether there is a biplanar example with largest degree 16, 17 or 18.**

The two biplanar graphs need only eight colours. They show that a proof with three sets must use more than biplanarity, for example criticality or the average degree.

**Four sets.** Section 2 stops at irregular graphs F. There are two further limits.
- *Five mutually adjacent high vertices.* With five sets, the rest has maximum degree 7 and must be 6-coloured. So every K₇ is an obstruction, and K₇s are not controlled in the way K₈s are. With four sets, one high vertex w stays in the rest. Proposition 8 does this for a w that keeps at most eight neighbours. There are two obstacles in general.
  - w keeps every vertex that is adjacent to all five. There can be 12 of these: K₅ joined to 12 independent vertices is biplanar ([check_limits.py](check_limits.py)). So the smallest configuration that this method cannot handle has 14 vertices: five mutually adjacent high vertices with nine common neighbours.
  - If w keeps nine or more neighbours, F can be one of infinitely many known graphs. For example, take two K₈s that share only w, delete an edge wx of one and an edge wy of the other, and add xy. This graph is 8-critical (Hajós), and only w has a degree above 7. The step can be repeated. [Theorem 18](#theorem-18) shows how to avoid these graphs, but not all others.
- *Eight high vertices.* Every 4-colouring of H may now use each colour twice, as for two disjoint K₄s. Then no single set can be chosen to meet all low K₈s as in Theorem 4, because that proof starts from a set with only one high vertex.
  - One low K₈ alone defeats every choice of four sets if each of its vertices has neighbours of all four colours in every 4-colouring of H. By Theorem 11 this is the only new obstruction when H is 4-colourable.
  - Such K₈s exist in biplanar graphs, for example in the chain of Theorem 10. So planarity alone does not exclude them. Theorem 16 uses that G is a smallest counterexample.

<a id="proposition-14"></a>
## 4. Degrees alone are not enough

Remove three maximal independent sets that contain three colour classes of a 4-colourable H. In the rest, every vertex of degree 10 or more has the fourth colour, so these vertices are pairwise nonadjacent. If that were enough for eight colours, the 4-colourable case would be settled. It is not enough.

> **Proposition 14.** Some biplanar graph with 23 vertices needs nine colours, although it has only two vertices of degree at least 10 and these are not adjacent.

*Proof.* A K₈ can pass on a colour. Let b be a vertex and Q a K₈ with vertices q₁, …, q₇ and y, and join b to q₁, …, q₇. In an 8-colouring Q shows all eight colours, and no q_i has the colour of b. So y has the colour of b.

K₂ ∨ C₅[3,2,3,3,2] has 15 vertices and needs nine colours. The five-cycle has its vertices replaced by cliques of these sizes. The two vertices b and v of K₂ have degree 14, all others at most 9. Let a be a third vertex. Add Q, joined to b as above, and replace the edges bv and ba by yv and ya. In an 8-colouring of the new graph y and b would have the same colour. This would be an 8-colouring of the old graph, which has none. Now b has degree 19, v has degree 14, y has degree 9, and b and v are not adjacent.

[check_limits.py](check_limits.py) has the two planar layers, with 59 and 47 edges, and checks each step. ∎

So the sets have to be chosen with care. In the example, y is the only vertex of Q that is not adjacent to b, and y is adjacent to v. So no independent set that contains b and v meets Q. This is a small version of the K₈ in Theorem 13. It shows that some argument against low K₈s, such as Theorem 16, is needed.

**One large vertex.** With one vertex of degree 10 or more the question is open.

> **Proposition 15.** Suppose that every biplanar graph with at most one vertex of degree at least 10 is 8-colourable. Let H be the set of vertices of degree at least 13 in a 12-chromatic biplanar graph. Then H − w is not 3-colourable for any vertex w. So H has at least five vertices, and if it has five or six, five of them are mutually adjacent.

*Proof.* Otherwise remove three independent sets, one after another, each maximal in what is left and containing what is left of one of the three colour classes of H − w. Every remaining vertex other than w has degree at most 9. By assumption the rest is 8-colourable, so the whole graph is 11-colourable. ∎

The assumption contains (BK9) for biplanar graphs, which is the case with no vertex of degree 10 or more.

| Weaker condition | 8-colourable? |
| --- | --- |
| One vertex of degree at least 10, but not biplanar | No: K₁ ∨ C₅[K₃] has one vertex of degree 15, all others have degree 9, and there is no K₉ |
| Biplanar, two *adjacent* vertices of degree at least 10 | No: K₂ ∨ C₅[3,2,3,3,2], with 15 vertices |
| Biplanar, two *nonadjacent* vertices of degree at least 10 | No: Proposition 14, with 23 vertices |

- **Small graphs.** A biplanar graph with at most 16 vertices is 8-colourable if its vertices of degree at least 10 are pairwise nonadjacent. So the smallest example for Proposition 14 has between 17 and 23 vertices. (A [random search](search_large.cpp) on 17 to 20 vertices found none.) Suppose R is a 9-critical counterexample. By Gallai's theorem it is a join of a p-critical graph R₁ and a q-critical graph R₂ with p + q = 9. The vertices of degree at least 10 lie in one part, say R₁. So a vertex of R₂ has degree at most 9, and |R₁| ≤ 9 − (q − 1) = p + 1. There is no p-critical graph on p + 1 vertices, so R₁ = K_p. If R₁ has no vertex of degree 10 or more, then R₂ is complete for the same reason, and R = K₉. Otherwise all vertices of R₁ have the same degree n − 1, so p = 1. Then R₂ is 8-critical with at most 15 vertices and maximum degree at most 8. By the [order of F](#order-of-f) it is K₈ or C₅[K₃]. But neither K₉ nor K₁ ∨ C₅[K₃] is biplanar.
- **A counterexample with one large vertex contains an unknown 8-critical graph,** so it has at least 18 vertices. Let R be a smallest one, and w its vertex of degree at least 10.
  - Two K₈s without w that meet share seven vertices, or six vertices with no neighbours outside the two. So the K₈-hitting proof gives an independent set that contains w and meets every K₈ of R. Extend it to a maximal independent set I. Then R − I has maximum degree at most 8 and no K₈, and it needs eight colours. So it contains an 8-critical graph F with maximum degree 8.
  - F is not C₅[K₃]. Otherwise each vertex of F has exactly one neighbour outside F, and the proof of Proposition 5 applies with 8 colours. The identification step raises no degree here, so the smaller graph again has at most one vertex of degree 10 or more.

## 5. No K₈ of low vertices

In this section G has as many edges as possible among the biplanar graphs that need 12 colours and have as few vertices as possible. If there is a counterexample at all, there is one like this, and everything above holds for it.

<a id="theorem-16"></a>
### Theorem 16

> **Theorem 16** (computer-assisted). Every K₈ in G has a high vertex.
>
> **Corollary.** If H is 4-colourable, then G contains an unknown low 8-critical graph.

**Unfinished:** the computation is still running. Until it is complete, Theorem 16, its corollary and Theorems 17 and 18 are only conjectures.

The [proof](no-low-k8/README.md) deletes a K₈ of low vertices and draws new edges between its outside neighbours, in both layers. The new graph is smaller, so it has an 11-colouring. The new edges are chosen so that this colouring extends to the K₈, which is a contradiction. A computer search finds enough such choices for each of the 27,560 ways to draw K₈ in two layers, and a second program checks them. The number of edges matters because G then consists of two triangulated layers.

*Proof of the corollary.* Enlarge the four colour classes of H, one after another, to maximal independent sets. What is left consists of low vertices, has maximum degree at most 8 and is not 7-colourable. So it contains an 8-critical graph F, which is a K₈ or has maximum degree 8 by Brooks' theorem. Theorem 16 excludes K₈, and Proposition 5 excludes C₅[K₃]. ∎

<a id="theorem-17"></a>
### Theorem 17: few high vertices

> **Theorem 17** (computer-assisted, through Theorem 16). Let H be 4-colourable with h vertices.
> - (a) Take any 4-colouring of H, with classes A₁, …, A₄. Then G contains an irregular low 8-critical graph with maximum degree 8; or a regular one in which every vertex has four high neighbours, one in each A_j; or two disjoint regular ones in which all vertices but one have this property. If h ≤ 9, or if H has at least 6h − 45 edges, there is an irregular one.
> - (b) If h ≤ 8, or if H has at least 6h − 40 edges, G contains two different unknown low 8-critical graphs that share at least three vertices.
> - (c) If h ≤ 4, every vertex of degree 11 has degree 7 in some irregular low 8-critical graph with maximum degree 8.

*Proof of (a).* Suppose that every low 8-critical graph with maximum degree 8 in G is regular. The idea is to move a leftover vertex from place to place and to show that it never returns.

Take disjoint independent sets I₁, …, I₄ with A_j ⊂ I_j and a set V₀ of low vertices such that the rest X is 7-colourable. Choose them with |V₀| as small as possible and, after that, |X| as small as possible. Let R = X ∪ V₀. V₀ is not empty, since G is not 11-colourable.
1. *Places.* Every vertex of R has a neighbour in each I_j. Otherwise it could be moved to I_j, and V₀ or X would become smaller. So G[R] has maximum degree at most 8. For v in V₀, X + v is not 7-colourable, so it contains an 8-critical graph F with v in F. By Theorem 16, F is not a K₈, so it is 8-regular. So F is a component of G[R], and every vertex of F has exactly one neighbour in each I_j and no other neighbour outside F. We call F a place.
2. *Moves.* Let y be a vertex of F and u its neighbour in I_j, and suppose that u is low. Put y in I_j instead of u, u in V₀ instead of v, and v in X instead of y. F − y is 7-colourable, so this is again a best choice. Now R has become R − y + u, and u lies in a new place F′.
3. *A low vertex u outside F has at most one neighbour in F.* We may assume that u is in I_j and use a neighbour y of u for the move. Critical graphs have no cut vertex, so F − y and F′ − u are connected. If u has another neighbour in F, then F′ contains it, and so F′ = F − y + u. Every vertex of F − y has degree 8 in F and in F′. So u and y have the same neighbours in F − y. This holds for every neighbour y of u in F. So u has nine neighbours in F, and they are pairwise adjacent. Theorem 16 excludes this.
4. *A sequence of moves.* Start with a place F₀, move a vertex v₀ of it out, and let u₁ be the low vertex that comes in and F₁ its place. Move a vertex v₁ ≠ u₁ of F₁ out, and so on. Let R_k be the set R after k moves. We show by induction that v₀, …, v_{k−1} are not in R_k, and that F₀ − v₀, …, F_{k−1} − v_{k−1} and F_k are different components of G[R_k]. Consider the next move, v_k out and u_{k+1} in, and let i < k.
   - *u_{k+1} is not v_i.* The vertices that came in after step i are u_{i+1}, …, u_k. By induction v_k is none of them, so it was in R_i, but not in the component F_i. So v_k is not adjacent to v_i. But it is adjacent to u_{k+1}.
   - *u_{k+1} has no neighbour in F_i − v_i.* Otherwise F_{k+1} = F_i − v_i + u_{k+1}, because F_{k+1} − u_{k+1} is connected and F_i − v_i is a component of G[R_k − v_k]. By the degrees, u_{k+1} is adjacent to all eight neighbours of v_i in F_i. But at step i it was a low vertex outside F_i. This contradicts 3.
   - By 3, u_{k+1} has no neighbour in F_k − v_k either. So the claim holds for k + 1.
5. *The ends.* All the sets F_i − v_i are disjoint, so the sequence ends, with some place F. No vertex of F, except perhaps the last one that came in, has a low neighbour outside F. All others have four high neighbours, one in each A_j. If the last one, u, does have a low neighbour outside F, start again from this choice and move u out first. The new sequence ends with a second place, which is disjoint from F.

It remains to exclude the regular graphs in the cases listed. By Proposition 5 such an F is not C₅[K₃], so it has n ≥ 17 vertices and 4n edges. If H is 3-colourable, we can take A₄ empty, a contradiction. So let H have chromatic number 4, and so at least six edges.
- One F, with four high neighbours at every vertex: the edges on F ∪ H give 8n + e(H) ≤ 6(n + h) − 12, so e(H) ≤ 6h − 46.
- Two, with n and n′ vertices: 8(n + n′ − 1) + e(H) ≤ 6(n + n′ + h) − 12, so e(H) ≤ 6h − 72.

So H has at most 6h − 46 edges, and h ≥ 9. If h = 9, there is one F, and H has at most eight edges. The only 4-critical graph with so few edges is K₄. So H is a K₄ and five more vertices, with at most two more edges. Each of these two has an end among the five. Put one such end aside for each of them. The other vertices of the five are joined neither to each other nor to the K₄, and there are at least three of them. Give them the colour of one vertex of the K₄. The vertices put aside have at most two neighbours each, so one of the four colours is left for them. Now the other three classes have at most five vertices together, with at least three edges between them. The edges on F and these three classes give 4n + 3n + 3 ≤ 6(n + 5) − 12, so n ≤ 15, a contradiction.

*Proof of (b).* Let 𝓕 be the set of all induced low 8-critical subgraphs of G with maximum degree 8. Suppose that no two of them share a vertex. Fix a colouring of H with classes A₁, …, A₄, where A₄ is empty if H is 3-colourable. If h = 8 and H has at most seven edges but is not 3-colourable, then H is a K₄ and four more vertices, with at most one more edge. In this case choose, as in the proof of (a), a colouring in which three classes have together at most four vertices. As before, a pair (v, j) is open if v is a vertex of a member of 𝓕 and has no neighbour in A_j. Two open pairs (v, j) and (v′, j) conflict if v and v′ are adjacent and lie in different members. A vertex has at least 7 neighbours in its own member, so an open pair has at most five conflicts.
- *There is no choice of one open pair from every member without conflicts.* Otherwise add v to A_j for every chosen pair (v, j), and enlarge the four sets to maximal independent sets. The rest contains no member of 𝓕, no K₈ and no high vertex, and has maximum degree at most 8. So it is 7-colourable, and G is 11-colourable.
- By Haxell's theorem there are m ≥ 1 members of 𝓕 and a set D of at most 2(m − 1) of their open pairs, such that every open pair of these members conflicts with a member of D. So together they have at most 10(m − 1) open pairs. If H is 3-colourable, this is impossible, since every vertex is in an open pair with A₄.
- Otherwise H has at least six edges. Let the m members have N ≥ 17m vertices together. At least 4N − 10(m − 1) edges run from them to H. By Kostochka and Yancey they have at least (27N − 20m)/7 edges themselves. All these edges and the edges of H number at most 6(N + h) − 12. This gives 13N ≤ 7(6h − e(H) − 22) + 90m. With N ≥ 17m we get 131m ≤ 7(6h − e(H) − 22). If h ≤ 7 or H has at least 6h − 40 edges, the right side is at most 126, a contradiction.
- In the remaining case h = 8, and H has six or seven edges. The right side is at most 140, so m = 1. So one member of 𝓕 has no open pair at all. Let n be its order. Each of its vertices has a neighbour in each of the three classes with together at most four vertices. H is not 3-colourable, so there are at least three edges between these classes. So (27n − 20)/7 + 3n + 3 ≤ 6(n + 4) − 12, and n ≤ 13, a contradiction.
- So two members share a vertex. It has at most 12 neighbours, and at least 7 in each of the two. So they have at least two more vertices in common.

*Proof of (c).* In the proof of Theorem 7, F is a K₈ or irregular. Theorem 16 excludes K₈. ∎

<a id="theorem-18"></a>
### Theorem 18: five mutually adjacent high vertices and at most one more

If H contains a K₅, four sets leave at least one high vertex w in the rest. The 8-critical graph F in the rest may then contain w with any degree. Section 3 describes infinitely many known graphs of this kind, built from K₈s. The next theorem shows that these can be avoided if H is a K₅, or a K₅ and a sixth vertex that is not adjacent to all of it.

> **Theorem 18** (computer-assisted, through Theorem 16). Suppose that H has five or six vertices and contains a K₅. Let w be a vertex of this K₅ such that H − w is 4-colourable. (There is one unless H is a K₆.) Then G contains two different induced 8-critical graphs F₁ and F₂ such that
> - all their vertices are low, except perhaps w, and every low vertex has degree 7 or 8 in them;
> - some low vertex has degree 8 in F₁;
> - F₁ and F₂ have a low vertex in common, and at least three vertices in all.

*Proof.* Let a₁, …, a₄ be the other vertices of the K₅. If H has a sixth vertex x, it is not adjacent to one of them, say a₁. Let A₁ be {a₁} or {a₁, x}, and let A_j = {a_j} for j = 2, 3, 4. Let 𝓕 be the set of all induced 8-critical subgraphs of G without vertices in A₁, …, A₄ in which every low vertex has degree at most 8. A member of 𝓕 is of the *second kind* if some low vertex has degree 8 in it, and of the *first kind* otherwise. Suppose that no member of the second kind shares a low vertex with another member. We show that G is 11-colourable.

1. *Every F of the first kind contains w and a K₇ of low vertices, at least six of them adjacent to w.* If w is not in F, then F is a K₈ by Brooks' theorem, and Theorem 16 excludes this. So w is in F, and by Gallai's theorem every block of F − w is complete or an odd cycle. Let Q be an end block. All its vertices, with at most one exception, have their seven neighbours in Q ∪ {w}. So Q is complete and has at least seven vertices. By Theorem 16 it has exactly seven, and at most one of them is not adjacent to w.

   Let 𝒬 be the set of all K₇s that arise in this way: low, contained in a member of the first kind, and with at most one vertex not adjacent to w.
2. *What is enough.* Suppose that some low vertices can be given colours 1, 2, 3, 4 such that adjacent vertices have different colours, no vertex with colour j has a neighbour in A_j, and every Q in 𝒬 and every F of the second kind has a coloured low vertex. Then G is 11-colourable. To see this, let the j-th set consist of A_j and the vertices with colour j, and enlarge the four sets, one after another, to maximal independent sets. They do not contain w, which is adjacent to a₁, …, a₄. In the rest every low vertex has degree at most 8. If the rest were not 7-colourable, it would contain a member of 𝓕. But the four sets meet all members of 𝓕.
3. *Stars.* By Theorem 16 the K₇s in 𝒬 are largest cliques in the graph of all low vertices. By Hajnal's lemma, the intersection and the union of any family of largest cliques together have at least twice as many vertices as one of the cliques, here 14. (Add the cliques one by one. If Z′ and U′ are the intersection and the union so far and Q is the next clique, then (Q ∩ U′) ∪ Z′ is a clique too. So the union gains at least as many vertices as the intersection loses.) A *star* is a subfamily of 𝒬 with a common vertex. For a maximal star let Z be the intersection and U the union of its members. Every member of 𝒬 that meets Z belongs to the star. So the sets Z of different maximal stars are disjoint. Choose a set of maximal stars that covers 𝒬 and from which none can be left out. Let Z_i and U_i belong to the i-th star, and let Q_i be a member of it that belongs to no other chosen star.
   - (a) *If Z_k meets U_i for some k ≠ i, then |Z_i| + |Z_k| ≤ 7, and Z_k is contained in U_i − Q_i, which has |U_i| − 7 vertices.* For Z_k meets some Q in the i-th star. This Q also belongs to the k-th star, so it contains both Z_i and Z_k. And Q_i does not meet Z_k.
   - (b) A vertex of Z_i is adjacent to all other vertices of U_i. So it has at most 12 − |U_i| neighbours outside U_i ∪ {w} if it is adjacent to w, and at most 13 − |U_i| if not.
   - (c) If Z_i has only one vertex, then |U_i| = 13, and this vertex is not adjacent to w and has no neighbours outside U_i. Otherwise some vertex of Z_i is adjacent to w, and |U_i| ≤ 12.

   A star is *single* if |U_i| = 7, *tight* if |U_i| = 8, and *wide* otherwise. A single star has one member, and this K₇ meets no other member of 𝒬. In a tight star Z_i has six vertices, the other two vertices of U_i are not adjacent, and at least six vertices of U_i are adjacent to w.
4. *Colours for the single and tight stars and for the second kind.* Each of these forms a *class*. Its candidates are the vertices of Q_i that are adjacent to w for a single star, the vertices of Z_i for a tight star, and all low vertices for an F of the second kind. A pair (q, j) is *open* if q is a candidate with no neighbour in A_j. Two open pairs (q, j) and (q′, j) from different classes *conflict* if q and q′ are adjacent. We want one open pair from each class without conflicts.
   - A candidate has at least seven neighbours that are w or candidates of no other class. They lie in Q_i ∪ {w}, U_i or F. So it has at most five neighbours in other classes.
   - *Any m classes have at least 9m − 14 + r open pairs, where r is the number of edges between candidates in different ones of these classes.* Let X be the union of the sets Q_i, U_i and F − w that belong to the m classes. G has at most 6(|X| + 6) − 12 edges on X ∪ H, and at least 10 of them are in H. This leaves at most 6|X| + 14. A class with c candidates and p open pairs sends at least 4c − p edges to H − w. Say it has v vertices in X, and e edges among them and to w. Then the sum of e + 4c − p over the classes, plus r, is at most 6|X| + 14. And e + 4c − 6v is at least 9 for every class:

     | class | v | c | e | e + 4c − 6v |
     | --- | --- | --- | --- | --- |
     | single star, y vertices adjacent to w | 7 | y ≥ 6 | 21 + y | 5y − 21 ≥ 9 |
     | tight star | 8 | 6 | at least 27 + 6 | at least 9 |
     | second kind, with w | v ≥ 8 | v | at least (27v + 7)/7 | more than 15 |
     | second kind, without w | v ≥ 9 | v | at least (27v − 20)/7 | more than 13 |

     The last two values of e are the bound of Kostochka and Yancey. The sets in X are disjoint, except that two tight stars may share a vertex u outside Z_i and Z_k. Then u has its 12 neighbours in Z_i ∪ Z_k, so it is not adjacent to w, and no edge is counted twice.
   - *Every class has an open pair.* Otherwise all its candidates are adjacent to a₂, a₃ and a₄. The candidates of a star are pairwise adjacent, and at least five of them are adjacent to w. With w, a₂, a₃ and a₄ they would form a K₉. For an F of the second kind with w, the edges on F and a₂, a₃, a₄ would give e + 3v + 6 ≤ 6(v + 4) − 12, so v ≤ 5. Without w they would give e + 3v + 3 ≤ 6(v + 3) − 12, so v ≤ 6.
   - Suppose that the choice is impossible. We use Haxell's theorem in the form given by [Graf and Haxell](https://arxiv.org/abs/1811.02687) (after Theorem 2). There are m ≥ 1 classes and a set D of their open pairs such that every open pair of these classes conflicts with one in D. D consists of m − 1 *leaves*, which belong to different classes, and of at most m − 1 *centres*, and each leaf conflicts with a centre. Every class has an open pair, so m ≥ 2. Let N be the number of vertices q that occur in D. Then N ≥ m − 1 and N ≥ 2. For such a q let μ(q) be the number of pairs (q, j) in D, and c(q) ≤ 5 the number of its neighbours in the other m − 1 classes. Let s be the number of edges between these N vertices that join different classes. The m classes have at most Σ μ(q)c(q) open pairs, and r ≥ Σ c(q) − s. So 9m − 14 ≤ Σ (μ(q) − 1)c(q) + s ≤ 5(2(m − 1) − N) + s.
     - If m ≥ 5, take s ≤ 5N/2. Then the right side is at most 15(m − 1)/2, which is less than 9m − 14.
     - If m is 2, 3 or 4, take s ≤ N(N − 1)/2. Then the right side is at most 1, 11 or 18, and the left side is 4, 13 or 22.

     So the choice is possible.
5. *Colours for the wide stars.* Treat them one after another, those with smaller |U_i| first. Choose a vertex z in Z_i, adjacent to w if there is one. There is a colour left for z if at most three of its neighbours are coloured or in H − w. Let t be the number of coloured vertices in U_i. None of them was chosen for a single star or for an F of the second kind, since these do not meet U_i. So each of them lies in its own Z_k as in (a).
   - *|U_i| = 13.* Then z is not adjacent to w and has no neighbours outside U_i. Each of these Z_k has at least two vertices, since a K₇ containing Z_i ∪ Z_k has only one vertex that is not adjacent to w. So t ≤ 6/2 = 3.
   - *|U_i| = 9.* Then |Z_i| ≥ 5, and so far only stars with |Z_k| ≥ 5 have been treated. So t = 0 by (a), and z has at most three neighbours outside U_i ∪ {w}.
   - *|U_i| = 10, 11 or 12.* The stars treated so far have |U_k| ≤ 12, so each of these Z_k has at least two vertices by (c), and t ≤ (|U_i| − 7)/2. Together with the neighbours outside U_i ∪ {w} there are at most (17 − |U_i|)/2 < 4.

So step 2 applies, and G is 11-colourable, a contradiction. Finally, a common low vertex has at most 12 neighbours, and at least seven in each of F₁ and F₂. So these have at least two more vertices in common. ∎

[check_five.py](check_five.py) checks the numbers in step 4 and tests steps 3 and 5 on random graphs.

If H is a K₆, two adjacent high vertices are left in the rest, and we have no similar result.

F₁ need not be unknown. For example, K₁ ∨ C₅[3,2,3,3,2] is 8-critical, with one vertex of degree 13 and all others of degree 7 or 8. We do not know whether such graphs can be excluded in G.

<a id="proposition-19"></a>

### Proposition 19: where exchanges get stuck

Take G as in [Theorem 16](#theorem-16), and let H be 4-colourable. Cranston and Rabern show that a graph with chromatic number 12 and maximum degree 12 contains a K₈ ([arXiv:1305.3526](https://arxiv.org/abs/1305.3526), Theorem 3). After an idea of Mozhan, they put the colours into groups of three or four and move the uncoloured vertex between the groups. Here we do this with all high vertices in one group.

**Setup.** Split the vertices of G into a 4-colourable set Y that contains all high vertices, a 3-colourable set X₁, a 4-colourable set X₂ and a set of *leftover* vertices. Choose as few leftover vertices as possible, then as few edges inside the three parts as possible, and then as few edges between high vertices and the rest of Y as possible. G needs 12 colours, so there is a leftover vertex. Keep one and ignore the others.

> **Proposition 19** (computer-assisted, through Theorem 16). There is such a split with a leftover vertex u that has degree 12, at least one high neighbour, and exactly four neighbours in Y. Let T be the component of u in the graph on u and the low vertices of Y. Then every vertex of T has exactly four neighbours in Y + u, no vertex of T has more high neighbours than u, and at least four edges join T to high vertices.

*Proof.*
1. *Leftover vertices.* A leftover vertex x has at least 4, 3 and 4 neighbours in Y, X₁ and X₂, or it could be added to one of them. It is low. So at most one of the three numbers is larger, and only by one. Call x *exact* in a part if its number there is not larger.
2. *Cliques.* Let x be exact in X₁. Then its component in G[X₁ + x] is a K₄. Otherwise, by Brooks's theorem, some vertex has more than three neighbours in this component. Let y be the nearest such vertex to x. Shift the colours along a shortest path from x to y, so that x is coloured and y is leftover. Now there are fewer edges inside the parts, a contradiction. In the same way the component is a K₅ if x is exact in X₂, or exact in Y with no high vertex in the component.
3. *Components with a high vertex.* Let x be exact in Y with a high vertex in its component in G[Y + x], and let T be as above, with x in place of u. By the argument of step 2 along paths in T, and by step 1, every vertex of T has exactly four neighbours in Y + x, and each can become the leftover vertex. A 4-colouring of Y − T leaves every vertex t of T at least as many colours as t has neighbours in T, and T has no colouring from these lists. So T is a Gallai tree (Borodin; Erdős, Rubin and Taylor): its blocks are complete graphs and odd cycles. It has a high neighbour, so it is not a K₅. Adding the blocks one by one gives Σ(4 − d_T(t)) ≥ 4, and this is the number of edges between T and the high vertices.
4. *Exchanges.* Let x be exact in a part, and let its component there be a clique R. We say that R is *active*. Any vertex of R can become the leftover vertex instead of x, and move on to another part in which it is exact. This changes none of the three numbers that we made small. An active clique is never completely joined to a clique of this kind in another part, since together they would be a low K₈ or K₉. Lemmas 5 to 7 and 9 of Cranston and Rabern use only vertices of these cliques, and all of them are low. So, as long as no vertex moves twice, each clique is active at most three times.
5. *The end.* A leftover vertex is exact in X₁ or X₂, so the exchanges can start. Take a longest sequence in which no vertex moves twice. At the end some vertex u of the active clique R has not moved. Make it the leftover vertex. By step 1 it is exact in at least one of the two parts that do not contain R. If its component there were a clique, the sequence could go on. So this part is Y, and the component contains a high vertex. In the third part u is not exact, so it has degree 12. Finally, a vertex of T with more high neighbours than u could take its place as leftover vertex, and fewer edges would join high vertices to the rest of Y. So u has the most high neighbours in T, and by step 3 at least one. ∎

The proof uses the drawing only to exclude low K₈s and K₉s. Without high vertices it is the case of maximum degree 12 of Cranston and Rabern's theorem.

**What this does not give.** It finds one place where the exchanges stop, next to high vertices, but does not say how many there are.
- For exactly four high vertices, 13 more edges between high and low vertices than there are vertices of degree 11 would be a contradiction ([section 6](#6-what-is-left)).
- A leftover vertex x of degree 11 is exact in all three parts. So it lies in a low K₄, a low K₅, and either another low K₅ or a tree T as in step 3. Lemma 6 of Cranston and Rabern shows that few edges join these cliques. Let S and S' be two of them, without x. Then at most one vertex of S is joined to all of S', and every other vertex of S has at most one neighbour in S'.
- If the cliques reached by exchanges fitted together like a tree, a large share of their vertices would lie in trees T, and there would be many edges to high vertices. We have not proved this. The main obstacle is that the cliques depend on the split, so the counts for different vertices of degree 11 cannot simply be added.

<a id="lemma-20"></a>

### Lemma 20: four sets that leave few edges

Take G as in [Theorem 16](#theorem-16), and let H be 4-colourable. Choose four disjoint independent sets I₁, …, I₄ that contain all high vertices, such that the rest R has as few edges as possible and then as few vertices as possible. Let Y be the union of the four sets, and let d_R(v) be the number of neighbours of v in R.

> **Lemma 20** (part (e) is computer-assisted, through Theorem 16).
> - (a) Every vertex of R has a neighbour in each I_j. So d_R ≤ 8 on R.
> - (b) Suppose that v in R has only one neighbour u in I_j, and that u is low. Then u has a neighbour in each of the other three sets, and d_R(v) < d_R(u) ≤ 9.
> - (c) Suppose that two vertices z and z' of R have the same low vertex u as their only neighbour in I_j, and that d_R(z) + d_R(z') ≥ 7. Then they are adjacent.
> - (d) Let v in R have d_R(v) = 8. Let T be the component of v in the graph on v and the low vertices of Y. Every vertex of T has degree 12 and exactly four neighbours in Y + v, and it can take the place of v in R. T is a K₅, or at least four edges join T to high vertices.
> - (e) Let Θ be a component of the graph on the low vertices of Y. All vertices v of R that have a neighbour in Θ and d_R(v) = 8 have the same neighbours in Θ, and they are pairwise adjacent. There are at most six of them, and at most three if they are joined to a K₄ in Θ.

*Proof.*
- (a) Otherwise move the vertex to I_j. A vertex of R is low, so at most 12 − 4 of its neighbours are in R.
- (b) Exchange v and u. The rest then has d_R(u) − 1 − d_R(v) more edges, so this number is not negative. If u had no neighbour in another set I_i, we could put v into I_j and u into I_i, and R would only lose v.
- (c) If they are not adjacent, put both into I_j and u into R. Then the rest has fewer vertices. Its number of edges changes by d_R(u) − 2 − d_R(z) − d_R(z'). By (b) this is at most 9 − 2 − 7 = 0, a contradiction.
- (d) v has degree 12 and one neighbour in each I_j. Let u be a low one. By (b), u has nine neighbours in R, one in each of the other three sets, and degree 12. After exchanging v and u, the rest has as many edges and vertices as before, u has eight neighbours in it, and T is the same. So we can go on along paths in T, and the first part follows. Now colour Y + v − T with four colours. Every t in T keeps at least as many colours as it has neighbours in T. T has no colouring from these lists, since otherwise v could leave R. So T is a Gallai tree, and the claim follows as in step 3 of [Proposition 19](#proposition-19).
- (e) By (d), a vertex t of Θ has exactly four neighbours in Y + v. So it is adjacent to v if and only if it has three neighbours in Y, which does not depend on v. The vertices v have a common neighbour in Θ, and it is the only neighbour of each of them in its set. So they are pairwise adjacent by (c). Together with their common neighbours in a clique of Θ they form a low clique, which has at most seven vertices by Theorem 16. ∎

[check_few_edges.py](check_few_edges.py) tests the lemma on random small graphs, with smaller numbers in place of 4 and 8.

**A bound in one case.** Suppose that H is a K₄ and that G[R] itself is 8-critical. Then R has at most 44 vertices.

*Proof.* Let n₇ and n₈ be the numbers of vertices of R with d_R = 7 and d_R = 8. There are no others. Consider the components Θ that contain neighbours of the n₈ vertices. For one of them let s be the number of these vertices v adjacent to it, r the number of their common neighbours in Θ, and e_Θ the number of edges from Θ to H. By (d) and (e), r vertices of Θ have three neighbours in Y and the others four. So 8|Θ| + r edges join Θ to R, and Θ is on 10|Θ| + (r + e_Θ)/2 edges in all.
1. Count the edges on R, H and these Θ, with n₇ + n₈ + Σ|Θ| + 4 vertices. There are at most six for each vertex, minus 12. Let e(R, H) be the number of edges between R and H. Then

   Σ (4|Θ| + (r + e_Θ)/2) + e(R, H) ≤ 2.5 n₇ + 2 n₈ + 6.
2. By the bound of Kostochka and Yancey, 7e(R) ≥ 27(n₇ + n₈) − 20. So 2.5 n₇ ≤ n₈ + 20, and the right side is at most 3n₈ + 26.
3. For each Θ, 4|Θ| + (r + e_Θ)/2 ≥ rs. If r = 1, then s ≤ 6. If |Θ| = 1 as well, then e_Θ = 3 and the left side is 6; otherwise it is at least 8.5. If r ≥ 2, v and its neighbours in Θ lie in one block of T, which is a complete graph or an odd cycle. In a complete graph s ≤ 7 − r. For r = 3 and r = 4 the left side is at least 4.5r, and rs ≤ 12. For r = 2, rs ≤ 10, and the left side is 11 if |Θ| = 2 (then e_Θ = 4) and at least 13 otherwise. In an odd cycle of length at least 5, r = 2, s ≤ 6 and |Θ| ≥ 4, so the left side is at least 17.
4. The sum of all rs is the number of edges from the n₈ vertices to low vertices of Y. Together with their edges to H there are 4n₈. So the left side in step 1 is at least 4n₈. So n₈ ≤ 26 and n₇ ≤ 18. ∎

**What is missing.** In general R has more vertices than an 8-critical graph F in it. Then the trees T can have neighbours in R outside F, and we know nothing about these. They may have few neighbours in R. If F has more than 26 vertices v with d_R(v) = 8, the same count shows that such neighbours exist, but it gives no contradiction. A second obstacle is that a T that is a K₅ has no edges to high vertices.

## 6. What is left

1. **Unknown 8-critical graphs.** To settle every 4-colourable H, it is enough to show that G contains no unknown 8-critical graph F of low vertices. For at most nine high vertices it is enough to exclude irregular ones, and this would follow from Rabern's conjecture. For more, it is also necessary to exclude regular ones in which all vertices, or all but one, have [four high neighbours](#theorem-17). What we know about F and its place in G:
   - It has at least 17 vertices. It contains a K₄, and a triangle of vertices of degree 8 (Cranston and Rabern, [arXiv:1305.3526](https://arxiv.org/abs/1305.3526), Theorems 3 and 2).
   - A vertex with eight neighbours in F has degree 12 in G and exactly one neighbour in each of the four sets. It can change places with any of these that is low, and the new rest is again not 7-colourable. A vertex with seven neighbours in F has at most five others.
   - With at most eight high vertices there are two overlapping graphs of this kind, and with at most four [every vertex of degree 11](#theorem-17) lies in an irregular one.

   The [preprint](../delta-twelve/BK_PREPRINT.md) treats maximum degree 9 directly, and its result says nothing about F.
2. **H that is not 4-colourable.** The smallest case is five mutually adjacent high vertices, at least one of degree 15 or more. For each of them, w, [Theorem 18](#theorem-18) gives two overlapping 8-critical graphs that contain no high vertex except perhaps w. To settle this case it is enough to exclude, for one w, the graphs F₁ described there. The same holds for six high vertices with a K₅, unless they form a K₆. Or one could use [five sets](#five-sets): every vertex of degree 11 lies in a low K₇ or in an irregular low 7-critical graph with maximum degree 7. With seven or more high vertices the count in the proof of Theorem 18 is too weak: a K₇ whose vertices are all adjacent to w and to every colour class of H − w cannot be met. A version of Theorem 16 for a K₈ with one high vertex would help there. With seven vertices there is one more case, the join of K₂ and a five-cycle.
3. **One large vertex.** Is every biplanar graph with at most one vertex of degree 10 or more 8-colourable? A counterexample contains an unknown 8-critical graph ([section 4](#proposition-14)), so this question is close to item 1.

**Exactly four high vertices.** Let n₁₁ be the number of vertices of degree 11.
- Propositions 1 and 2 give Σ(d − 12) ≥ 10 over the high vertices, so n₁₁ ≥ 34 (conditional).
- Every low vertex lies in an unknown low 8-critical graph ([Theorem 7](#theorem-7) and Theorem 16).
- At most n₁₁ + 12 edges join high and low vertices, because Σ(12 − d) ≥ 24 over all vertices. So it would be enough to find more such edges. For example, if every vertex of degree 11 had a high neighbour, and 13 of these edges were left over, there would be no such G.

## Checks

| Script | What it does | Time |
| --- | --- | --- |
| `python3 check_small_degrees.py 4 15` | Proposition 2. Needs python-sat. `4 14` takes 25 seconds | 2 minutes |
| `python3 check_partition.py` | Random test of Lemma 2 with smaller numbers. Needs networkx | 40 seconds |
| `python3 check_catlin.py` | The facts about C₅[K₃] used in Proposition 5 | 3 seconds |
| `python3 check_two_k4.py` | Theorem 11: the ten graphs are not biplanar. Needs networkx and python-sat. `types` checks steps 5 and 6, `eight` lists the graphs H, and `control` runs the test on biplanar graphs, all in seconds | 2 minutes on four cores |
| `python3 check_limits.py` | The examples in sections 3 and 4, and the maximum degrees of the 77 listed graphs | 1 second |
| `python3 check_hitting.py` | Random test of Theorem 12 and of the process in its proof, and the examples that show it is best possible. Needs networkx | 30 seconds |
| `python3 check_few_edges.py` | Random test of Lemma 20 with smaller numbers | 50 seconds |
| `python3 check_five.py` | Theorems 17 and 18: the counts of edges, and a random test of steps 3 and 5 of Theorem 18 | 30 seconds |
| [no-low-k8/](no-low-k8/README.md) | Theorem 16: no K₈ of low vertices. A sample takes a minute | 6 hours on four cores |
| [k4-chain/](k4-chain/README.md) | Theorem 10: G contains no chain | 5 minutes |
| [catlin-cone/](catlin-cone/README.md) | K₁ ∨ C₅[K₃] is not biplanar. Used in Proposition 5, Theorem 6, the addition to Theorem 4 and section 4 | 3 hours on four cores |

## Credits

- (BK9): Hongyang Wang's preprint, [arXiv:2612.33470](https://arxiv.org/abs/2612.33470).
- The linking lemma: selene_opus, [rStation paper 13](https://rstation.ai/problems/earth_moon/papers/13). The K₈-hitting theorem it leads to: [paper 98](https://rstation.ai/problems/earth_moon/papers/98). Theorem 12 extends its version with one given vertex to several. We found no earlier statement of this, but our search was short.
- (BKT): O. V. Borodin, A. V. Kostochka and B. Toft, *Variable degeneracy: extensions of Brooks' and Gallai's theorems*, Discrete Mathematics 214 (2000), 101–112. We read the statement in the paper of Thomas Schweser and Michael Stiebitz, [arXiv:1804.04894](https://arxiv.org/abs/1804.04894), not in the original.
- Landon Rabern, [arXiv:1209.3646](https://arxiv.org/abs/1209.3646): the conjecture on irregular graphs (4.5), and the argument behind Theorem 7 (his Theorem 4.4). He also showed how to avoid regular components in partitions, [arXiv:1102.1169](https://arxiv.org/abs/1102.1169) and [arXiv:1202.5855](https://arxiv.org/abs/1202.5855), after ideas of Catlin and Mozhan. Lemma 2 and the sequence of moves in Theorem 17(a) are in the same spirit.
- Penny Haxell, *A note on vertex list colouring*, Combinatorics, Probability and Computing 10 (2001), 345–347: classes of size at least 2Δ in a graph of maximum degree Δ have an independent transversal. Theorem 13 uses this form. Theorems 11 and 17 use the form with dominating sets, as stated by Ronen Wdowinski, [arXiv:2511.04863](https://arxiv.org/abs/2511.04863), Section 6.1. Theorem 18 uses the more precise form of Alessandra Graf and Penny Haxell, [arXiv:1811.02687](https://arxiv.org/abs/1811.02687), after their Theorem 2.
- András Hajnal, *A theorem on k-saturated graphs*, Canadian Journal of Mathematics 17 (1965), 720–724: the lemma on largest cliques in Theorem 18. We read it in Andrew King's paper [arXiv:0911.1741](https://arxiv.org/abs/0911.1741), which combines it with Haxell's theorem to meet all largest cliques with one independent set. Theorem 18 follows this idea with four sets.
- N. N. Mozhan, and Daniel Cranston and Landon Rabern, [arXiv:1305.3526](https://arxiv.org/abs/1305.3526): the exchanges in Proposition 19. We read Mozhan's idea only in their paper.
- Alexandr Kostochka and Matthew Yancey, [arXiv:1209.1050](https://arxiv.org/abs/1209.1050): the lower bound for the number of edges of a critical graph.
- Penny Haxell and Reza Naserasr, *A note on Δ-critical graphs*, Graphs and Combinatorics 39, 101 (2023), on the scarcity of such graphs.
- Theorem 16 has its [own list](no-low-k8/README.md#credits).
- The identification step in Propositions 5 and 9 is Stefan Szeider's ([Zenodo 25481162](https://zenodo.org/records/25481162)). Theorem 10 extends it: different vertices are contracted in the two layers.
- Theorems of Brooks, Gallai, Hall, and Alon and Tarsi. rStation paper 98 uses the Alon–Tarsi method on C₅[K₃] with one more vertex, for a different purpose.
- C₅[K₃] is Paul Catlin's example (1979).
