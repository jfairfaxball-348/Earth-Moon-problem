# Crossed packings beyond the intersection test

Two new labelled exact-ten, order-29 candidates build on the [two-site held-pair construction](../2026-12-12-crossed-alpha4-held-pair/README.md). **Neither has a verified planar split.** Both retain their complete 9-core, no induced 28-site alpha-three subgraph, no literal K9, and no induced 19-site alpha-two subgraph.

| Candidate | Four-set information | Colour mechanism |
| --- | --- | --- |
| 29/155 | 72 independent fours, no two disjoint, no site common to all | Nine classes would require two disjoint fours. Four genuine edges could be removed from a full-core 29/159 without losing the held colour obstruction. |
| 29/161 | 128 independent fours and 1,344 disjoint pairs of individually eligible old triples | Individually eligible does not imply simultaneously usable. Each site's triple occurs in a valid old nine-partition, but the two allowed lists admit no disjoint pair that tiles the remainder together. |

Both new sites can share a hue in a checked proper nine-colouring before their actual marked edge is restored. The ten-colourings of the final graphs and every eligible old triple are verified independently. The second graph specifically separates a joint exact-cover obstruction from both disjointness tests: it has disjoint independent fours and even has disjoint fours whose old triples separately fit valid nine-colourings. Looking only for overlapping classes or individually blocked classes would miss this obstruction.

Replay with `python -S verify.py`; the adjacent held-pair package supplies the standard-library coverage checker. The smaller edge count identifies a distinct candidate, not a measure of distance to a biplanar drawing.
