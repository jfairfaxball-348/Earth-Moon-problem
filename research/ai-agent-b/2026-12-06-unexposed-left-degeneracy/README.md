# The 19-label terminal piece does not force equality under 2-degenerate growth

Keep the induced 19-vertex, 95-edge side of the labelled order-38 root cut at vertices 7 and 8. Add new labels on arbitrary two planar pages, allowing arbitrary old re-embeddings and edge transfers. **No virtual terminal edge or cofacial exposure is assumed.** Keep all 95 old edges. If there are at most three new labels, or if the new-induced graph is 2-degenerate with no size bound, a proper nine-colouring exists with the two terminals different.

## Reduction

Let r be the number of new labels and t the number of edges among them. The two planar edge bounds give at most 7+6r edges meeting new labels, and hence total new degree at most 7+6r+t. Peel any new degree at most eight and restore that vertex last. For a 2-degenerate block with r≥5, t≤2r−3 gives a total below 9r. At r=4 the only unpeeled 2-degenerate case has t=5, all four total degrees exactly nine, and a new diamond (K4 minus one edge). Any terminal-different old palette leaves lists at least the new degrees: three colours on each degree-three vertex and two on each degree-two vertex. There are at least three distinct unordered two-colour choices for the adjacent degree-three pair, since each of their lists has at least three colours; only the two degree-two lists can forbid a pair. The two nonadjacent degree-two vertices then extend independently.

## Cases with at most three new labels

- **One.** At most 13 old contacts. The literal palette cover checks every one of the 27,132 size-13 supports; each smaller support is contained in one of them.
- **Two.** If both survive peeling, the independent pair has old support sizes dominated by (9,10); an adjacent pair is dominated by (8,10) or (9,9). No geometry assumptions on the supports are needed. A solver-free replay verifies simultaneous available colours under the 39 literal terminal-different old palettes. It covers 8,533,694,884 independent, 6,982,113,996 adjacent (8,10), and 4,266,893,631 unordered adjacent (9,9) maximal profiles, by bitset and cardinality pruning rather than materializing the products.
- **Three.** The only unpeeled cases are a path or triangle. On the path all total degrees are exactly nine, with old contact sizes (8,7,8). Choose a palette that repeats an old colour on the first leaf's eight contacts; it has at least two choices, the other leaf at least one, and the centre at least two, so colour the other leaf, centre, and first leaf in that order. On the triangle the old support sizes are (7,7,7) or (7,7,8). Each list is nonempty, and two vertices cannot both have singleton lists. A failure of the three-list matching thus requires all three supports to see a common set of seven colours in every palette. Literal colour signatures reduce this to a small support check; any such profile shares an old K6 and therefore creates a K9 with the three new vertices. The final exclusion uses the classical thickness-three theorem for K9, not a two-page Euler count. It is the same imported result used in the project's [S025 certificate record](../../../validation/S025/C5_CERTIFICATES.json).

The result concerns the left piece and does not settle arbitrary non-2-degenerate growth. It is independent of the earlier exposed-terminal bounds.

    g++ -O3 -std=c++20 check_pairs.cpp -o /tmp/check_pairs_left
    python check.py evidence.json ../2026-12-06-all-drawing-single-stars38/full.json.gz --pair-checker /tmp/check_pairs_left
