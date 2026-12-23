# Milestone M1 below 19 vertices

*17 December 2026. Evidence for §5 of [lower-bound/PROOF_MAP.md](../../../lower-bound/PROOF_MAP.md). This does not raise the lower bound: 9 ≤ χ₂ ≤ 12 stands.*

**Update, 22 December 2026: every window below is closed, so M1 needs at least 19 vertices.**
- [ONE_MISSING_EDGE.md](ONE_MISSING_EDGE.md) proves that a ten-chromatic graph on at most 18 vertices has β(G) ≥ 2. It is a hand proof with large computer-checked steps, unreviewed.
- [CLOSED_WINDOWS.md](CLOSED_WINDOWS.md) is a shorter proof of the weaker statement β(G) ≥ 1: every biplanar graph on at most 18 vertices is 9-colourable. Also unreviewed.

The rest of this page is the state of 17 December. Its searches now serve as cross-checks of the complete lists.

Milestone M1 asks for a 10-chromatic graph G with β(G) ≤ 1, meaning one edge deletion leaves a biplanar graph. Any proof of χ₂ ≥ 10 passes through it. The work described below settled every small case of M1 except a few families of non-Ore critical graphs. It closed one of those families completely and tested every graph found in two others.

## Result

**Theorem.** Let G be a 10-critical graph on at most 18 vertices with β(G) ≤ 1. Then G = K_a ∨ F, where F is a (10 − a)-critical graph with a connected complement that is **not an Ore graph**, and F lies in one of these windows:

| a | Order of F | Edges of F |
| --- | --- | --- |
| 3 | 13, 14 or 15 | at most 3\|F\| + 4, so 42–43, 46 or 49 |
| 2 | 15 or 16 | at most 4\|F\|, so 56–60 or 60–64 |
| 1 | 17 | at most 5\|F\| − 5, so 72–80 |

The first row's 13-vertex case has since been closed (see [The windows](#the-windows)).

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

## The windows

[critical_window.py](critical_window.py) enumerates the k-critical graphs of a window by SAT, up to isomorphism. It encodes:
- minimum degree k − 1, no K_k, and the edge range;
- a cut for every most-balanced partition into k − 1 classes, added up front;
- lazy cuts for other colourings;
- cuts for each critical subgraph found;
- the symmetry break of Codish, Miller, Prosser and Stuckey (2019);
- optionally, Gallai's theorem that the vertices of degree k − 1 induce a forest of cliques and odd cycles, so no induced C₄ or K₄ − e among them.

The script describes each of these in its own text.

**Status of the answers.** "UNSAT" is a solver verdict without proof logging. The positive controls check the method: it finds exactly the 2, 5 and 21 four-critical graphs on 7, 8 and 9 vertices, with and without the Gallai cuts. The symmetry break kept a representative of every isomorphism class on 5, 6 and 7 vertices.

**Testing the graphs found.** For each window graph F, [edge_deleted_joins.py](edge_deleted_joins.py) finds the edges of K_a ∨ F that lie in every K₉. It writes one deletion per orbit of the automorphism group. The repository solver (`check --split-first`) then decides each one.

| Window | Search | Graphs found | One-edge deletions tested | Result |
| --- | --- | --- | --- | --- |
| a = 3: 7-critical, 13 vertices, 42–43 edges | **Complete**: UNSAT in 618 s, and again in 1,146 s with the Gallai cuts, finding the same classes | 2 classes, with 42 and 43 edges, each with two disjoint K₆ | 2, one orbit each (an edge of the K₃) | **All not biplanar** ([window-7-critical-13](window-7-critical-13/)) |
| a = 3: 7-critical, 14 vertices, 46 edges | Partial: stopped at the 30-minute cap | 3 classes, each with four K₆ | 3 | All not biplanar ([window-7-critical-14](window-7-critical-14/)) |
| a = 2: 8-critical, 15 vertices, 56–60 edges | Partial: stopped at the 30-minute cap | 46 classes, all containing K₇ | 170 | All not biplanar, every proof verified by drat-trim ([window-8-critical-15](window-8-critical-15/verdicts.jsonl)) |

So **the window a = 3, |F| = 13 is closed**, and on 17 December the theorem's windows shrank to:
- a = 3 with |F| ∈ {14, 15};
- a = 2 with |F| ∈ {15, 16};
- a = 1 with |F| = 17.

No window graph found anywhere gives β ≤ 1. Since 22 December these windows are closed too. The complete lists show what the two partial searches had found: all 3 graphs on 14 vertices, and 46 of the 64 graphs on 15 vertices that contain K₇ and have 56–60 edges.

**The hard candidates.** In five of the 170, K₂ ∨ F − e has 89 edges, one below 6n − 12. They came from three graphs F with 59 edges and independence number 2. One of them is a K₅ extended to two K₇s, plus a K₆ attached to the private vertices. In the first runs these five took the solver 11–23 minutes each, with up to 44,422 Kuratowski cuts. Those runs used the NetworkX fallback, because the native planarity library (`tools/native/build.bat`) was not built. With it built, the five fall in 3.5–13.6 seconds each, every proof verified again. So solve time does not single them out. They are simply the deletions closest to the edge budget.

**Where the evidence is.** The run directories and times in verdicts.jsonl are from the fallback runs. The 170 proof bundles total 613 MB, so git holds only the inputs and [verdicts.jsonl](window-8-critical-15/verdicts.jsonl). That file pins each input, CNF and proof by SHA-256. The bundles themselves are in the gitignored `artifacts/tmp/m1-below-19/`, and rerunning `check` on an input rebuilds its bundle.

## Replay

```
python validation/lower-bound/m1-below-19/join_types.py
python validation/lower-bound/m1-below-19/build_probes.py OUTDIR
python validation/lower-bound/m1-below-19/critical_window.py 13 7 42 43 3600 OUT.json gallai
python validation/lower-bound/m1-below-19/edge_deleted_joins.py validation/lower-bound/m1-below-19/window-7-critical-13/window-graphs.json OUTDIR 3
python tools/earth_moon_solver.py check --split-first --out RUNDIR --seconds 1800 OUTDIR/*.json
python tools/earth_moon_solver.py verify validation/lower-bound/m1-below-19/probe-ore-k8-k8-split2 --input validation/lower-bound/m1-below-19/probe-ore-k8-k8-split2/input.json --drat-trim PATH/drat-trim.exe
python tools/earth_moon_solver.py verify validation/lower-bound/m1-below-19/probe-ore-k8-k8-split3 --input validation/lower-bound/m1-below-19/probe-ore-k8-k8-split3/input.json --drat-trim PATH/drat-trim.exe
```
