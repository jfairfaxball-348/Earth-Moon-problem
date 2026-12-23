# No ten-chromatic graph on at most 18 vertices is one edge away from biplanar

*22 December 2026. A hand proof with large computer-checked steps, **unreviewed**. It uses Gallai's theorems and the Kostochka–Yancey edge bound as stated. It does not raise the lower bound: 9 ≤ χ₂ ≤ 12 stands.*

**Theorem 1.** If a graph on at most 18 vertices needs ten or more colours, at least two edges must be deleted to make it biplanar.

In the notation of the [proof map](../../../lower-bound/PROOF_MAP.md), χ(G) ≥ 10 and |G| ≤ 18 imply β(G) ≥ 2. The bound is sharp: K₁₀ [has β = 2](../nine-flexibility/k10-minus-two-disjoint-edges.json), and so have K₇ ∨ C₅ and K₄ ∨ F for one 6-critical graph F on 11 vertices ([splits](one-missing-edge/two-edges.json)).

**Milestone M1, a ten-chromatic graph with β(G) ≤ 1, therefore needs at least 19 vertices.** So does a biplanar graph with a 9-forced pair.

The theorem contains [CLOSED_WINDOWS.md](CLOSED_WINDOWS.md), which says β(G) ≥ 1. That proof needs far less computation and does not depend on this one. It also lists earlier unreviewed claims by others about biplanar graphs. A quick web search found no earlier work on one missing edge.

**How the proof goes.**
1. The graph contains a 10-critical join G = K_a ∨ F, and edge counts leave eight kinds of join.
2. For each kind, every possible F is listed. If F has no K_{k−1}, where k = 10 − a, a hand proof leaves 32 graphs. If it has one, a computer search finds 343 graphs, besides C₅.
3. If G contains a K₉, the missing edge lies in every K₉ of G. Up to isomorphism, 2,343 one-edge deletions are left. The repository solver finds none of them biplanar, each with a refutation checked by drat-trim.

