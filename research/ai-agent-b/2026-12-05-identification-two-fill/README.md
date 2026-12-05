# Two-fill geometry exclusions for identification leads 12 and 13

Neither I12 nor I13 in the [identification archive](../2026-12-05-identification-leads/README.md)
can be split into two planar layers. The geometry archives match the
literal labelled graphs and proper ten-colourings in that archive.
These are the original identifications, not the later edge exchanges.

| Graph | Vertices | Edges | Distinct pair orbits | Equal missing-fill orbits | Tested cases |
| --- | ---: | ---: | ---: | ---: | ---: |
| I12 | 26 | 142 | 1,808 | 22 | 3,638 |
| I13 | 26 | 142 | 930 | 12 | 1,872 |

Any planar split can be completed to two triangulations on the same
labels. Since the combined deficit is two, the fill counts are (0,2)
or (1,1), up to exchanging pages. An original edge used as a fill must
come from the opposite original page. Repeating a fill in both pages
is possible only for an edge absent from the original graph.
The orbit checker verifies every listed permutation, and covers
52,650 labelled choices in (0,2) and 52,833 in (1,1) for each graph.
All **5,510** scoped necessary face models are infeasible.

There are four independent ordinary-CNF DRAT checks per graph, two
per mode. These are spot checks against the complete enumeration,
not a substitute for verifying coverage or replaying the other
cases. The existing portable verifier checks the whole archive:

```sh
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_I12.json.gz
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_I13.json.gz
```

A timeout is not evidence. Together with the
[earlier one-fill and common-core proof](../2026-12-05-one-fill/README.md),
this closes five of the six archived identification leads. I0 is
not resolved in this checkpoint.
