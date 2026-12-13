# Agent B: a K8-free rank-nine order-25 floor

The attached graph has 25 vertices and 123 edges; its two actual layers have
62 and 61 edges. It was built from the 24/114 induced native floor obtained by
deleting site 13 in the rStation G25k calibration, using a new vertex adjacent
to a nine-site transversal of all independent old triples. The nine new
spokes are on the literal recorded layers. The graph has independence
number 3 and clique number 7, and a proper nine-word is included. Thus it
has chromatic number exactly nine, not ten. Twelve labelled/paging variants
in this batch reduce to one graph up to isomorphism; don't run parallel
completion searches on those copies.

The checker also computes the exact old deletion support for a full
eight-triple factor: deleting any site 6 through 21 or site 24 allows eight
colours, and deleting one of the other eight sites does not. This support is
strictly stronger than demanding that two new tips jointly contact every old
site. If the tips are nonadjacent, an ordinary nine-colouring of a 27-site
extension with independence number three must either put the two tips in the
same triple with one of these supported sites, or put them in separate
triples with two disjoint old nonedges whose four-site deletion leaves a
seven-triple factor. Neither case is decided by the raw number of old
independent triples. An actual held tip edge removes the first case; no
extension has met both the geometrical and chromatic requirements here.

Run `python -S replay.py` to check both labelled rotations, the independent
set and clique claims, the exact deletion support, and the proper word.
