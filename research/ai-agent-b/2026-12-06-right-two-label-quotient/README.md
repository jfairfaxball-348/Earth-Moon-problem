# Both exposed pages: two new labels cannot force the right terminals apart

Keep all edges of the old 21-vertex, 98-edge right piece of the order-38 graph, with original terminals 7 and 8. Add at most two arbitrary new labels and edges incident to them. Suppose the augmented piece has some two-page planar split in which the terminal pair is cofacial on **both** pages. Then it has a proper nine-colouring with **equal** terminal colours. There is no restriction to the saved rotations of either page.

Add a virtual terminal edge to each page and contract it on that page. Remove loops and duplicate edges, taking only one copy of a repeated edge across the two pages. The resulting simple quotient is biplanar. Its old induced graph has 20 vertices and still 98 edges: the original terminals are nonadjacent and have no common old neighbour. A quotient colouring pulls back to one with equal terminal colours. The quotient palette archive contains a literal old colouring isolating each old vertex. If there is one new vertex, biplanarity at order 21 allows at most 114 edges, so it misses an old vertex and can use that singleton colour. With two new labels, peel any new vertex of degree at most eight and use the preceding case.

It remains to consider a 22-vertex quotient with each new degree at least nine. Up to 22 added edges can be placed arbitrarily among the 41 available edge positions (40 old-to-new contacts and the one new edge). The refutation uses these rules:

1. Impose the two new minimum degrees, the bound of 22 added edges, and the absence of K9. Old cliques with seven or eight vertices are explicitly checked against the new labels.
2. For each of 69 independently verified old nine-colourings and each of the 81 ordered assignments to the two new labels, a non-nine-colourable quotient must contain a blocking edge. Each clause lists exactly the eligible blockers, including the edge between the new labels when their assigned colours coincide.
3. Six labelled graphs of order 22 and size 120 are excluded by [the saturated and one-deficit core boundary theorem](../2026-12-06-near-saturated-boundary-budget/README.md). Four use a saturated induced subgraph, two use one with deficit one. The replay recomputes each boundary and corner maximum from the graph. Exclude all supergraphs of each verified obstruction, in both orders of the two new labels.

The resulting formula is UNSAT, with an independently checked DRAT proof. The replay uses plain palette-blocking clauses, not the auxiliary availability variables used to find the atlas.

The single-page exposure case with two new labels is **not** covered. Nor does the argument establish a colouring with *different* terminal colours. The [one-new-label result](../2026-12-06-right-terminal-one-exposure/README.md) already covers both terminal relations with a single exposed page.

## Replay

Run `python check.py /path/to/drat-trim`; `python-sat` is required. The optional `--save` flag retains the regenerated CNF and proof. The original right-piece data comes from the existing exposed-terminal evidence; the graph and all palettes are included locally for replay.
