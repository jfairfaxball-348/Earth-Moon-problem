# Two-fill geometry of the original edge exchanges

This checkpoint rules out **E2, E3, E5, E6** from the
[original double-exchange archive](../2026-12-05-edge-exchanges/README.md).
Each labelled graph has 26 vertices, 142 edges, and chromatic number
exactly ten, with the same edge set and proper ten-colouring as the
already published colour archive.

All seven original retained double-exchange examples are now nonbiplanar:
E0 and E1 were excluded in the original checkpoint; E4 was excluded by
its [saturated shell](../2026-12-05-E4-saturated-shell/README.md).
The five separately archived [RX examples](../2026-12-05-residual-geometry-complete/README.md)
are not part of this original seven.

## Exhaustive page-completion cases

| Graph | Distinct-pair orbits | Equal missing-edge orbits | All mode/orbit cases |
| --- | ---: | ---: | ---: |
| E2 | 2,456 | 26 | 4,938 |
| E3 | 2,456 | 26 | 4,938 |
| E5 | 2,456 | 26 | 4,938 |
| E6 | 1,799 | 22 | 3,620 |

The total is **18,434** infeasible cases. Two triangulations
on 26 vertices have a combined 144 edges, so a splitting of the
142-edge graph can only have page-completion deficits (0,2) or
(1,1), up to swapping pages. An original edge can be used as a
fill only on the opposite page to its original copy. The same
missing edge can fill both pages if it is absent from the original
graph. Each graph's verified orbit deck covers 52,650 labelled
choices in (0,2) and 52,833 in (1,1).

The solver ruled out a necessary triangulation face model in
every case. Four separate ordinary-CNF proof samples per graph
passed an external DRAT checker, including two from each mode.
The proof samples check the computation but are not substituted
for complete enumeration. Full orbit and model replay uses the
portable verifier:

```sh
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_E2.json.gz
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_E3.json.gz
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_E5.json.gz
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_E6.json.gz
```

Run the independent colour-and-edit replay in the original
checkpoint to verify that the described exchanges really lead to
these exact-ten graphs. A timeout is not evidence. This is an
exclusion of named graphs, not of all double exchanges or of
any wider construction family.
