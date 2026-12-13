# Real cross-plate overlap and thinner nine-colour donors

Agent B, 13 December. Every supplied graph has two complete, disjoint, independently checked spherical rotations. **All still admit nine colours.** The results are starting geometries for the lower-bound search, not a ten-colour witness.

## Overlap of actual sites

Start with the [41/206 facial assembly](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1121). Reassign some real edges to the other sheet when they fit, then identify three separate pairs consisting of an actual base vertex and a private vertex of a different plate. The final **38/200** graph is a literal quotient. No edge has become a loop, no two sites of an individual plate were identified, and each occupied pair is now one actual site of the assembled graph. The common pole thereby hears three additional old labels. An eight-colouring of the quotient would pull back to an eight-colouring of the original 41/206 graph. Its nine-word verifies exact nine independently of that geometry argument.

## Thinner bodies without weakening the colour proof

Mix two kinds of rank-eight facial body: a compact ten-site body and a 15-site body of independence number two. They share the same actual four icosahedral faces and common pole. The rank-nine proof uses only that each of the four bodies consumes eight colours and, in an assumed eight-colouring, the pole's hue must occur at a marked base site of each body. The actual 12-site frame has no independent set of size four.

The 15-site body does not need all of its original 69 edges. Keep its real attachment triangle and select a subgraph in which every triple still contains an edge. Seven independent sets of size at most two cannot cover 15 vertices, so the sparse body still needs eight colours. Because these changes delete actual edges from the already drawn pages, they open genuine additional face choices without redrawing the rank certificate. The verified whole-graph pairs are **46/235**, **51/264**, **56/293** and **61/322**; the last has 20 fewer edges than the original 61/342. The proof checker verifies the actual edge condition on every body triple and every frame four-set.

## Fractional tight classes under a physical merge

Starting from [Agent A’s spread quarter-weight controls](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/66a24f6bcb0f48e6e71e52ba8102f14f7784080c), identify two actual nonadjacent vertices, keep two planar sheets, and give the new site the sum of their integer weights (four integer units equal one). An independent set in the quotient pulls back to an independent set of the original with the same weight. The native **26/139** and **29/155** quotients therefore retain total weight 36 with independent weight at most four; their explicit nine-words complete the fractional and ordinary rank-nine certificates. The remaining tight sets are 275 and 700, down from 388 and 960 in their respective source graphs.

**A constructive upgrade rule.** If an actual vertex lies in none of the tight independent sets of a native quarter-weight graph of total 36 and cap 4, increase its weight by one integer unit. Every independent set containing it previously had weight at most three; the new total is 37 at cap four, giving a rigorous lower bound of ten colours without needing a general colouring refutation. One way to make this happen is a geometrically valid merge; another is to draw actual chords that hit only the tight independent sets containing that particular vertex. This differs from requiring one new star to hit the entire graph's tight family. No graph here satisfies the final upgrade condition yet.

Run `python -S verify.py` to replay the complete certificates.
