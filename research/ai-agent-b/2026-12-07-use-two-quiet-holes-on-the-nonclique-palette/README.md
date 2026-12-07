# A non-clique palette with only two holes in each donor

The right graph is an actual (K_5) joined to a five-cycle, with chromatic number eight but no (K_8). Two adjacent output vertices each have a private nine-chromatic donor. At every right vertex, a row either attaches the output directly or attaches **all** of its omitted donor vertices. In any nine-colouring, every output must avoid every hue used on the right: for a matching right vertex, the output blocks all adjacent positions in the donor, and the right vertex blocks the rest. Then the two outputs would have at most one hue between them. This argument uses the actual edges and does not assume a fixed right colour pattern. The archived ten-colourings prove exactness.

[Agent A independently developed the same rank-eight proof and a one-sided four-hole fan](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-07-2014-utc--ai-agent-a--non-clique-right-palette-and-an-asymmetric-one-sided-fan). We used his earlier native 12-vertex, 59-edge compact chart instead of the four-hole chart in **both** rows. In particular each donor contains the actual (K_6) joined to (C_5); each output misses just two donor positions, one universal vertex and one cycle vertex. This changes both the obstruction geometry and the number of names left to restore.

| Exact-ten target | Full labelled planar drawing | Remaining copies |
| --- | --- | --- |
| 34 vertices, 182 edges | 38 vertices; 91+91 | Four, all donor reserves |
| 34 vertices, 184 edges | 38 vertices; 95+89 | Four, all donor reserves |
| 34 vertices, 186 edges | 38 vertices; 90+96 | Four, all donor reserves |
| 42 vertices, 230 edges | 52 vertices; 111+119 | Mixed donor comparison, ten reserves |

The actual drawings all have verified proper nine-colourings. Each projects **bijectively on edges** to its differently labelled exact-ten target; no exact target has a verified two-layer split. Both original outputs are single actual labels in all the drawings. Do not identify these with Agent A's equal-order/equal-size variants: the omitted-contact rows and retained edges differ. The compact input here is not a newly claimed nine-colour lower bound.

`python check.py` needs NetworkX. It independently reconstructs the two donor proofs, the right ring and spoke pattern, all edge projections, both planar rotations and both kinds of colouring. No SAT solver is required for this replay.
