# Flip annealing over pairs of triangulations (21 December 2026)

*Lower-bound search. No lower-bound evidence: 9 ≤ χ₂ ≤ 12 stands, and no candidate was split or refuted.*

Every biplanar graph lies in the union of two simple triangulations of the sphere on the same labelled vertices. So a search can move through pairs (T₀, T₁) of triangulations by edge flips, each of which costs O(1). This folder records two engines built that way and what they found in one session on four cores.

## What is exact here and what is not

| Item | Status |
| --- | --- |
| The nine split certificates in [splits/](splits/), checked by [verify_splits.py](verify_splits.py) | **Exact.** Each one proves β(G) ≤ u for one route H candidate. |
| Every other number below | **Heuristic.** These are the best values the annealers found, not proved optima. |

## Engines

The sources are in [src/](src/). Build each with `g++ -O3 -march=native`.

**[beta_anneal.cpp](src/beta_anneal.cpp)** takes a fixed graph G. Its energy is the number of edges of G that lie in neither triangulation, an upper bound on β(G), the fewest edge deletions that leave a biplanar graph. Energy 0 would be an explicit split. It makes about 60 million flips a second and restarts every few seconds.

**[pa2.cpp](src/pa2.cpp)** and its slower predecessor [count_anneal3.cpp](src/count_anneal3.cpp) search over the union graph itself. The energy is T_k(U), the exact number of partitions of V into at most k independent sets, so T₉ = 0 means χ(U) ≥ 10.
- `pa2` stores the list of current partitions. Adding an edge filters the list, and removing an edge enumerates only the partitions that put its ends together.
- Moves are flips, relocating a degree-3 vertex, and swapping two labels in one layer.
- J extra edges outside the triangulations can be allowed. J = 1 is the milestone M1 search.
- A clique cap W is optional.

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

**Settled later the same day.** The tight subgraph is not biplanar, because it has a four-vertex cut, so 0890 is not biplanar either ([route H](../route-h/README.md#0890-is-not-biplanar)). Its partial splits here stay valid as upper bounds on β.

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
- **The hard control is not passed.** It asks for χ = 9 with χ_f ≤ 8, such as the hand-built 20/98 and 21/99 graphs. The K₇-free row never reached 0, and its values are not monotone in n, so they have not converged.
- **J = 1.** T₉ = 0 would be M1. Below 19 vertices M1 is already confined to the narrow join windows of [m1-below-19](../m1-below-19/), so these small runs add little.

## Reproduction

The raw run logs stayed in the session scratch space. The certificates and sources here are enough to check every exact statement. Typical commands:

```
g++ -O3 -march=native -o beta_anneal src/beta_anneal.cpp
./beta_anneal graph.txt 26 101 0.8 0.12 6 layout.txt 0
g++ -O3 -march=native -o pa2 src/pa2.cpp
SW=4 ./pa2 17 9 40 31 0.25 0.05 15 out 0 0 99
```

Graph files have the form `n m` followed by `u v` lines.
