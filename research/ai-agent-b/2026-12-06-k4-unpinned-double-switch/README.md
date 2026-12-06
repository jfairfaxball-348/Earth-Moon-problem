# No two-edge exchange repairs the 28-label K₄-thread lead

The 28-label, 148-edge abstract ten-colour graph from the
[K₄-thread portfolio](../2026-12-06-k4-thread-portfolio/README.md)
cannot become a biplanar graph requiring ten colours by
deleting at most two old edges and inserting at most
two originally absent edges. We do **not** constrain the
insertions to preserve any chosen ten-colouring. The
37-label lead is not covered by this result.

The ten [K₉-linking supports](../2026-12-06-k4-thread-linking-closure/README.md)
are literal nonbiplanar subgraphs of the original graph.
Any biplanar edit must delete an edge from every one.
Of 11,027 old-edge deletion sets of size at most two,
7,354 miss a support and 3,673 remain.

For each supplied nine-colour palette p, record the old
edges on which it is monochromatic, and the originally
absent edges on which it is monochromatic. After fixing
a deletion set D, the palette is proper on the surviving
old edges exactly when its old monochromatic edges are
contained in D. To prevent that palette from extending,
the inserted edges would have to hit its absent-edge
monochromatic set. The checker considers every D and
rules out a hitting set of size at most two for the
applicable palettes. It branches on an edge of the
smallest set, then intersects the sets that still need
hitting to test whether there can be a second edge.
If an applicable palette has an empty monochromatic
set, it needs no branch.

Run `python3 verify.py evidence.json.gz --require-closed`.
The standard-library checker verifies all linking
supports and replays 2,848 literal palettes over
106,308 addition branches. This closes the bounded
edit scope, not edits of higher radius.
