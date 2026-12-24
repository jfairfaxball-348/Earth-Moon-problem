# Exactly four or five high-degree vertices

*24 December 2026. Continues [the first note](README.md). **Not independently reviewed.** The proved interval stays 9 ≤ χ₂ ≤ 12.*

Throughout, G is a smallest biplanar graph that needs 12 colours: fewest vertices, then fewest edges. So G is 12-critical, every degree is at least 11, and at least 24 vertices have degree 11. A vertex is **high** if its degree is at least 13 and **low** otherwise. "8-critical" means that the chromatic number is 8 and that deleting any vertex lowers it. "Conditional" means conditional on the [preprint](../delta-twelve/BK_PREPRINT.md), used only through (BK9): a graph with maximum degree at most 9 and no K₉ is 8-colourable.

## Results

H is the set of high vertices, and "low" graphs below consist of low vertices of G.

| If | then | Status |
| --- | --- | --- |
| \|H\| = 4 | some vertex of H has degree at least 16 | Conditional. Computer check ([Proposition 2](#proposition-2)), with a hand proof up to degree 14 |
| \|H\| = 4 and one of them has degree 13 | the other three have degrees at least 14, 15 and 16 | Conditional. Hand proof ([Proposition 1](#proposition-1)) |
| \|H\| = 5 | some vertex of H has degree at least 14 | Conditional. Hand proof ([Proposition 3](#proposition-3)) |
| H is 3-colourable after one vertex is removed, whatever its size and degrees | G contains a low 8-critical graph F with maximum degree 8 and no K₈ | Hand proof, not using the preprint ([Theorem 4](#theorem-4)) |
| \|H\| ≤ 4 | every vertex of degree 11 lies in a low 8-critical graph that is a K₈ or is not regular | Hand proof, not using the preprint ([Theorem 5](#theorem-5)) |
| \|H\| ≤ 5 and H is not a K₅ | the graph F of Theorem 4 can be chosen different from C₅[K₃] | Hand proof with a small computer check, not using the preprint ([Theorem 6](#theorem-6)) |

Theorem 4 covers every 4-colourable H with at most seven vertices, since one of its four colours is then used at most once.

**Why the last three rows matter.** Only one graph like F is known: C₅[K₃], Catlin's graph, a five-cycle with each vertex replaced by a triangle ([Rabern 2012](https://arxiv.org/abs/1209.3646), section 4.3). So a smallest counterexample with at most five high vertices, not all mutually adjacent, contains an 8-chromatic graph of maximum degree 8 that nobody has found. With at most four high vertices there are two cases. Either it contains an irregular one, which would refute Rabern's Conjecture 4.5, or each of its vertices of degree 11 (there are at least 24) lies in its own K₈ of low vertices.

This does not settle any number of high vertices. It says what would have to be excluded.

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

> Conditional. If G has exactly five high vertices, one of them has degree at least 14.

*Proof.* Suppose all five have degree 13. Each must be in S or lose four neighbours. They are not 3-colourable among themselves, and a graph on five vertices that is not 3-colourable contains a K₄. Let a, b, c, d be mutually adjacent and e the fifth.

1. *e misses one of the four and is adjacent to another.* Say e misses a and is adjacent to d. Take S = {a, e, b, c} with classes {a, e}, {b}, {c}. Then d has lost four.
2. *e misses all four.* Take any labelling of the four and S = {a, e, b, c} again. Now d has lost three. If some outside neighbour x of d misses b or c, add x to that class. If no labelling allows this, all ten outside neighbours of each of the four are adjacent to all four. These ten contain a nonadjacent pair x, y, and S = {a, e, b, x, y} with classes {a, e}, {b}, {x, y} works: c and d have each lost a, b, x and y.
3. *All five are mutually adjacent.* Each has nine outside neighbours.
   - *Some outside vertex x is adjacent to at least two of the five but not to all.* Say it is adjacent to d and e and misses a. Take S = {a, x, b, c} with classes {a, x}, {b}, {c}.
   - *Otherwise* let T be the outside vertices adjacent to all five. All other outside vertices are adjacent to at most one. T has no K₄. If |T| = 9, it has a nonadjacent pair x, y, and S = {a, b, x, y} works. If |T| ≤ 8, then d and e have neighbours x and y adjacent to no other high vertex. Take S = {a, x, b, y, c} with classes {a, x}, {b, y}, {c}. ∎

## 2. Removing four sets

Now suppose that H can be coloured with four colours. Remove four sets instead of three, one containing each colour class. No high vertex is left, and every low vertex loses at least four neighbours, so what remains has maximum degree at most 8. If it is 7-colourable, G is 11-colourable. So there must be an 8-critical graph in what remains, however the four sets are chosen.

### Theorem 4

> Suppose that H − w is 3-colourable for some vertex w in H. Then G has an induced 8-critical subgraph F of low vertices with maximum degree 8 and no K₈.

*Proof.*

*The K₈s of low vertices.* Two of them are disjoint, or they form an isolated pair sharing 3 or 7 vertices ([K₈ overlap note](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md), sections 2 to 4). That note assumes maximum degree 12 everywhere, but its argument uses only the degrees of the vertices in the K₈s. Pairs sharing 7 do not occur in a smallest counterexample ([Theorem 1 here](../delta-twelve/README.md)). In a pair sharing 3, the three shared vertices have all their neighbours inside the pair.

*One set for all of them.* Let Q₁, …, Q_r be the K₈s of low vertices that are not in pairs. They are disjoint, and w is outside them. By [Lemma 2 of the K₈-hitting note](../agent-4/FIRST_STAGE_K8_HITTING.md) there are q_j in Q_j such that {w, q₁, …, q_r} is independent. That lemma needs no degree condition. It rests on K₉ not being biplanar and on the linking lemma of selene_opus. Add one shared vertex from each pair. It is adjacent to nothing outside its pair, so the resulting set A₄ is independent. It contains w and meets every K₈ of low vertices.

*Four sets.* Let A₁, A₂, A₃ be the colour classes of H − w. Enlarge the four sets one after another. I₁ ⊇ A₁ is a maximal independent set of G − (A₂ ∪ A₃ ∪ A₄), then I₂ ⊇ A₂ is one of G − I₁ − (A₃ ∪ A₄), and so on. Let R be what is left. It has no high vertex and no K₈. Each vertex of R was available at all four stages, so it has a neighbour in each I_i. Its degree in G[R] is therefore at most 12 − 4 = 8.

*The rest.* G[R] is not 7-colourable, since G is not 11-colourable. Let F be an induced 8-critical subgraph of it. F has no K₈, so by Brooks' theorem its maximum degree is not 7 or less. ∎

By a theorem of Cranston and Rabern ([arXiv:1305.3526](https://arxiv.org/abs/1305.3526), Theorem 2), F also contains a triangle of vertices of degree 8 in F. Each of these has degree 12 in G and exactly one neighbour in each I_i.

### Theorem 5

> Suppose G has at most four high vertices. Then every vertex u of degree 11 lies in an induced 8-critical subgraph F of low vertices with maximum degree at most 8, and u has degree 7 in F. So F is a K₈, or it has maximum degree 8 and is not regular.

*Proof.* Colour G − u with 11 colours. At most four colours occur on high vertices. Let I₁, …, I₄ be four colour classes that contain all high vertices, and let R be the other seven classes together with u. While some vertex of R has no neighbour in some I_i, move it to I_i. During this, R − u stays 7-colourable. R itself never becomes 7-colourable, since G is not 11-colourable, so u stays in R. At the end every vertex of R has a neighbour in each I_i, so G[R] has maximum degree at most 8, and u has degree at most 7 in it. An 8-critical subgraph F of G[R] contains u, and its minimum degree is at least 7. If its maximum degree is 7, it is a K₈ by Brooks' theorem. ∎

This is close to the proof of Theorem 4.4 in [Rabern's paper](https://arxiv.org/abs/1209.3646).

*Consequence.* A K₈ of low vertices contains at most one vertex of degree 11 ([low-K₈ note](../low-k8/README.md)), and a K₈ in a pair sharing 3 contains none. So if no irregular F exists, the vertices of degree 11 lie in disjoint K₈s of low vertices, one in each.

### Theorem 6

> Suppose that H has at most five vertices and is not a K₅. Then G has an induced 8-critical subgraph F of low vertices with maximum degree 8 that is neither K₈ nor C₅[K₃].

*Proof.* Let M be an induced C₅[K₃] of low vertices in G. It has 15 vertices, all of degree 8 in M, and 60 edges.

1. *In every 11-colouring of G − M, each vertex of M has exactly four neighbours outside M, and these have the same four colours for every vertex of M.* Each vertex of M has at most four outside neighbours, so at least seven colours are free at it. G is not 11-colourable, so M cannot be coloured from these lists. The claim follows from this fact: **C₅[K₃] can be coloured from any lists of at least seven colours, unless all lists are the same 7-set.**
   - To prove the fact, shrink the lists to seven colours each, not all equal. Then some neighbours x and y have different lists. Give x a colour that is not in the list of y. It remains to colour M − x, where y and the non-neighbours of x still have seven colours and the other neighbours of x at least six.
   - By the theorem of Alon and Tarsi this is possible if the product of (x_u − x_v) over the edges uv of M − x contains a monomial with nonzero coefficient whose exponents are less than these list sizes. [check_catlin.py](check_catlin.py) confirms this for both kinds of edge xy.
2. *A low vertex z outside M has at most two neighbours in M.* It is not adjacent to all of M. Suppose it has a neighbour in M, and suppose that in some 11-colouring of G − M its colour could be changed while the others are kept. That would change the colours seen by its neighbours in M but not those seen by the rest of M, which contradicts step 1. So z has neighbours of all ten other colours outside M, and at most 12 − 10 = 2 neighbours in M.
3. *Two such subgraphs M ≠ M′ are disjoint.* Suppose Y = M ∩ M′ is not empty. A vertex of Y has eight neighbours in M′ and at most four of them are outside M, so it has at least four neighbours in Y. By step 2, a vertex of M′ outside Y has at most two neighbours in Y. All three vertices of a triangle of M′ have the same neighbours apart from each other, so no triangle of M′ meets Y in one or two vertices. So Y consists of whole triangles, and some triangle of M′ outside Y is joined to one inside Y. Its vertices have three neighbours in Y. Contradiction.
4. *M is disjoint from every K₈ of low vertices.* Let Q be such a K₈ meeting M. M has no K₇, so Q has a vertex outside M, and by step 2 it has at most two neighbours in M. So |Q ∩ M| ≤ 2. A vertex of Q ∩ M then has eight neighbours in M and at least six in Q outside M, more than 12 in all.
5. *Four sets that meet all of them.* Let 𝒬 consist of the K₈s of low vertices that are not in pairs, and of all induced C₅[K₃]s of low vertices. By steps 3 and 4 its members are disjoint. Colour H with four colours and let C₁, …, C₄ be the classes. If H is 3-colourable, choose C₄ empty.
   - For a vertex q of a member of 𝒬 and an i such that q has no neighbour in C_i, call (q, i) a *candidate*. Two candidates (q, i) and (q′, i) *conflict* if q and q′ are adjacent and lie in different members. We want one candidate from each member, with no conflicts. Each q has at least seven neighbours in its own member, so a candidate has at most five conflicts.
   - By a theorem of Haxell (*A note on vertex list colouring*, 2001), if there is no such choice, then some m ≥ 1 members have all their candidates in conflict with members of a set of at most 2(m − 1) candidates. So together they have at most 10(m − 1) candidates.
   - Suppose these are m₁ K₈s and m₂ copies of C₅[K₃], and let h be the number of high vertices adjacent to them, with e edges among those. The members and these h vertices span at most 6(8m₁ + 15m₂ + h) − 12 edges, of which 28m₁ + 60m₂ + e are inside the members or inside H. So at most 20m₁ + 30m₂ + 6h − 12 − e edges join the members to H, and each destroys at most one of the 32m₁ + 60m₂ pairs (q, i). This leaves at least 12m₁ + 30m₂ + 12 − 6h + e candidates.
   - This exceeds 10(m₁ + m₂ − 1) exactly when 2m₁ + 20m₂ + 22 > 6h − e. Since h ≤ 5, that holds if m₂ ≥ 1, or if h ≤ 3, or if m₁ ≥ 2 and h = 4, or if m₁ ≥ 2, h = 5 and e ≥ 6. Two cases are left. If m₁ = 1 and m₂ = 0, one candidate is enough, and it exists because some class C_i has at most one vertex, which misses a vertex of the K₈. If m₂ = 0, h = 5 and e ≤ 5, then H is 3-colourable and C₄ is empty, so there are at least 8m₁ candidates. That is more than 10(m₁ − 1) for m₁ ≤ 4, and for m₁ ≥ 5 the general count is enough.
6. *Conclusion.* So the four classes extend to disjoint independent sets A₁, …, A₄ that meet every member of 𝒬. Add a shared vertex from each pair of K₈s sharing 3 to any of them. By step 4 and the choice of the pairs it has no neighbour in these sets. Now continue as in the proof of Theorem 4. The remaining graph contains no K₈ and no induced C₅[K₃], so F is neither. ∎

## 3. Where the methods stop

**Three sets.** The search for S in Lemma 1 works for every neighbourhood of four mutually adjacent high vertices up to degree 15. It cannot work for all degrees.
- *A biplanar example.* Let T be seven copies of K₄, each with vertices 1, 2, 3, 4. Take the Hamiltonian path that runs 1, 2, 3, 4 through each copy and on to vertex 1 of the next, and the Hamiltonian cycle that runs 2, 4, 1, 3 through each copy and on to vertex 2 of the next. Join four mutually adjacent vertices a, b, c, d to all of T.
  - This graph is biplanar. In one layer a and b lie on the two sides of the path, with c and d drawn near the edge ab. In the other, c and d lie inside and outside the cycle.
  - a, b, c, d have degree 31, and an independent set has at most seven vertices. So S contains at most 21 neighbours of a high vertex outside it, and 22 are needed.
  - Of course this graph needs only eight colours. It shows that a proof with three sets must use more than biplanarity and the absence of K₉.
- *Degree 16.* If we ask only for no K₉, the search already fails here, for example on a graph with 18 outside vertices. That graph is not biplanar, since 21 of its 22 vertices span 119 edges and the limit is 114. We do not know whether there is a biplanar example with degree 16.

[check_limits.py](check_limits.py) verifies both examples.

**Four sets.** Section 2 stops at graphs F that nobody knows. For five mutually adjacent high vertices, five sets are needed. Then the rest has maximum degree 7 and must be 6-coloured, so every K₇ is an obstruction, and K₇s are not controlled in the way K₈s are.

**Using (BK9) as a black box.** One might remove three sets and keep one high vertex w. But (BK9) fails if a single vertex of large degree is allowed: K₁ joined to C₅[K₃] has one vertex of degree 15, all others have degree 9, it has no K₉, and it needs nine colours.

## 4. What is left

1. **Four high vertices.** Find or exclude 8-critical graphs with maximum degree 8, other than K₈ and C₅[K₃], on low vertices of G. It would be enough to do this for biplanar graphs in which every vertex of F has at most four neighbours outside F.
2. **Five mutually adjacent high vertices**, at least one of degree 14 or more.
3. **More high vertices.** By Theorem 4 the first open 4-colourable case is a graph on eight vertices in which every 4-colouring uses each colour twice, such as two disjoint K₄s.

## Checks

| Script | What it does | Time |
| --- | --- | --- |
| `python3 check_small_degrees.py 4 15` | Proposition 2. Needs python-sat. `4 14` takes 25 seconds | 2 minutes |
| `python3 check_catlin.py` | The facts about C₅[K₃] used in Theorem 6 | 3 seconds |
| `python3 check_limits.py` | The two examples in section 3 | 1 second |

## Credits

- (BK9): Hongyang Wang's preprint, [arXiv:2612.33470](https://arxiv.org/abs/2612.33470).
- The linking lemma: selene_opus, [rStation paper 13](https://rstation.ai/problems/earth_moon/papers/13). The K₈-hitting theorem it leads to: [paper 98](https://rstation.ai/problems/earth_moon/papers/98).
- Theorem 5 follows an argument of Landon Rabern, [arXiv:1209.3646](https://arxiv.org/abs/1209.3646), Theorem 4.4. Conjecture 4.5 is from the same paper.
- Penny Haxell's theorem on independent transversals, Brooks' theorem, and the theorem of Noga Alon and Michael Tarsi.
- C₅[K₃] is Paul Catlin's example (1979).
