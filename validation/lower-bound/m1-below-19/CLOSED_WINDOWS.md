# No biplanar graph on at most 18 vertices needs ten colours

*22 December 2026. A hand proof with small computer-checked cases, **unreviewed**. It uses two published theorems as stated: Gallai's join theorem and the Kostochka–Yancey edge bound. It does not raise the lower bound: 9 ≤ χ₂ ≤ 12 stands.*

**Theorem 1.** Every biplanar graph on at most 18 vertices is 9-colourable. So a ten-chromatic biplanar graph has at least 19 vertices.

The bound recorded in this repository before was 17 (CLM-0024). Others have claimed Theorem 1 and more, without review, and this proof does not use their work:
- [earth_moon_small_order](https://github.com/EpsilonPhoenix/earth_moon_small_order) by EpsilonPhoenix (September 2026) claims the same 18 vertices, by computer and with a partial Lean formalisation (SRC-0062);
- rStation papers of October 2026 claim it for up to 20 vertices (SRC-0044, SRC-0047).

[ONE_MISSING_EDGE.md](ONE_MISSING_EDGE.md) extends Theorem 1 to graphs that are one edge deletion away from biplanar.

[close_windows.py](close_windows.py) runs every finite check below in about two minutes. It uses no solver and no graph generator except its own. The last step also needs four runs of the repository solver, stored in [alpha2-17/](alpha2-17/).

## Setting

A graph is *k-critical* if it needs k colours and every proper subgraph needs fewer. Its vertices all have degree at least k − 1. Write α for the independence number, and call three pairwise nonadjacent vertices an *independent triple*.

Suppose some biplanar graph on at most 18 vertices needs ten colours. It contains a 10-critical graph G, also biplanar, with n ≤ 18 vertices and at most 6n − 12 edges.

**G is a join.** By Gallai's theorem, a k-critical graph on at most 2k − 2 vertices has a disconnected complement. So G = K_a ∨ F₁ ∨ … ∨ F_r. Each F_j is k_j-critical with k_j ≥ 3, has a connected complement and has at least 2k_j − 1 vertices, and a + Σk_j = 10. The case r = 0 is K₁₀, which contains K₉ and so is not biplanar (CLM-0022).

**Six windows are left.** `types` costs every factor at its Kostochka–Yancey minimum (an odd cycle if k_j = 3). Within the budget there is exactly one factor F. Put k = 10 − a and h = |F|.

| a | k | h | Edges of F at most |
| ---: | ---: | ---: | ---: |
| 3 | 7 | 13, 14, 15 | 42, 45, 48 |
| 2 | 8 | 15, 16 | 59, 63 |
| 1 | 9 | 17 | 79 |

G has no K₉, so **F has no K_{k−1}**. The rest of the proof shows that no F fits, except four graphs in the last row, and that K₁ ∨ F is not biplanar for those four.

## Counting edges around an independent triple

**Lemma 1.** Let F be k-critical with an independent triple T. Then F − T contains a (k − 1)-critical graph J. Let R be the set of r vertices outside T ∪ V(J). Then

> e(F) ≥ e(J) + 3(k − 1) + r(k − 4) − r(r − 1)/2.

*Proof.* If F − T had a (k − 2)-colouring, giving T a new colour would colour F with k − 1 colours. So F − T needs k − 1 colours, and J exists. Now count edges by where they lie:

e(F) = e(F[V(J)]) + Σ_{t∈T} d(t) + Σ_{v∈R} d(v) − e(R, T) − e(R).

Use d ≥ k − 1, e(R, T) ≤ 3r and e(R) ≤ r(r − 1)/2. ∎

Call the difference between the two sides the *excess*. It is a sum of four non-negative parts:
- the edges of F inside V(J) that are not in J;
- d(x) − (k − 1), summed over T ∪ R;
- the missing edges between R and T;
- the missing edges inside R.

In our windows J is not K_{k−1}, because F has none. So J is a join of some K_b with critical graphs that have connected complements, and its cheapest form is known. `types` lists every J that fits. Only two shapes do, always with excess at most 1:

| Shape | J | r | Windows (k, h) |
| --- | --- | ---: | --- |
| A | K_{k−4} ∨ C₅ | 4 | (7, 15), (8, 16), (9, 17) |
| B | a 7-critical graph on 13 vertices, joined to K₁ if k = 9 | 0 | (8, 16), (9, 17) |

### Shape A can always be coloured

**Lemma 2.** Let k ≤ 9. Let V(F) be the disjoint union of a set W, an independent triple T and a set R of four vertices, where every vertex of T ∪ R has degree at least k − 1. Suppose F[W] has a (k − 1)-colouring and the last three parts of the excess add up to at most 3. Then F has a (k − 1)-colouring.

*Proof.* Colour F[W] with k − 1 colours. For t ∈ T let x_t be the number of vertices of R not joined to t, and ε_t = d(t) − (k − 1). Then t has k − 5 + x_t + ε_t neighbours in W, so at least 4 − x_t − ε_t colours are free at t. These three lists are non-empty, and their sizes add up to at least 12 − 3 = 9. There are at most 8 colours, so two of the lists share a colour. Hence T can be coloured with at most two colours.

For v ∈ R let y_v and z_v be the numbers of vertices of T and of R that v is not joined to, and ε_v = d(v) − (k − 1). Then v has k − 7 + y_v + z_v + ε_v neighbours in W. After removing the two colours of T, at least 4 − y_v − z_v − ε_v colours are free at v. `lists` checks all 220 ways to spread an excess of at most 3 over R. In each one, R can be ordered so that every vertex has more free colours than earlier neighbours. So R can be coloured greedily. ∎

In shape A the excess is at most 1, and F[V(J)] is J itself: any further edge would be a chord of C₅ and would complete a K_{k−1}. J has a (k − 1)-colouring, so Lemma 2 colours F with k − 1 colours. That contradicts χ(F) = k.

### Shape B

**Lemma 3.** There are exactly four 7-critical graphs on 13 vertices with at most 42 edges: the three Ore compositions of two K₇ (41 edges each) and one graph with 42 edges.

*Proof.* Let J be such a graph, and suppose it has an independent triple T. By Lemma 1, J − T contains a 6-critical J′. If J′ is not K₆, the count behind `types` (row a = 3, h = 13) needs more than 42 edges. If J′ = K₆ then r = 4 and the lemma's bound is 39, so the excess is at most 3. Lemma 2 then colours J with six colours, a contradiction.

So α(J) = 2. The complement of J is triangle-free with maximum degree at most 6 and at least 36 edges. `thirteen` lists the 21 such graphs. Exactly four have a 7-critical complement. ∎

The 42-edge graph was found earlier by a SAT search ([window-7-critical-13](window-7-critical-13/)).

**Lemma 4.** Shape B does not occur.

*Proof.* Take k = 8 first. Then F is a 13-vertex graph B plus the independent triple T. Here B is J or J plus one edge, and the excess of at most 1 leaves three possibilities:
- B has 41 edges, and T has 7, 7 and at most 8 neighbours;
- B is a 41-edge J plus one edge, and each vertex of T has 7 neighbours;
- B is the 42-edge graph, and each vertex of T has 7 neighbours.

F has no 7-colouring. So for every partition of B into 7 independent sets, some t ∈ T has a neighbour in all 7 sets; say that t *spoils* the partition. No neighbourhood N(t) contains K₆, since F has no K₇. `triple` goes through all 15 graphs B and all allowed sets N(t). Three of them never spoil more than 54% of the partitions.

For k = 9, J is a vertex z joined to a 7-critical graph on 13 vertices. In an 8-colouring of F[V(J)], z is alone in its class. So t can spoil it only if t is adjacent to z and the rest of N(t) meets the other 7 classes. That rest has 7 vertices, or 8 for one t, and contains no K₆. This is the count just made. ∎

## Independence number 2

So F has no independent triple. A k-critical graph with h ≥ 2k has one (the independence fact in [PROOF_MAP §5](../../../lower-bound/PROOF_MAP.md#milestone-m1-on-at-most-18-vertices)), so h = 2k − 1.

Let H be the complement of F. It is triangle-free, so the neighbours of a vertex in H form a clique of F. That clique has at most k − 2 vertices, so H has maximum degree at most k − 2 and

> e(F) ≥ h(h − 1 − (k − 2))/2.

This is more than 42 for k = 7 (45.5) and more than 59 for k = 8 (60). Only k = 9 is left: H has 17 vertices, at least 57 edges, maximum degree at most 7 and no independent set of 8 vertices.

`alpha2` lists these graphs. There are four, and F has 78 edges once and 79 edges three times. The 78-edge F is the complement of a blow-up of C₅ with parts of sizes 3, 3, 3, 4 and 4. The repository solver finds K₁ ∨ F not biplanar for each of the four, in under ten seconds each, and drat-trim verified the proofs ([alpha2-17/verdicts.jsonl](alpha2-17/verdicts.jsonl)). ∎

Szeider's theorem that every biplanar graph with α ≤ 2 is 9-colourable ([arXiv:2609.28102](https://arxiv.org/abs/2609.28102)) covers this last step as well. So the four runs here are an independent check of a special case.

## Checks made on the argument

- **The lists of graphs.** geng (nauty 2.8.8) also finds 21 dense triangle-free graphs on 13 vertices. On 17 vertices it finds 23 with at least 57 edges and maximum degree at most 7. Four of those have no independent set of 8 vertices, and they are the same four. The number of graphs also agrees at every order from 5 to 14 that the 17-vertex list passes through.
- **Lemma 3.** The stored SAT search is complete for 42 and 43 edges, and at 42 edges it found this one graph only. A second search, built on the matching structure of the complement, found no 7-critical graph on 13 vertices with an independent triple and at most 43 edges. Its script is not stored. Neither search has proof logging.

## What it rests on

- **Gallai (1963)**, as stated in SRC-0027, and **Kostochka–Yancey (2014)**, SRC-0011. Neither proof was rebuilt here. The equality case of Kostochka–Yancey is not used.
- **K₉ is not biplanar** (CLM-0022).
- The four solver runs, or Szeider's theorem in their place.

## Replay

```
python validation/lower-bound/m1-below-19/close_windows.py all
python tools/earth_moon_solver.py check --split-first --drat-trim PATH/drat-trim --out RUNDIR validation/lower-bound/m1-below-19/alpha2-17/K1-join-*.json
```