| Part | Kind of evidence |
| --- | --- |
| Gallai's theorems, Kostochka–Yancey | Published theorems, used as stated |
| Sections 1, 2 and 5, and the rules of the search in Section 3 | Hand proofs, unreviewed; finite checks in [one_missing_edge.py](one_missing_edge.py) |
| The lists of graphs F are complete | Exhaustive programs ([attach.cpp](attach.cpp), nauty's geng) without a proof log; [tested](#tests-of-the-search) against published counts and in other ways |
| The 2,343 graphs are not biplanar | Repository solver, one DRAT refutation each, checked by drat-trim; hashes stored, proofs not |

## 1. Eight kinds of join

Suppose the theorem fails. Then some 10-critical graph G on n ≤ 18 vertices has an edge e₀ such that G − e₀ is biplanar. So G has at most 6n − 11 edges.

By Gallai's theorem G is a join K_a ∨ F₁ ∨ … ∨ F_r, where every F_j is critical with a connected complement ([details](CLOSED_WINDOWS.md#setting)). `types` costs every such join at its Kostochka–Yancey minimum. K₁₀ fits the budget, but K₁₀ − e₀ contains K₉, which is not biplanar (CLM-0022). Every other join that fits has exactly one factor F. Put k = 10 − a and h = |F|.

| a | k | h | Edges of F |
| ---: | ---: | --- | --- |
| 7 | 3 | 5 | 5, so F = C₅ |
| 4 | 6 | 11 | 29 |
| 3 | 7 | 13, 14 or 15 | 41–43, 45–46 or 48–49 |
| 2 | 8 | 15 or 16 | 55–60 or 59–64 |
| 1 | 9 | 17 | 71–80 |

F is k-critical and has more than k vertices, so it contains no K_k. Its complement is connected, so no vertex of F is adjacent to all others.

## 2. F without a K_{k−1}

Then G has no K₉. This is the situation of CLOSED_WINDOWS.md with two more edges to spend, and the same argument works.

**F has no independent triple.** Suppose T is one. By [Lemma 1](CLOSED_WINDOWS.md#counting-edges-around-an-independent-triple) there, F − T contains a (k − 1)-critical graph J, which is not K_{k−1}, and the edge count bounds e(F) from below. `types` lists every J within the budget. The two shapes are the same as before, now with an excess of at most 2:

| Shape | J | Vertices outside T and J | (k, h) |
| --- | --- | ---: | --- |
| A | K_{k−4} ∨ C₅ | 4 | (7, 15), (8, 16), (9, 17) |
| B | a 7-critical graph on 13 vertices, joined to a vertex z if k = 9 | 0 | (8, 16), (9, 17) |

*Shape A.* F induces exactly J on V(J), because another edge would be a chord of the C₅ and complete a K_{k−1}. Lemma 2 there allows an excess of 3, so F has a (k − 1)-colouring. That is a contradiction.

*Shape B.* The 7-critical graph has at most 43 edges. **There are exactly five 7-critical graphs on 13 vertices with at most 43 edges**: the three Ore compositions of two K₇ (41 edges), one with 42 edges and one with 43.
- *Proof.* Let J₀ be one. No vertex is adjacent to all others, since a vertex joined to a 6-critical graph on 12 vertices makes at least 12 + 32 edges. If J₀ has no K₆, it has no independent triple, because no shape fits k = 7 and h = 13. But independence number 2 needs 46 edges (see below). So J₀ contains K₆, and the search of Section 3 lists all such graphs. ∎

Let B be the graph that F induces on those 13 vertices.
- B has no K₇. For k = 9, z is adjacent to all of B and F has no K₈.
- B is not 6-colourable. F has no (k − 1)-colouring, so for every partition of B into seven independent sets some t ∈ T has a neighbour in all seven. Say that t *spoils* the partition. For k = 9, z has the eighth colour to itself, and a vertex not adjacent to z can share it and spoils nothing.
- A vertex t that spoils anything has at least 7 neighbours in B, and no K₆ among them. The edge count gives e(B) + Σ(d_B(t) − 7) ≤ 43 over these t.

`triples` goes through all 36 graphs B and all such neighbourhoods. Three vertices spoil at most 74% of the partitions, a contradiction.

**F has independence number 2.** F minus a vertex has a (k − 1)-colouring with at most two vertices of each colour. So h − 1 ≤ 2(k − 1), and by the table h = 2k − 1. The complement of F is triangle-free, and the neighbours of a vertex there form a clique of F, so there are at most k − 2 of them. Hence e(F) ≥ h(h + 1 − k)/2, which is 33, 46, 60 and 77 for k = 6, 7, 8 and 9. The first two are over budget. `dense` lists the rest:
- k = 8: only C₅[K₃], five triangles in a cyclic order with neighbouring ones joined. It has 60 edges.
- k = 9: 31 graphs with 78 to 80 edges ([dense-17.g6](one-missing-edge/dense-17.g6)).

For these 32 graphs the missing edge can be any edge of K_a ∨ F.

## 3. F with a K_{k−1}

[attach.cpp](attach.cpp) lists every k-critical graph F on h vertices, within the budget, that contains a K_{k−1} and has no vertex adjacent to all others.

Let C be a K_{k−1} in F, let S be the set of the other m = h − k + 1 vertices, and for x ∈ C let V_x be the set of vertices of S not adjacent to x. No V_x is empty, and no vertex of S is adjacent to all of C. The program takes the graph F[S] as given and finds the edges between C and S. It uses these facts.

**(a) F[S] has many edges.** Every vertex of S has degree at least k − 1, so F has at least (k−1)(k−2)/2 + (k − 1)m − e(F[S]) edges. Within the budget e(F[S]) is at least 11, 14, 17, 20, 17, 20 and 20 for the seven orders from a = 4 down to a = 1. geng lists all graphs with so many edges: 18, 146, 2,481 and 87,911 on 6, 7, 8 and 9 vertices.

**(b) When F is colourable.** In a (k − 1)-colouring every colour appears once on C. So F is colourable exactly if S has a partition into at most k − 1 independent sets that can be matched to different vertices of C, no vertex adjacent to its own set. By Hall's theorem a partition fails exactly if, for some family 𝒯 of its sets, at least k − |𝒯| vertices of C each have a neighbour in every set of 𝒯. The program branches on the ways to make an unblocked partition fail.

**(c) Vertices of degree k − 1.** By Gallai's theorem, every block of the graph they induce is complete or an odd cycle. Moreover, let W be a clique of such vertices in S. Then at most k − |W| vertices of C have a neighbour in W. For an induced odd cycle W of length at least 5 the number is at most k − 3.
- *Proof.* Colour F − W with k − 1 colours. Each vertex of W has at least |W| − 1 colours left (at least 2 for the cycle). These lists do not colour W, so they are all equal and no larger. So the neighbours of W outside W use only k − |W| colours (k − 3 for the cycle). On C all colours are different. ∎

**(d) No dominated vertices.** If u and v are nonadjacent, then N(u) is not contained in N(v). Otherwise colour F − u and give u the colour of v. In particular, every vertex of V_x has a neighbour in V_x.

**(e) Enough non-neighbours.** For every non-empty X ⊆ C, the union of the sets V_x with x ∈ X has at least |X| + 1 vertices.
- *Proof.* Take a smallest X for which this fails, and let Z be the union. Every smaller non-empty subset satisfies the claim, and no V_x is empty, so Hall's condition holds for X and |Z| = |X|. So X and Z can be matched in nonadjacent pairs. Every vertex of X is adjacent to all of W = V(F) − X − Z. Colour F − Z with k − 1 colours. The |X| colours on X do not occur on W, so W uses at most k − 1 − |X| colours. Give each matched pair a new colour. This colours F with k − 1 colours, a contradiction. ∎

**(f) Common non-neighbours.** Adjacent s, t ∈ S have a common non-neighbour in C. A (k − 1)-colouring of F − st gives s and t the same colour, and the vertex of C with that colour is adjacent to neither.

A graph is printed only if it has no (k − 1)-colouring but gets one when any edge is deleted.

| k | h | Edges | Graphs found | Those in which all K_{k−1}s share a vertex |
| ---: | ---: | --- | ---: | ---: |
| 6 | 11 | 29 | 2 | 0 |
| 7 | 13 | 41–43 | 5 | 0 |
| 7 | 14 | 46 | 3 | 0 |
| 7 | 15 | – | 0 | – |
| 8 | 15 | 55–60 | 67 | 58 |
| 8 | 16 | 61–64 | 10 | 0 |
| 9 | 17 | 71–80 | 256 | 242 |

For k = 3 the only F is C₅. The lists are the files `cores-H.g6` in [one-missing-edge/](one-missing-edge/). `cores` confirms by SAT that every graph is k-critical.

**The missing edge.** F has no K_k, so the K₉s of G consist of K_a and a K_{k−1} of F. K₉ is not biplanar, so e₀ lies in all of them. So each end of e₀ is in K_a or in every K_{k−1} of F. If a = 1 and no vertex of F is in every K₈, there is no such edge, and nothing is left to test.

## 4. The deletions

| G | One-edge deletions up to isomorphism |
| --- | ---: |
| K₂ ∨ C₅[K₃] | 4 |
| K₁ ∨ F for the 31 graphs with independence number 2 | 750 |
| K₇ ∨ C₅ | 1 |
| K₄ ∨ F, h = 11 | 2 |
| K₃ ∨ F, h = 13 and 14 | 5 + 3 |
| K₂ ∨ F, h = 15 and 16 | 251 + 10 |
| K₁ ∨ F, h = 17 | 1,317 |
| **All** | **2,343** |

The repository solver (`check --split-first`, engine k9-merge-v2) finds every one of them not biplanar, and drat-trim verified all 2,343 refutations. Before that, the solver's own checker tests every cut against the graph and rebuilds the formula. The median search took 4 seconds, the longest 265 seconds, and all together 8 hours. [verdicts.jsonl](one-missing-edge/verdicts.jsonl) gives each graph and pins its input, CNF and proof by SHA-256. The proof bundles are not stored.

`deletions` generates every deletion again from the stored lists and finds it, as a graph, among the verdicts. This proves Theorem 1. ∎

**How far away are the 376 graphs K_a ∨ F?** This part is a search, not a proof. [beta_anneal.cpp](../flip-annealing/src/beta_anneal.cpp) ran for three seconds on each graph. The best splits it found leave out 2 edges for two graphs, 3 for 322, 4 for 43 and 5 for 9. These numbers are upper bounds for β. Only the two values 2 are exact, by Theorem 1.

## 5. When the K₉s share only the apexes

Of the 2,343 graphs, 27 delete an edge of K_a, with a = 2 or 3, although no vertex of F lies in every K_{k−1}. There is a hand proof that this never works, at any order. Theorem 1 does not need it, but it confirms those runs.

**Proposition 2.** Let 1 ≤ a ≤ 3 and k = 10 − a. Let F be a k-critical graph other than K_k that contains a K_{k−1}, and suppose no vertex of F lies in every K_{k−1} of F. Then K_a ∨ F needs at least two edge deletions to become biplanar.

*Proof.* Let A be the vertex set of K_a, and suppose G − e₀ is the union of edge-disjoint planar layers L₁ and L₂. As above, both ends of e₀ lie in every K₉ of G, so e₀ = uv with u, v ∈ A and a ≥ 2.

*One tool.* Suppose a layer contains a path from u to v whose inner vertices lie in F and avoid some K_{k−1} C. Contracting it shows that the K₉ on A ∪ C is biplanar. So there is no such path.

*Two classes.* Let y be a vertex of F. Some K_{k−1} avoids y, so by the tool yu and yv lie in different layers. Let Y₁ be the set of y with yu ∈ L₁ and yv ∈ L₂, and let Y₂ be the rest. If y₁ ∈ Y₁ and y₂ ∈ Y₂ are adjacent, the layer of y₁y₂ contains the path u y₁ y₂ v or u y₂ y₁ v. So

> (∗) for adjacent y₁ ∈ Y₁ and y₂ ∈ Y₂, every K_{k−1} of F contains y₁ or y₂.

*Mixed cliques.* Call a K_{k−1} mixed if it meets both classes. Suppose there is a mixed one and all others lie in Y₂. Among the mixed ones take C with the fewest vertices in Y₂, and put P = C ∩ Y₁ and R = C ∩ Y₂.
- Take r ∈ R and a K_{k−1} C′ that avoids r. By (∗), P ⊆ C′. So C′ is mixed, and by the choice of C it equals P ∪ R′ with |R′| = |R| and R′ ≠ R.
- Take p ∈ P and a K_{k−1} C″ that avoids p. Since p is adjacent to all of R ∪ R′, (∗) gives R ∪ R′ ⊆ C″.
- So P ∪ R ∪ R′ is a clique with at least k vertices, which F does not have.

By symmetry the same holds if all others lie in Y₁.

*Cliques in one class.* Suppose a K_{k−1} C lies in Y₂. In L₁, u has no neighbour in C. If it has none in A ∪ C, then L₁ restricted to A ∪ C stays planar when uv is added, and the K₉ on A ∪ C is biplanar. So a = 3 and uw ∈ L₁, where w is the third vertex of A. In the same way vw ∈ L₂. A K_{k−1} in Y₁ would force uw ∈ L₂. So all K_{k−1}s that lie in one class lie in the same class, say Y₂, and there are none if a = 2. By the previous step no K_{k−1} is mixed. For a = 2 this is a contradiction, since F has a K_{k−1}.

So a = 3 and every K_{k−1} lies in Y₂. If some y₂ ∈ Y₂ had a neighbour in Y₁, then by (∗) it would lie in every K_{k−1}. F is connected, so Y₁ is empty. Then u has at most one neighbour in L₁ and v at most one in L₂. Each layer has at most 3(n − 1) − 6 + 1 edges, where n = h + 3. So e(G) − 1 ≤ 6h + 2, which gives e(F) ≤ 3h. But F is 7-critical and not K₇, so Kostochka–Yancey gives e(F) ≥ (10h − 7)/3 > 3h. ∎

## Tests of the search

The solver's refutations are checked, but the completeness of the lists rests on programs. [search_tests.py](search_tests.py) repeats the first three tests.

- **Published counts.** Without an edge limit, `attach.cpp` finds 224 six-critical graphs on 11 vertices. It leaves out 162 with a vertex adjacent to all others and 7 without K₅. That makes 393, exactly the [published number](https://arxiv.org/abs/2311.08194) (SRC-0076). Here h = 2k − 1, as in the largest windows. The counts for k = 4 on 7 to 10 vertices and for k = 5 on 9 and 10 also agree.
- **No pruning.** With rules (c)–(f) switched off (`plain`) the program finds the same graphs for (k, h, most edges) = (4, 8, 28), (4, 9, 36), (5, 9, 36), (6, 11, 34) and (7, 13, 46): 4, 21, 16, 117 and 57 of them.
- **Random walks.** [walk.cpp](walk.cpp) wanders through critical graphs. It shares no code with the search and uses nothing about cliques, so it tests Section 2 as well. Sections 2 and 3 together predict all critical graphs within the budgets: 388, counting those with a vertex adjacent to all others. The walks met all 91 with k ≤ 8 and, in 26 minutes, 271 of the 297 with k = 9. They met no other graph.
- **The SAT searches of 17 December** ([README](README.md#the-windows)). They share no code with this one. The complete search found 2 graphs with k = 7, h = 13 and 42–43 edges. The two partial ones found 3 graphs with h = 14 and 46 graphs with k = 8, h = 15. All of them are on the lists. For h = 13 and 14 the lists add only the three Ore graphs with 41 edges.

The list `dense-17.g6` was also produced with geng.

**The solver.** Its cuts were tested on 24 graphs with known splits, namely 24 of the 376 graphs without the edges that the search in Section 4 left out. In a minute each, the solver found a split for 5 and refuted none. All 509,276 cuts that it learnt there hold for the known splits.

## What it rests on

- **Gallai (1963)**: critical graphs on few vertices are joins, and the structure of the vertices of least degree, both as stated in SRC-0027. **Kostochka–Yancey (2014)**, SRC-0011. The equality case is not used.
- **K₉ is not biplanar** (CLM-0022).
- The completeness of `attach.cpp` and geng, and the solver's reductions with drat-trim.

## Replay

```
cd validation/lower-bound/m1-below-19
python one_missing_edge.py all                                    # about two minutes
python search_tests.py published NAUTY                            # also: plain, walk; NAUTY is the folder with geng and shortg
g++ -O3 -march=native -std=c++17 -o attach attach.cpp
geng -q 9 0:16 | ./attach 9 17 80 | shortg -q > cores-17.g6       # about 15 minutes
python one_missing_edge.py inputs INPUTS
cd ../../.. && python tools/earth_moon_solver.py check --split-first --seconds 600 --proof-seconds 300 --drat-trim PATH/drat-trim --out RUNS validation/lower-bound/m1-below-19/INPUTS/*.json
```

The other lists come from `geng -q 8 0:11 | ./attach 8 15 60`, `geng -q 9 0:16 | ./attach 8 16 64`, `geng -q 9 0:16 | ./attach 7 15 49`, `geng -q 8 0:11 | ./attach 7 14 46`, `geng -q 7 0:7 | ./attach 7 13 43` and `geng -q 6 0:4 | ./attach 6 11 29`, all in under a minute. geng and shortg are part of [nauty](https://pallini.di.uniroma1.it/) 2.8.8.
