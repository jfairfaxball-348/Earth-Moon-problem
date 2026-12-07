# Peel the exterior of the compact terminal frames

The [33/180 shared terminal](../2026-12-07-use-real-terminal-rims/README.md) now has a **36-label (93+87)** proper-nine drawing, down from 37. The exchange glues two pairs of physical representatives and gives one role a new copy. The three quotient labels still duplicated are **13, 24 and 25**.

The same five exterior labels **28 through 32** can be peeled from both the exact **33/180** and **33/183** graphs, one at a time at degree at most eight. Any proper nine-colouring of the remainder would extend in reverse order, and the parent's explicit ten-word restricts, so both peeled targets are still exactly ten. These are not the earlier 28/150 Ore target: the new 28/150 is not isomorphic to it, and the 28/149 is a one-edge subgraph of the new 28/150 on the same labels.

| Source exact target | New exact target | Actual proper-nine drawing |
|---|---|---|
| 33/180 | 28/150 | [31 labels, 76+74](literal-31-150.json) |
| 33/183 | 28/149 | [31 labels, 75+74](literal-31-149.json) |

The source of the new 28/149 lower proof is the 33/183 graph, but its better physical drawing comes from deleting one edge of the new 31/150 lift. The two halves are checked separately. The remaining three pairs of copies are real geometric work: neither 28-label target yet has a full planar split.

Run `python audit.py literal-36-180.json literal-31-149.json literal-31-150.json` (NetworkX). The replay verifies the parent palette constructions, loopless quotients, degree-eight peel order, exact image of each pair of planar pages, and the explicit colourings.
