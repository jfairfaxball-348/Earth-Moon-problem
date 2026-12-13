# Native spare-palette squares and unique-matching banks

These are small rank-eight pieces with complete planar-layer receipts. They constrain named palettes in ordinary nine-colourings without requiring a fixed universal six-clique. They are components, not ten-colour witnesses.

## A four-bank switch

Take a common k-clique and four privately disjoint clique blocks of sizes a,b,a,b, with k+a+b=8. Join consecutive blocks in a cycle and join every block to the common clique. The four actual eight-banks are the common group plus consecutive block pairs. Verified native versions have 11/50 and 13/61 graphs with alternating overlaps 6/7 and 4/7 respectively.

In an ordinary nine-colouring the two opposite a-blocks together use at least a hues, and the two opposite b-blocks together at least b. Those two joint palettes are disjoint, and they have at most a+b+1 colours available outside the k anchors. Therefore **at most one opposite pair can change its palette**. If neither does, all four bank spares agree. If one switches, exactly two adjacent banks use one spare and the other two the other spare. These are the only three partitions, and simple changes of one hue in the supplied eight-word attain all three. In particular equal opposite spares force all four spares equal.

## Two banks with a unique full equality matching

The two actual eight-cliques share five guards, leaving three private sites on each side. Across those private triples, the nonedges form the diagonal matching plus selected edges in one triangular direction. If the bank spares coincide, the private triples use the same three distinct hues, so actual equality classes must give a perfect matching in the cross-nonedge graph. The unique matching is exactly the diagonal. When spares differ there are exactly two real cross equalities. Native 11/49, 11/50 and 11/51 drawings and both spare modes replay.

A direct missing diagonal is **not** a viable next comparison: deleting it from the unique perfect matching reduces the bipartite matching number, so by König's theorem the actual augmented graph contains a K₉. A successful control must change the architecture or supply the inequality with genuine overlapping sites, not just restore that edge. Fixed-ownership wire and NAND docking trials are not a family exclusion.

Run python -S verify.py. This checks the entire actual edge sets and both spherical layers, the ranks, unique matching, and the colour receipts; the exact mode exclusions are the elementary palette arguments above.
