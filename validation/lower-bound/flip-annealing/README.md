# Flip annealing over pairs of triangulations (21 December 2026)

*Lower-bound search. No lower-bound evidence: 9 ≤ χ₂ ≤ 12 stands, and no candidate was split or refuted.*

Every biplanar graph lies in the union of two simple triangulations of the sphere on the same labelled vertices. So a search can move through pairs (T₀, T₁) of triangulations by edge flips, each of which costs O(1). This folder records two engines built that way and what they found in one session on four cores.

## What is exact here and what is not

| Item | Status |
| --- | --- |
| The nine split certificates in [splits/](splits/), checked by [verify_splits.py](verify_splits.py) | **Exact.** Each one proves β(G) ≤ u for one route H candidate. |
| The hard-control graph in [hard-control/](hard-control/), checked by [verify_hard_control.py](verify_hard_control.py) | **Exact.** A biplanar graph with χ = 9 and χ_f = 8 (CLM-0158). |
| Every other number below | **Heuristic.** These are the best values the annealers found, not proved optima. |

## Engines

The sources are in [src/](src/). Build each with `g++ -O3 -march=native`.

**[beta_anneal.cpp](src/beta_anneal.cpp)** takes a fixed graph G. Its energy is the number of edges of G that lie in neither triangulation, an upper bound on β(G), the fewest edge deletions that leave a biplanar graph. Energy 0 would be an explicit split. It makes about 60 million flips a second and restarts every few seconds.

**[pa2.cpp](src/pa2.cpp)** and its slower predecessor [count_anneal3.cpp](src/count_anneal3.cpp) search over the union graph itself. The energy is T_k(U), the exact number of partitions of V into at most k independent sets, so T₉ = 0 means χ(U) ≥ 10.
- `pa2` stores the list of current partitions. Adding an edge filters the list, and removing an edge enumerates only the partitions that put its ends together.
- Moves are flips, relocating a degree-3 vertex, and swapping two labels in one layer.
- J extra edges outside the triangulations can be allowed. J = 1 is the milestone M1 search.
- A clique cap W is optional.

**[frac_anneal.cpp](src/frac_anneal.cpp)** (22 December) is `count_anneal3` with one more rule: χ_f(U) ≤ F at every step.
- After each move that adds an edge, it lists the maximal independent sets of U by Bron–Kerbosch. It then solves max Σ w_v subject to w(I) ≤ 1 for each set, with a small floating-point simplex using Bland's rule. The move is rejected if the optimum exceeds F.
- On 28 test graphs the LP agreed with scipy's HiGHS, among them K₆ ∨ C₅ (8.5), K₈ (8) and C₅ (2.5).
- Optional extras: a move that masks or unmasks a layer edge (U is then the union minus the masked edges), and a cap above which counts are treated as equal.

## Results

### Route H candidates: better partial splits, nothing decided

The repository's best partial splits came from 30-minute native runs ([native-runs.json](../route-h/native-runs.json)). `beta_anneal` ran for 26 s per candidate on one core, with seed 101 and five restarts.

| Candidate | n | m | Unplaced edges, repo (30 min) | Unplaced edges, here (26 s) |
| --- | ---: | ---: | ---: | ---: |
| 0665-47-268 | 47 | 268 | 11 | 10 |
| 0890-91-522 | 91 | 522 | 25 | 21 |
| 0890's tight subgraph | 28 | 156 | 4 (3 in the [route-h README](../route-h/README.md)) | 2 |
| 0901-94-545 | 94 | 545 | 54 | 35 |
| 1455-55-305 | 55 | 305 | 11 | 9 |
| 1456-52-299 | 52 | 299 | 16 | 13 |
| 1457-55-312 | 55 | 312 | 11 | 10 |
| 1458-95-538 | 95 | 538 | 28 | 20 |
| 1459-103-591 | 103 | 591 | 46 | 34 |

- The tight subgraph run was four 50 s runs on 28 vertices.
- Earlier unsaved runs with other seeds gave 12 for 1456 and 9 for 1457.
- Run `python validation/lower-bound/flip-annealing/verify_splits.py` to check the certificates. It takes under a second.
  - The checker confirms that every certificate lists exactly the candidate's edges, once each, as two planar layers plus the unplaced set.
  - A negative test was run: moving the tight subgraph's two unplaced edges into a layer, dropping an edge, or listing one twice are all rejected.

Every candidate stays several to dozens of edges from a split under a search that beats the repository's native records. That is weak evidence that none of them is biplanar. It is not a refutation.

