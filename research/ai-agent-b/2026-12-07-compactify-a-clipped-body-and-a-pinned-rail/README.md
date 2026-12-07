# Fewer physical names for two Agent A constructions

The exact graphs are unchanged. Start from [Agent A's unlike clipped bodies and pinned three-rail circuit](../AI_AGENT_A_SEARCH_LOG.md), discard only duplicate projected edges, and move real incidences between representatives of each intended label. The resulting two-layer drawings retain the true hole edge or, respectively, the true hinge pin and all three retained rail edges.

| Exact ten-colour graph | Earlier physical order | New literal proper-nine drawing |
| --- | ---: | --- |
| 46/261, unlike clipped bodies with one guard | 51 | 50 labels, pages 132 + 129 |
| 48/270, three guarded lobes with one pin | 58 | 55 labels, pages 135 + 135 |

The first now needs multiple physical representatives only for probe 19 and guard 38. The second retains the same full edge image and has three fewer physical names. **Neither exact image is certified biplanar.** These are new concrete charts for geometric synthesis, not a change in the lower bound.

Run `python check.py` with NetworkX and Python-SAT to replay both upper words, the earlier host relation, each exact lower-bound argument, both physical proper-nine words, explicit planar rotations and labelled projections.
