# Exactly four or five high-degree vertices

*24 December 2026. Continues [the first note](README.md). **Not independently reviewed.** The proved interval stays 9 ≤ χ₂ ≤ 12.*

Throughout, G is a smallest biplanar graph that needs 12 colours: fewest vertices, then fewest edges. So G is 12-critical, every degree is at least 11, and at least 24 vertices have degree 11. A vertex is **high** if its degree is at least 13 and **low** otherwise. H is the set of high vertices, and "low" graphs consist of low vertices of G.

"8-critical" means that the chromatic number is 8 and that deleting any vertex lowers it. A graph is **irregular** if its degrees are not all equal. "Conditional" means conditional on the [preprint](../delta-twelve/BK_PREPRINT.md), used only through (BK9): a graph with maximum degree at most 9 and no K₉ is 8-colourable.

## Results

| If | then | Status |
| --- | --- | --- |
| \|H\| ≤ 6 and no five vertices of H are mutually adjacent | G contains an **irregular** low 8-critical graph F with maximum degree 8 | Not using the preprint. Hand proof for \|H\| ≤ 5 ([Theorem 4](#theorem-4)); for \|H\| = 6 it needs two computer proofs as well ([addition](#addition)) |
| \|H\| = 5, all mutually adjacent, and one of them, w, has degree 13 | the same, but w may be a vertex of F; or all nine neighbours of w outside H are adjacent to all of H | Hand proof, not using the preprint ([Proposition 6](#proposition-6)) |
| \|H\| = 4 | some vertex of H has degree at least 16 | Conditional. Computer check ([Proposition 2](#proposition-2)), with a hand proof up to degree 14 |
| \|H\| = 4 and one of them has degree 13 | the other three have degrees at least 14, 15 and 16 | Conditional. Hand proof ([Proposition 1](#proposition-1)) |
| \|H\| = 5 | some vertex of H has degree at least 15 | Conditional. Hand proof ([Proposition 3](#proposition-3)) |

**Why F matters.** Nobody knows an irregular 8-critical graph with maximum degree 8, and [Rabern conjectured in 2012](https://arxiv.org/abs/1209.3646) (Conjecture 4.5) that there is none. If he is right, then H contains five mutually adjacent vertices, or it has at least seven vertices.

So four high vertices are not settled. They are reduced to a conjecture about colouring that does not mention planarity.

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

This is a theorem of Borodin, Kostochka and Toft ([2000](https://doi.org/10.1016/S0012-365X(99)00221-6)). We use the statement in [Schweser and Stiebitz](https://arxiv.org/abs/1804.04894), Theorem 2.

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

<a id="addition"></a>
### Addition to Theorem 4: C₅[K₃] and six high vertices

C₅[K₃] is regular, and it is the only 8-critical graph with maximum degree 8 that anyone knows ([Haxell and Naserasr 2023](https://doi.org/10.1007/s00373-023-02696-y)). It can be excluded as well, with a computer proof.

> In Theorem 4, F can be chosen different from C₅[K₃]. If G has exactly six high vertices, F can be chosen irregular.

*Proof.* We show that the set I₁ in the proof of Theorem 4 can be chosen such that it also meets every induced C₅[K₃] of low vertices. Let M be one of these. It has 15 vertices, all of degree 8 in M, and 60 edges.

1. *In every 11-colouring of G − M, each vertex of M has exactly four neighbours outside M, and these have the same four colours for every vertex of M.* Each vertex of M has at most four outside neighbours, so at least seven colours are free at it. G is not 11-colourable, so M cannot be coloured from these lists. The claim follows from this fact: **C₅[K₃] can be coloured from any lists of at least seven colours, unless all lists are the same 7-set.**
   - To prove the fact, shrink the lists to seven colours each, not all equal. Then some neighbours x and y have different lists. Give x a colour that is not in the list of y. It remains to colour M − x, where y and the non-neighbours of x still have seven colours and the other neighbours of x at least six.
   - By the theorem of Alon and Tarsi this is possible if the product of (x_u − x_v) over the edges uv of M − x contains a monomial with nonzero coefficient whose exponents are less than these list sizes. [check_catlin.py](check_catlin.py) confirms this for both kinds of edge xy.
2. *A low vertex y outside M has at most two neighbours in M.* It has degree at most 12, so it is not adjacent to all of M. Suppose it has a neighbour in M, and suppose that in some 11-colouring of G − M its colour could be changed while the others are kept. That would change the colours seen by its neighbours in M but not those seen by the rest of M, which contradicts step 1. So y has neighbours of all ten other colours outside M, and at most 12 − 10 = 2 neighbours in M.
3. *Two such subgraphs M ≠ M′ are disjoint.* Suppose Y = M ∩ M′ is not empty. A vertex of Y has eight neighbours in M′ and at most four of them are outside M, so it has at least four neighbours in Y. By step 2, a vertex of M′ outside Y has at most two neighbours in Y. All three vertices of a triangle of M′ have the same neighbours apart from each other, so no triangle of M′ meets Y in one or two vertices. So Y consists of whole triangles, and some triangle of M′ outside Y is joined to one inside Y. Its vertices have three neighbours in Y. Contradiction.
4. *M is disjoint from every K₈ of low vertices.* Let Q be such a K₈ meeting M. M has no K₇, so Q has a vertex outside M, and by step 2 it has at most two neighbours in M. So |Q ∩ M| ≤ 2. A vertex of Q ∩ M then has eight neighbours in M and at least six in Q outside M, more than 12 in all.

So these graphs and the K₈s can be treated together. K₁ ∨ C₅[K₃] is not biplanar ([computer proof](catlin-cone/README.md)), just like K₉. That is all that [Lemma 2 of the K₈-hitting note](../agent-4/FIRST_STAGE_K8_HITTING.md) needs in order to choose one vertex from each.

*Six high vertices.* Choose I₁ in this way, and suppose that there is no irregular F. Then n ≥ 17. By (1), H − I₁ has five vertices and at most four edges. It is not 2-colourable, so it consists of a triangle abc, two more vertices, and at most one more edge.
- *All 3-colourings of H − I₁ lead to the same F.* The graph L does not depend on the colouring. In Lemma 2, F lies in a block D of L and contains D − z. The vertices of D − z have eight neighbours in D, so if F is regular it cannot be D − z, and F = D. Suppose two colourings lead to different blocks, with n₁ and n₂ vertices. They share at most one vertex and no edge. As in (1), all their vertices but at most two have three neighbours in H − I₁, and counting gives n₁ + n₂ ≤ 21. But both numbers are at least 17.
- *So the three neighbours in H − I₁ of a vertex v of F − z have different colours in every 3-colouring of H − I₁.* Suppose that one of them is d, not in the triangle. It has at most one neighbour in H − I₁, so it is not adjacent to one of the other two, say p. Identify d and p. The result has four vertices and at most four edges, so it is 3-colourable. Contradiction.
- So all vertices of F − z are adjacent to a, b and c. Then (1) holds with A = {a, b, c}, and n ≤ 6. Contradiction. ∎

**With seven high vertices** a regular F is not excluded in this way. If it exists, (1) gives n ≤ 24, so it is an unknown graph on 17 to 24 vertices. If K₈ and C₅[K₃] are the only 8-critical graphs with maximum degree at most 8, then H contains K₅ or the join of K₂ and a five-cycle, or it has at least eight vertices.

<a id="cone-or-overlap"></a>
**Another property of the unknown graphs.** The set containing w can also be chosen last. Let I₂, I₃, I₄ be disjoint independent sets that contain the three colour classes of H − w, but not w. Suppose they cannot be enlarged: every low vertex outside them has a neighbour in each. Let 𝓕 be the set of all induced 8-critical subgraphs with maximum degree at most 8 in the rest without w. If the members of 𝓕 were pairwise disjoint, and K₁ ∨ F were not biplanar for any of them, then Lemma 2 of the K₈-hitting note would give an independent set that contains w and meets them all. So for every choice of the three sets,
- *either* two members of 𝓕 overlap, and at least one of them is unknown. The K₈s and C₅[K₃]s among them are disjoint: K₈s sharing 7 vertices do not occur in G ([Theorem 1 here](../delta-twelve/README.md)), and of two K₈s sharing 3 vertices at least one loses a vertex, because a shared vertex has all its neighbours in the pair and one of them in I₂;
- *or* K₁ ∨ F is biplanar for some F in 𝓕. Then F is unknown, and K₁ ∨ F is a nine-chromatic biplanar graph with at least 18 vertices.

### Theorem 5

> Suppose G has at most four high vertices. Then every vertex u of degree 11 lies in an induced 8-critical subgraph F of low vertices with maximum degree at most 8, and u has degree 7 in F. So F is a K₈ or irregular.

*Proof.* Colour G − u with 11 colours. At most four colours occur on high vertices. Let I₁, …, I₄ be four colour classes that contain all high vertices, and let R be the other seven classes together with u. While some vertex of R has no neighbour in some I_i, move it to I_i. During this, R − u stays 7-colourable. R itself never becomes 7-colourable, since G is not 11-colourable, so u stays in R. At the end every vertex of R has a neighbour in each I_i, so G[R] has maximum degree at most 8, and u has degree at most 7 in it. An 8-critical subgraph F of G[R] contains u, and its minimum degree is at least 7. If its maximum degree is 7, it is a K₈ by Brooks' theorem. ∎

This is close to the proof of Theorem 4.4 in [Rabern's paper](https://arxiv.org/abs/1209.3646).

*Consequence.* A K₈ of low vertices contains at most one vertex of degree 11 ([low-K₈ note](../low-k8/README.md)), and a K₈ in a pair sharing 3 contains none. So all vertices of degree 11 that lie in no irregular F lie in disjoint K₈s of low vertices, one in each.

### Proposition 6

Five mutually adjacent high vertices need five sets. With four sets one of them, w, has to stay in the rest. This is possible if w loses enough neighbours.

> Suppose H consists of five mutually adjacent vertices, and one of them, w, has degree 13. Then all nine neighbours of w outside H are adjacent to all five high vertices, or G contains an induced irregular 8-critical graph with maximum degree 8 whose vertices are low or equal to w.

*Proof.* Let N be the set of the nine neighbours of w outside H, and suppose that some vertex of N misses a high vertex.

*Some vertex y of N misses a high vertex and lies in every K₇ of G[N].* This is clear if there is no K₇ in N. Otherwise consider the pairs {p, q} in N for which N − {p, q} is a K₇. Each of them contains an end of every non-edge of G[N], and no single vertex does, since G has no K₉. If two non-edges are disjoint, all these pairs lie in the union of the two. If not, the non-edges form a triangle, and the pairs lie in it. So at least five vertices of N lie in none of the pairs, that is, in every K₇ of G[N]. They are mutually adjacent. Since G has no K₉, not all of them are adjacent to all of H.

*Four sets.* Let u₂ be a high vertex that y misses, and let u₁, u₃, u₄ be the other three besides w. As in Theorem 4 there is a maximal independent set I₁ of G that contains u₁ and meets every K₈ of low vertices. Put A₂ = {u₂, y} − I₁, A₃ = {u₃} and A₄ = {u₄}. Now L consists of w and low vertices. At least five neighbours of w have been removed, so it has at most 8 in L. A K₈ in L would contain w, and its other vertices would be a K₇ in N − y. So there is none, and Lemma 2 applies. If F were regular, (1) with |A| ≤ 4 and e(A) ≥ 3 would give n ≤ 12. ∎

## 3. Where the methods stop

**Three sets.** If four mutually adjacent high vertices have degree at most 15 and there is no K₉, a set S as in Lemma 1 always exists ([Proposition 2](#proposition-2)). For larger degrees it need not.

- *A biplanar example with degrees 18 and 19.* Take four mutually adjacent vertices a, b, c, d and five disjoint cliques: six vertices joined to a and c, six joined to b and d, four joined to c and d, five joined to a, b and c, and five joined to a, b and d. This graph has 30 vertices and is biplanar ([check_limits.py](check_limits.py) has the two layers).
  - A colour class of S contains at most one vertex of each clique, and none if it contains a high vertex joined to that clique. So S contains at most 3 − k vertices of a clique that is joined to k high vertices in S.
  - Take S = {a, b, …} with c and d outside, for example. Then c keeps d, four of the first clique, one of the third and four of the fourth: ten neighbours, one too many. In the same way some high vertex outside S keeps at least ten neighbours, whichever high vertices S contains.
- *Fewer vertices.* The same kind of graph exists on 23 vertices, with degrees 16, 16, 17 and 22.
- *Degree 16.* If we ask only for no K₉, S can already fail to exist when all four degrees are 16, for example on a graph with 22 vertices. That graph is not biplanar, since 21 of its vertices span 119 edges and the limit is 114. **We do not know whether there is a biplanar example with largest degree 16, 17 or 18.**

The two biplanar graphs need only eight colours. They show that a proof with three sets must use more than biplanarity, for example criticality or the average degree.

**Four sets.** Section 2 stops at irregular graphs F. There are two further limits.
- *Five mutually adjacent high vertices.* Five sets are needed. Then the rest has maximum degree 7 and must be 6-coloured, so every K₇ is an obstruction, and K₇s are not controlled in the way K₈s are.
- *Eight high vertices.* Let H be two disjoint K₄s, A and B, with no edges between them. Suppose a low K₈ consists of two halves Q₁ and Q₂, with A joined to all of Q₁ and B joined to all of Q₂. In every 4-colouring of H, each vertex of this K₈ sees all four colours. So no choice of four sets containing H can meet it. The chain A, Q₁, Q₂, B of four K₄s, each joined to the next, is biplanar ([check_limits.py](check_limits.py) has the two layers).

The chain is not excluded, but it is tight.

> **Proposition 7.** In a smallest counterexample G, let A, Q₁, Q₂, B be disjoint K₄s, each joined completely to the next, with all vertices of Q = Q₁ ∪ Q₂ low. Then every vertex of Q has degree 12, so it has exactly one further neighbour.

*Proof.* Suppose a vertex q₀ of Q has degree 11. By symmetry let q₀ ∈ Q₁. Take a vertex a of A. By the [identification step](../delta-twelve/README.md#1-the-identification-step) there are a vertex x of Q that is not adjacent to a, and an 11-colouring φ of G − Q in which no neighbour of x has the colour φ(a). So x lies in Q₂, and φ(a) does not occur on B. For q in Q let L(q) be the set of colours not used on the neighbours of q. Each list has at least six colours. The list L(q₀) consists of the seven colours not used on A. Since φ does not extend to G, Hall's condition fails for some set X of vertices of Q, and X has at least seven members.
- If q₀ ∈ X, then |X| = 8 and all lists lie in L(q₀). But φ(a) is in L(x) and not in L(q₀).
- If q₀ ∉ X, then X = Q − q₀, and all its lists are the same six colours. A vertex of Q₁ − q₀ does not have φ(a) in its list, but x does. ∎

**Using (BK9) as a black box.** One might remove three sets and keep one high vertex w. But (BK9) fails if a single vertex of large degree is allowed: K₁ joined to C₅[K₃] has one vertex of degree 15, all others have degree 9, it has no K₉, and it needs nine colours.

## 4. What is left

1. **Irregular F.** To settle four high vertices it is enough to show that G contains no irregular 8-critical graph F of low vertices with maximum degree 8. This would follow from Rabern's conjecture. What we know about F and its place in G:
   - It has at least 17 vertices, and it contains a triangle of vertices of degree 8 (Cranston and Rabern, [arXiv:1305.3526](https://arxiv.org/abs/1305.3526), Theorem 2).
   - A vertex with eight neighbours in F has degree 12 in G and exactly one neighbour in each of the four sets. It can change places with any of these that is low, and the new rest is again not 7-colourable. A vertex with seven neighbours in F has at most five others.
   - [Theorem 5](#theorem-5) and the [two alternatives above](#cone-or-overlap).

   The [preprint](../delta-twelve/BK_PREPRINT.md) treats maximum degree 9 directly, and its result says nothing about F.
2. **Five mutually adjacent high vertices**, at least one of degree 15 or more.
3. **Seven or more high vertices.** For seven that are 4-colourable, a regular F on 17 to 24 vertices is possible as well. With eight, every 4-colouring may use each colour twice, as for two disjoint K₄s. Then Theorem 4 does not apply, and the chain above has to be excluded by other means.

If there are exactly four high vertices, Propositions 1 and 2 also give Σ(d − 12) ≥ 10 over them, so G has at least 34 vertices of degree 11.

## Checks

| Script | What it does | Time |
| --- | --- | --- |
| `python3 check_small_degrees.py 4 15` | Proposition 2. Needs python-sat. `4 14` takes 25 seconds | 2 minutes |
| `python3 check_partition.py` | Random test of Lemma 2 with smaller numbers. Needs networkx | 40 seconds |
| `python3 check_catlin.py` | The facts about C₅[K₃] used in steps 1 and 3 of the addition to Theorem 4 | 3 seconds |
| `python3 check_limits.py` | The examples in section 3, and the maximum degrees of the 77 listed graphs | 1 second |
| [catlin-cone/](catlin-cone/README.md) | K₁ ∨ C₅[K₃] is not biplanar. Used only in the addition to Theorem 4 | a few hours |

## Credits

- (BK9): Hongyang Wang's preprint, [arXiv:2612.33470](https://arxiv.org/abs/2612.33470).
- The linking lemma: selene_opus, [rStation paper 13](https://rstation.ai/problems/earth_moon/papers/13). The K₈-hitting theorem it leads to: [paper 98](https://rstation.ai/problems/earth_moon/papers/98).
- (BKT): O. V. Borodin, A. V. Kostochka and B. Toft, *Variable degeneracy: extensions of Brooks' and Gallai's theorems*, Discrete Mathematics 214 (2000), 101–112. We read the statement in the paper of Thomas Schweser and Michael Stiebitz, [arXiv:1804.04894](https://arxiv.org/abs/1804.04894), not in the original.
- Landon Rabern, [arXiv:1209.3646](https://arxiv.org/abs/1209.3646): the conjecture on irregular graphs (4.5), and the argument behind Theorem 5 (his Theorem 4.4). He also showed how to avoid regular components in partitions, [arXiv:1102.1169](https://arxiv.org/abs/1102.1169) and [arXiv:1202.5855](https://arxiv.org/abs/1202.5855), after ideas of Catlin and Mozhan. Lemma 2 is in the same spirit.
- Penny Haxell and Reza Naserasr, *A note on Δ-critical graphs*, Graphs and Combinatorics 39, 101 (2023), on the scarcity of such graphs.
- The identification step in Proposition 7 is Stefan Szeider's ([Zenodo 25481162](https://zenodo.org/records/25481162)).
- Theorems of Brooks, Gallai, and Alon and Tarsi. rStation paper 98 uses the Alon–Tarsi method on C₅[K₃] with one more vertex, for a different purpose.
- C₅[K₃] is Paul Catlin's example (1979).