**Exact attempts on the tight subgraph.** Splitting it means writing it as two edge-disjoint triangulations. Two exact SAT encodings were tried, both in [src/](src/):
- [tri_split.py](src/tri_split.py) uses face variables, with lazy cuts for vertex links and connectivity. It stopped at UNKNOWN after 83 s and 4,916 cuts.
- [schnyder_split.py](src/schnyder_split.py) encodes each layer's planarity with Schnyder's three orders. It splits K₆ ∨ C₅ and K₁₂ − 6K₂ in seconds. Within 50 s it did not refute even K₉ or K₁₀ − K₃, so it needs symmetry breaking before it can refute anything.

**Settled later the same day.** The tight subgraph is not biplanar, because it has a four-vertex cut, so 0890 is not biplanar either ([route H](../route-h/README.md#0890-is-not-biplanar)). Its partial splits here stay valid as upper bounds on β. On 22 December the other seven were shown not to be biplanar as well ([route H](../route-h/README.md)).

Szeider's property (iii) was also checked exactly on all nine route H graphs, 1412 included. It says at most two vertices outside a K₇ can be complete to it. No K₇ in any of them has a single common neighbour, so the property does not apply.

### Calibration of beta_anneal

Every known case was matched in 3 s:

| Graph | β |
| --- | ---: |
| K₈ | 0 |
| K₉ − e | 0 |
| K₉ | 1 |
| K₁₀ − K₃ | 1 |
| K₁₀ − 2K₂ | 0 |
| K₁₀ | 2 |
| K₁₁ − 3K₂ | 1 |
| K₁₂ − 6K₂ | 0 |
| K₆ ∨ C₅ | 0 |
| K₇ ∨ C₅ | 2 |

### β of structured ten-chromatic graphs (heuristic upper bounds)

The 102 graphs are joins, cycle blow-ups and K_a ∨ Hajós sums, run for 2 s each.
- No graph went below β = 2.
- β = 2 only for K₁₀, K₇ ∨ C₅ and K₄ ∨ Hajós(K₆, K₆) (15 vertices, 79 edges).
- The full distribution is {2: 3, 3: 28, 4: 12, 6: 20, 7: 4, 9: 10, 10: 20, 11: 5}.

Twelve-second runs gave these values for the cycle blow-ups:

| Graph | n, m | β found |
| --- | --- | ---: |
| C₅[4,3,4,3,3] | 17, 78 | 1 |
| C₅[4,3,4,3,4] | 18, 88 | 2 |
| C₅[4,4,4,3,3] | 18, 89 | 3 |
| C₅[4,4,4,4,3] | 19, 99 | 5 |
| C₅[K₄], C₇[K₄], C₉[K₄] | 20, 28 and 36 vertices | 8 each |

**K₁ ∨ H for nine-chromatic biplanar cores.**
- Of the 1,294 harvested non-8-colourable seeds in [nine-flexibility](../nine-flexibility/), 434 were reduced to critical cores by SAT deletion before the run was stopped. There was no proof logging.
- 20 distinct cores H have K₁ ∨ H inside the 6n − 12 budget. Each K₁ ∨ H is ten-chromatic, but most contain K₉, so they are trivially non-biplanar.
- None came out below β = 2: three gave 2 and the rest 3 or 4. The four with clique number 8 gave 3 or 4. So M1 was not found this way.

### Fewest colourings found (heuristic)

Each entry is the least T_k(U) found for a biplanar U on n vertices.

| k | Constraint | n = 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | none | 2 | 3 | 5 | 6 | 7 | 21 | 63 | 189 | 504 | 1920 |
| 9 | J = 1 extra edge | | 1 | 1 | 1 | 2 | 6 | | | | |
| 8 | K₈-free | | | | | 2 | **0** | **0** | 4 | 22 | 11 |
| 8 | K₇-free | 7 | 11 | 16 | 31 | 42 | 18 | 11 | 10 | 32 | 36 |

- **Nine colours.**
  - The n = 13 optimum is K₅ ∨ H, with H the complement of the Wagner graph (checked by isomorphism). It has 66 = 6n − 12 edges and exactly seven partitions into nine independent sets. An exact count over joins K_a ∨ H with α(H) ≤ 2, by matchings in the complement, gives the same 7.
  - The n = 14, 15 and 16 optima are that graph plus one, two and three vertices of degree 6, each of which triples the count. That is padding, not new structure.
  - The 17-vertex graph found is different: it has χ_f = 9 and two universal vertices.
- **K₈-free at eight colours.** The zeros at n = 14 and 15 are nine-chromatic graphs with χ_f = 17/2. They are fractionally forced, the class the repository's move engine already finds; the repository's positive controls include 14-vertex examples.
- **The hard control was not passed on 21 December.** It asks for χ = 9 with χ_f ≤ 8, such as the hand-built 20/98 and 21/99 graphs. The K₇-free row never reached 0, and its values are not monotone in n, so they have not converged. [It was passed the next day](#the-hard-control-is-passed-22-december) by a run that imposed χ_f ≤ 8.
- **J = 1.** T₉ = 0 would be M1. Below 19 vertices M1 is already confined to the narrow join windows of [m1-below-19](../m1-below-19/), so these small runs add little.

## The hard control is passed (22 December)

The hard control asks a search from random starts for a biplanar graph with χ = 9 and χ_f ≤ 8. If F9 holds, a ten-chromatic witness must have the same property one level up: χ − χ_f ≥ 1.

**Result (exact).** One run found such a graph.
- The command was `frac_anneal 18 8 8 2400 101 0.8 0.12 40 PREFIX 7`: n = 18, k = F = 8, ω ≤ 7, no mask moves.
- It reached T₈ = 0 on its ninth restart, after about six minutes on one core.
- The graph is [hard-control/chi9-chif8-18-96.json](hard-control/chi9-chif8-18-96.json).

`verify_hard_control.py hard-control/chi9-chif8-18-96.json --drat-trim PATH --core` checks it exactly:
- the two layers are planar and edge-disjoint, with 48 edges each, so the graph has 96 = 6n − 12 edges and both layers are triangulations;
- ω = 7;
- there is a 9-colouring, and the 8-colouring CNF is unsatisfiable, with a Glucose DRAT proof checked by drat-trim;
- χ_f = 8: a rational fractional colouring and a rational fractional clique, each of weight 8, are checked exactly.

**Structure.** These facts describe the graph and carry no weight in the result. `--core` checks them with plain SAT calls (no proof logging) and a floating-point LP for χ_f(R).

The graph is not 9-critical. Its 9-critical core has 16 vertices and 84 = 6·16 − 12 edges, so the core alone is two triangulations. It is K₂ ∨ R:
- two universal vertices over a 7-critical graph R with 14 vertices and 55 edges;
- ω(R) = 5 and χ_f(R) = 6;
- R is 6-connected, so it is not a Hajós join;
- R is not a join, and its only symmetry is an involution that swaps six pairs of vertices.

How the layers carry the join:
- Each apex has 11 of R's 14 vertices as neighbours in one layer and the other 3 in the other layer.
- The edge between the apices is in the first layer.
- R has 55 = 4h − 1 edges, the most that a biplanar K₂ ∨ R allows (Euler).
- So R is not in [route C](../../../lower-bound/PROOF_MAP.md#route-c-two-apices-over-a-planar-graph-plus-a-linear-forest)'s class, whose members have at most 4h − 6 edges. Route C places both apices in one layer, and this layout does not.

**The ten-colour analogue.** The core is the nine-colour version of the shape K₂ ∨ H₈. CLM-0139 lists that shape as one form a ten-chromatic join could take. The proof map's a = 2 window (8-critical F on 15 or 16 vertices with e(F) ≤ 4|F|) is that shape on at most 18 vertices, with one edge of the join allowed to be missing. The analogue is harder in one respect:
- R has 10 more edges than the Kostochka–Yancey minimum for a 7-critical graph on 14 vertices, which is 45.
- An 8-critical H on 16 vertices must have between 59 (that minimum) and 63 (the Euler bound) edges, so it can exceed the minimum by at most 4.

**What it changes.**
- On 21 December, the K₈-free runs found only fractionally forced zeros (χ_f = 17/2, at n = 14 and 15), and their best at n = 18 was 11. The K₇-free runs found none, and they could not have found this graph, which contains K₇s.
- With χ_f ≤ 8 imposed, flip search reaches a genuine example from random starts. It did so once, in the restarts listed below.
- How much the χ_f test contributed is unclear. In the successful run it rejected 56 of the 359,317 moves it checked, so it rarely bound. The engine also differs from 21 December's.
- It is smaller than the hand-built 20/98 (ω = 7) and 21/99 (ω = 8) controls. Whether smaller examples exist was not checked.
- It is not lower-bound evidence. Nine-chromatic biplanar graphs are known.

**The runs.** All are heuristic, with Thi 0.8 and Tlo 0.12. The k = 8 runs impose χ_f ≤ 8 (F = 8). Best is the fewest 8-colour partitions reached.

| Seed | n | ω at most | Mask moves | Restart | Time | Best |
| ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 101 | 18 | 7 | none | 40 s | 6 min, stopped at 0 on the ninth restart | **0** |
| 302 | 18 | 7 | none | 60 s | 30 min, 30 restarts | 4 |
| 102 | 20 | 7 | none | 40 s | 9 min, stopped by hand | 28 |
| 104 | 20 | no cap | none | 40 s | 9 min, stopped by hand | 12 |
| 105 | 20 | 7 | 6% | 40 s | 10 min, stopped by hand | 1,798 |
| 106 | 18 | 6 | 6% | 40 s | 5 min, stopped by hand | 50,405 |
| 103 | 22 | 7 | none | 40 s | stopped by hand before any state was recorded | — |
| 301 | 20 | 6 | none | 60 s | 30 min, 30 restarts | 4,027 |

- The successful setting was run twice. Seed 302 never reached 0, and 9 of its 12 best restarts ended at 4. So 1 restart in 39 reached 0.
- The two runs with mask moves did worse than the runs without.
- The successful run's eight other restarts ended at 6, 8, 8, 8, 8, 8, 12 and 12.
- Four runs at nine colours with F = 9, n = 20 to 24, never reached a state with fewer partitions than their count cap (3,000,000 or 200,000) in 4 to 15 minutes. They were stopped.

## Two apices (22 December)

**Mode.** `frac_anneal` with `apices = 2` keeps vertices n − 1 and n − 2 adjacent to every other vertex. Each state is then K₂ ∨ R, and T_k counts the partitions of R into k − 2 independent sets. At k = 9, a zero would be a biplanar K₂ ∨ H with χ(H) ≥ 8, the shape CLM-0139 allows, and would prove χ₂ ≥ 10.

**Runs (heuristic).** All use F = k, Thi 0.8 and Tlo 0.12, with no mask moves.

| Seeds | n | k | ω at most | Restarts | Best | R in the best state |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 501, 502, 503 | 16 | 8 | 7 | 46 | 1 | Three different graphs, none isomorphic to the hard-control R. Each has 55 = 4h − 1 edges, ω = 5 and χ_f = 6, and exactly one 6-colouring up to the names of the colours. |
| 401 | 17 | 9 | 8 | 30 | 720 | 59 = 4h − 1 edges, ω = 6, χ_f = 13/2 |
| 402 | 18 | 9 | 7 | 30 | 9,258 | 63 = 4h − 1 edges, ω = 5, χ_f = 6 |
| 403 | 18 | 9 | 8 | 20 | 2,676 | 63 = 4h − 1 edges, ω = 6, χ_f = 13/2 |

The χ_f values in the last column come from a floating-point LP.

**The positive control failed.** The first row searches a space that contains the hard-control core, which has 16 vertices, two universal vertices, ω = 7 and χ_f = 8. Still, every one of its 46 restarts stopped at 1 or more, and most stopped at exactly 1. So this mode does not reliably find a known zero one level down, and its nine-colour values say little about ten colours.

**Comparison.** At nine colours on 17 and 18 vertices, the 21 December runs without the apex rule reached 504 and 1,920 (CLM-0154). The apex rule did not improve on them.

**Fractional side.** At F = 9, the χ_f test rejected no move in the three nine-colour runs, out of 1,008,540 checks. A rejection there would have been a biplanar graph with χ_f > 9, contrary to F9. The engine does not save rejected states, so it would have been lost; none occurred. This is a weak check of F9: every state is a two-apex graph, the class the search was restricted to.

## Reproduction

The raw run logs stayed in the session scratch space. The certificates and sources here are enough to check every exact statement. Typical commands:

```
g++ -O3 -march=native -o beta_anneal src/beta_anneal.cpp
./beta_anneal graph.txt 26 101 0.8 0.12 6 layout.txt 0
g++ -O3 -march=native -o pa2 src/pa2.cpp
SW=4 ./pa2 17 9 40 31 0.25 0.05 15 out 0 0 99
g++ -O3 -march=native -o frac_anneal src/frac_anneal.cpp
./frac_anneal 18 8 8 2400 101 0.8 0.12 40 out 7          # the hard-control run
./frac_anneal 18 9 9 1800 402 0.8 0.12 60 out 7 0 3000000 2   # two apices, ten colours
python verify_hard_control.py hard-control/chi9-chif8-18-96.json --drat-trim PATH --core
```

The hard-control run is seeded and deterministic in its moves. Its stopping time depends on the clock, so a replay on other hardware may follow a different path.

Graph files have the form `n m` followed by `u v` lines.
