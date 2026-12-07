# Cover every minimal choice of three overlapping positive clauses

The [physical path of NANDs](../2026-12-06-path-of-three-nands/README.md) supplies three overlapping positive requirements when an isolated positive tile is attached at each of its four flags. There are now four blocks of two outgoing flags. A proper nine-colouring must activate a choice in each of the block unions (0 or 2), (1 or 3), and (0 or 3).

Consequently every permitted eight-bit word contains one of just **twelve** minimal pairs of active flags: four from each of the block pairs (0,1), (0,3), and (2,3). Add one binary NAND tile to each of those twelve pairs in the abstract. The quotient can't be coloured in nine colours, and its explicit ten-colouring is checked. This gives a **142-vertex, 762-edge** target from a positive competition problem, rather than requiring every corner of a bit cube.

The bundle contains a real **169-vertex** lift with both planar pages, a literal nine-colouring, and an edge-for-edge map onto the target. It is built by starting with the separate planar components and performing verified partial label folds. There are still 27 excess flag-label copies. The exact-ten quotient is **not** claimed biplanar.

    python -m pip install networkx
    python check.py
