# Milestone M1 below 19 vertices

*17 December 2026. Evidence for §5 of [lower-bound/PROOF_MAP.md](../../../lower-bound/PROOF_MAP.md). This does not raise the lower bound: 9 ≤ χ₂ ≤ 12 stands.*

Milestone M1 asks for a 10-chromatic graph G with β(G) ≤ 1, meaning one edge deletion leaves a biplanar graph. Any proof of χ₂ ≥ 10 passes through it. This folder settles every small case of M1 except a few families of critical graphs that nobody has been able to enumerate.

## Result

**Theorem.** Let G be a 10-critical graph on at most 18 vertices with β(G) ≤ 1. Then G = K_a ∨ F, where F is a (10 − a)-critical graph with a connected complement that is **not an Ore graph**, and F lies in one of these windows:

| a | Order of F | Edges of F |
| --- | --- | --- |
| 3 | 13, 14 or 15 | at most 3\|F\| + 4, so 42–43, 46 or 49 |
| 2 | 15 or 16 | at most 4\|F\|, so 56–60 or 60–64 |
| 1 | 17 | at most 5\|F\| − 5, so 72–80 |

The theorem is conditional on the same inputs as CLM-0139 and CLM-0142:
- the Kostochka–Yancey bound, with equality only for Ore graphs;
- the non-Ore bound of SRC-0020 Theorem 6;
- the certificates listed below.

These are the non-Ore windows that CLM-0142 already lists as unresolved for biplanar joins (β = 0), with one more edge allowed. So below 19 vertices, the weaker milestone M1 and the full witness can only occur in the same place.

## Proof

1. **Joins.** By Gallai's theorem, a k-critical graph on at most 2k − 2 vertices has a disconnected complement. For k = 10 and n ≤ 18, G is therefore a join K_a ∨ F₁ ∨ … ∨ F_r. Each F_j is k_j-critical, has a connected complement and has at least 2k_j − 1 vertices, with k_j ≥ 3 and a + Σk_j = 10.
2. **Budget.** G − e is biplanar, so G has at most 6n − 11 edges. [join_types.py](join_types.py) enumerates every type, costing each factor at its Kostochka–Yancey minimum. Exactly 12 types fit:
   - K₁₀ and K₇ ∨ C₅;
   - K_a ∨ F with F an Ore graph: 6-Ore/11 for a = 4, 7-Ore/13 for a = 3, 8-Ore/15 for a = 2, 9-Ore/17 for a = 1;
   - the six non-Ore windows above.

   Every type with two or more non-trivial factors is over budget.
3. **Two K₉s force the deleted edge.** An Ore graph on 2k − 1 vertices is an Ore composition of two copies of K_k. It contains two vertex-disjoint copies of K_{k−1}: the first copy minus x, and the second copy minus its split vertex. With k = 10 − a, K_a ∨ F therefore contains two K₉s that share only the K_a. The same holds for K₇ ∨ C₅, using two disjoint edges of C₅. K₉ is not biplanar (CLM-0022), so the deleted edge must lie in K_a.
   - For a = 1, K_a has no edge, so β ≥ 2.
   - For K₁₀, every deletion leaves a K₉.
4. **The remaining edge-deleted joins are not biplanar.**

| Graph | Classes | Certificate |
| --- | --- | --- |
| (K₇ − e) ∨ C₅ | 1 | CLM-0140 |
| (K₄ − e) ∨ F, F 6-Ore on 11 vertices | 2 | CLM-0143 |
| (K₃ − e) ∨ F, F 7-Ore on 13 vertices | 3 | CLM-0143 |
| 2K₁ ∨ F, F 8-Ore on 15 vertices, Hajós split 1 \| 6 | 1 | [nine-flexibility/probe-hajos-k8-k8](../nine-flexibility/probe-hajos-k8-k8/) |
| 2K₁ ∨ F, F 8-Ore on 15 vertices, split 2 \| 5 | 1 | [probe-ore-k8-k8-split2](probe-ore-k8-k8-split2/) (new) |
| 2K₁ ∨ F, F 8-Ore on 15 vertices, split 3 \| 4 | 1 | [probe-ore-k8-k8-split3](probe-ore-k8-k8-split3/) (new) |

The three 8-Ore classes on 15 vertices are the splits 1 | 6, 2 | 5 and 3 | 4. Exchanging x and y turns a split s | 7 − s into 7 − s | s, so these three cover every case. This matches the count of 3 in the S042 generation. So every Ore-type case has β ≥ 2. ∎

## The new certificates

Each new bundle holds a 17-vertex, 85-edge graph: two nonadjacent probes joined to all of an 8-Ore graph F on 15 vertices.

**How F is built.** Take K₈ on vertices 0–7 and delete the edge 01. Add a K₇ on vertices 8–14. Join vertex 0 to the first 7 − s of vertices 8–14, and vertex 1 to the other s, where s is 2 or 3. [build_probes.py](build_probes.py) builds the inputs and checks that F is not 7-colourable, is 8-colourable and has clique number 7.

**What the solver found.** The repository solver (`check --split-first`, engine k9-merge-v2) found each graph not biplanar in under a second. It used 78 K₉-contraction cuts, a few merge cuts and 6 Kuratowski cuts. drat-trim verified the proofs, and `verify` replays them.

**What follows.** These graphs are the probe gadget of Route A over the sparsest 8-critical cores, so they close those cores as well.

## Replay

```
python validation/lower-bound/m1-below-19/join_types.py
python validation/lower-bound/m1-below-19/build_probes.py OUTDIR
python tools/earth_moon_solver.py verify validation/lower-bound/m1-below-19/probe-ore-k8-k8-split2 --input validation/lower-bound/m1-below-19/probe-ore-k8-k8-split2/input.json --drat-trim PATH/drat-trim.exe
python tools/earth_moon_solver.py verify validation/lower-bound/m1-below-19/probe-ore-k8-k8-split3 --input validation/lower-bound/m1-below-19/probe-ore-k8-k8-split3/input.json --drat-trim PATH/drat-trim.exe
```
