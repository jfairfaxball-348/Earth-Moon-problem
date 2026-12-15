# Autopsy of the certified nine-chromatic biplanar graphs

Inputs: Sulanke's graph from [validation/sulanke.json](../../validation/sulanke.json) and the 15 positive controls in [validation/lower-bound/discovery/2026-12-15-positive-controls/](../../validation/lower-bound/discovery/2026-12-15-positive-controls/). Computation: [tools/autopsy.py](tools/autopsy.py) → [data/autopsy.json](data/autopsy.json). Independent replay: [tools/replay.py](tools/replay.py), which uses no shared code with the producer.

## What is certified, and how

For every graph and every extracted core, the following were checked; everything is replayed by `tools/replay.py`, which passed all 21 certificate directories.

- **Biplanarity.** Both layers are planar (NetworkX), disjoint and union to the edge set.
- **Non-8-colourability.** The CNF is checked clause-by-clause to be the plain 8-colouring encoding of that graph, plus unit clauses on a verified clique. A CaDiCaL proof is then **VERIFIED by drat-trim**.
- **Nine-colouring.** An explicit proper 9-colouring is stored, so χ = 9 exactly.
- **Criticality.** For every vertex v there is an explicit proper 8-colouring of G − v, so every core is vertex-critical. Explicit 8-colourings of G − e are also stored for every critical edge e. "Critical edges" below counts edges e such that G − e is 8-colourable; the remaining edges are proved non-critical by DRAT-free SAT only and are not used in any claim.
- **Fractional number.** χ_f is exact, with both certificates:
  - lower bound: integer dual weights w, and the exact maximum-weight independent set A (own branch and bound in the replay);
  - upper bound: an explicit rational fractional colouring.
- **Isomorphism.** Classes are exact (VF2, [data/isomorphism.json](data/isomorphism.json)); WL hashes were not trusted. The 16 graphs give **14 core classes**: Sulanke ≅ core(L0032) ≅ core(L0040).

The core extraction is greedy (delete vertices while non-8-colourability persists). What is proved is that the result is vertex-critical; minimum size or uniqueness of the core is not claimed.

## Table

| Graph | Union n/m | α | χ_f union | Core n/m | α | ω | χ_f core | Critical edges | Euler slack | Structure of core |
| --- | --- | ---: | --- | --- | ---: | ---: | --- | --- | ---: | --- |
| Sulanke | 11/50 | 2 | 17/2 | 11/50 | 2 | 8 | 17/2 | 50/50 | 4 | K6 ∨ C̄5 (= K6 ∨ C5) |
| L0032 | 18/91 | 3 | 17/2 | 11/50 | 2 | 8 | 17/2 | 50/50 | 4 | ≅ Sulanke |
| L0040 | 14/71 | 3 | 17/2 | 11/50 | 2 | 8 | 17/2 | 50/50 | 4 | ≅ Sulanke |
| L0015 | 14/71 | 3 | 17/2 | 12/58 | 2 | 8 | 17/2 | 54/58 | 2 | K5 ∨ F̄, F f.c. on 7 vertices, 8 edges |
| L0045 | 14/71 | 2 | 17/2 | 13/62 | 2 | 8 | 17/2 | 61/62 | 4 | K4 ∨ F̄, F f.c. on 9 vertices, 16 edges |
| L0023 | 20/106 | 3 | 17/2 | 13/63 | 2 | 8 | 17/2 | 61/63 | 3 | K4 ∨ F̄, F f.c. on 9 vertices, 15 edges |
| L0048 | 20/107 | 3 | 17/2 | 13/64 | 2 | 8 | 17/2 | 60/64 | 2 | K4 ∨ F̄, F f.c. on 9 vertices, 14 edges |
| L0020 | 14/70 | 2 | 17/2 | 14/70 | 2 | 8 | 17/2 | 63/70 | 2 | K3 ∨ F̄, F f.c. on 11 vertices, 21 edges |
| L0030 | 14/68 | 2 | 17/2 | 14/68 | 2 | 8 | 17/2 | 64/68 | 4 | K3 ∨ F̄, F f.c. on 11 vertices, 23 edges |
| L0046 | 16/83 | 2 | 17/2 | 16/83 | 2 | 7 | 17/2 | 76/83 | 1 | K1 ∨ F̄, F f.c. on 15 vertices, 37 edges |
| L0049 | 24/129 | 3 | 17/2 | 16/80 | 2 | 8 | 17/2 | 76/80 | 4 | K1 ∨ F̄, F f.c. on 15 vertices, 40 edges |
| L0021 | 16/82 | 3 | 25/3 | 16/82 | 3 | 8 | 25/3 | 78/82 | 2 | K1 ∨ (15-vertex body, connected complement) |
| L0047 | 18/95 | 3 | 25/3 | 16/81 | 3 | 8 | 25/3 | 74/81 | 3 | K1 ∨ (15-vertex body, connected complement) |
| L0024 | 24/132 | 4 | 25/3 | 17/89 | 3 | 8 | 25/3 | 84/89 | 1 | connected complement |
| L0022 | 18/94 | 3 | 25/3 | 18/94 | 3 | 8 | 25/3 | 91/94 | 2 | connected complement |
| L0008 | 20/107 | 3 | 25/3 | 20/107 | 3 | 8 | 25/3 | 98/107 | 1 | connected complement |

