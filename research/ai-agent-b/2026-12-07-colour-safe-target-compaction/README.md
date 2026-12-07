# Compress the exact-ten target before attempting more geometric folds

Two target labels that have the same hue in the known proper ten-colouring can be identified without losing that upper bound. The lower bound also survives: a nine-colouring of the new target would pull back to the already exact-ten parent. When such labels have common neighbours, some actual edges now represent the same target edge. Keep one physical owner for each of those edges before retrying the real drawing. This changes the target itself rather than requiring the old full edge list.

| Exact-ten parent | New exact-ten target | Actual two-page lift |
|---|---:|---:|
| 28-label two-demand construction | 26 labels, 143 edges | 32 labels, pages 69 + 74 |
| 37-label overlapping shell ring | 36 labels, 192 edges | 42 labels, pages 97 + 95 |
| 43-label two-spare ring | 40 labels, 215 edges | 45 labels, pages 111 + 104 |
| 49-label nested construction | 46 labels, 261 edges | 57 labels, pages 123 + 138 |

The compact 26-label target retains minimum degree nine and has one edge below the combined planar caps. None of the new targets is certified biplanar. All actual lifts have full proper nine-colourings.

Run `python check.py` with NetworkX and python-sat installed. It replays each exact-ten parent, checks every shared-hue identification and resulting edge loss, and verifies the new literal pages and colourings.


**26-label follow-up:** [A direct separator proof closes this specific 143-edge image](../2026-12-07-cut-needs-two-crossings/README.md). Two redundant edges were then removed and a literal new crossing was drawn, yielding a 142-edge exact-ten target and a 31-label proper-nine physical lift. The new target is not certified biplanar.