Notes on the table:
- "f.c." means factor-critical and triangle-free, the complement component required by [Theorem A](THEOREMS.md#theorem-a--vertex-critical-graphs-with-α--2-proved-elementary).
- Euler slack is 6n − 12 − m for the core.

## Findings

1. **Every certified nine-chromatic control is fractionally nine-chromatic: χ_f > 8 for all 16 graphs.** None of them is an integer-only obstruction. In every case the ninth colour is already paid for by the LP.

2. **Two fractional mechanisms, and only two, occur.**
   - *Odd anti-component (α = 2, χ_f = 17/2).* Ten classes. By Theorem B every α ≤ 2 nine-critical biplanar graph has exactly this form, K_s ∨ F̄ with a single factor-critical triangle-free F, and the excess χ − χ_f is exactly 1/2. The controls realise s = 6, 5, 4, 3, 1. The values s = 2 and s = 0 do not occur among the controls. Both were later constructed and certified ([BOUNDARY.md](BOUNDARY.md)), so every s from 0 to 6 occurs.
   - *Weighted capacity-3 boundary (α = 3, χ_f = 25/3).* Five classes. The dual has weights in {1, 2, 3}, W = 25 and capacity 3, so W = 8A + 1. That single unit of weight is the whole ninth colour.
   - No control has χ_f = 33/4, 49/6 or 8. Those values occur in the tracked research records (below) and in Hajós joins ([Theorem H](THEOREMS.md#theorem-h--the-exact-fractional-number-of-a-hajós-join-proved)).

3. **The cores are near-tight but not tight for Euler.** Slack is 1–4 edges. Every core except L0046 contains K8, so ω = 8 in 13 of the 14 classes. The only K8-free control core is L0046 (ω = 7, s = 1). The replay's greedy anchor clique has size 7 for L0046 and L0049; the anchor is only symmetry breaking, so its size does not matter.

4. **No nine-colour rigidity.** For each core and each non-adjacent pair {u, v}, explicit proper 9-colourings of G + uv and of G / uv (u, v identified) were found ([data/rigidity.json](data/rigidity.json)). So **no pair is forced equal or forced distinct in all 9-colourings, and no single-edge completion or identification of any core (biplanar or not) reaches ten colours**. The same holds for the new χ_f = 8 graphs and the r = 1 Sulanke star. The nine-colourings of these obstructions are flexible: the ninth colour is a local half-unit defect, not a global rigidity.

5. **Layer roles.** Every core uses both layers almost evenly; layer sizes are in `core_layer_edges` in [data/autopsy.json](data/autopsy.json). In the α = 2 family, any two odd anti-components would be completely joined, and each page restricted to that K_{a,b} is planar bipartite. This is the constraint (a−4)(b−4) ≤ 8 that kills two odd anti-components (Theorem B). **The second page is what limits a biplanar graph to one odd anti-component**, so to one half-colour of defect.

## Comparison with the χ_f = 8 obstructions

The ninth colour can also be invisible to the LP. These are the only such obstructions found among the tracked records and in this mission; all are certified below or by their owners. The scan was bounded: records with n ≤ 91 of 329 SAT-candidate records; see [README](README.md#bounded-scan-of-tracked-records).

| Graph | n/m | α | ω | Dual (weights / W / A) | Tight sets | GF(2) certificate S | GF(3), GF(5), GF(7) |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| parity-21-107-a (new) | 21/107 | 4 | 7 | {2,1} / 32 / 4 | 82 | induced C5 | none |
| parity-21-107-b (new) | 21/107 | 4 | 7 | {2,1} / 32 / 4 | 89 | induced C5 | none |
| Agent B K8-free D20 | 20/98 | 4 | 7 | {3,2,1} / 32 / 4 | 72 | induced C5 | none |
| Agent B donor | 29/134 | 5 | 7 | {2,1} / 48 / 6 | 720 | induced C5 (panel 0) | none |
| B lineage (34/162, 37/169, 39/202, 45/204) | | | | {2,1} / 48–80 / 6–10 | 692–36707 | same pentagon {1,3,4,9,10} | none |
| B lineage, larger (61/274, 66/323, 66/324) | | | | | up to 1.87 × 10⁶ | pentagon certificate (meet pattern not tabulated) | none |

In every case with n ≤ 45, S induces a 5-cycle and **every tight independent set meets S in exactly 0 or 2 vertices** ([data/pentagon_parity.json](data/pentagon_parity.json)). That is the integer mechanism ("pentagon parity"):
- W = 8A, so every 8-colouring uses only tight classes.
- A class meets the pentagon in at most α(C5) = 2 vertices, and by parity never in exactly one.
- So the classes would partition five vertices into pairs, which is impossible.

Fractionally, the pentagon is covered by its five non-edges with mass 1/2 each, so the LP sees no defect. In Sulanke's graph the same pentagon costs 5/2 fractional colours and 3 integral ones, and the LP prices the waste as 1/2. **The parity graphs are exactly the graphs in which the pentagon's waste has been made invisible**: every class that could carry a single pentagon vertex is forced below capacity.

Two records (35/164 and 43/199) have an optimal dual supported on a K8, and that dual has no GF(p) certificate. Optimal duals are not unique, so this neither excludes nor explains their non-8-colourability.

*Correction made during this work.* `tight.tight_sets` enumerates the support of w. A first version of the scan tested 1_V instead of 1_supp against the span of the tight sets, which let a weight-0 vertex pose as a "certificate" g = e_v. The scan and [tools/recheck_donors.py](tools/recheck_donors.py) now use 1_supp. The certificates above are all on positive-weight pentagons and replay independently.
