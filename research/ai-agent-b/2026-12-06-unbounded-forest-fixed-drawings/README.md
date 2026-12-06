# One nine-palette for unbounded forest growth in 163 fixed drawings

Fix the labelled 38-vertex, 193-edge root and any one of the 163 paired old rotations in the [face atlas](../2026-12-06-exact-two-face-stars/README.md). No old edges or page memberships change within the chosen drawing. Add any number of labels. Each new label may use an arbitrary subset of the old vertices along a single old face in each page, with no requirement that different labels select the same faces. Non-simple face walks are included: take the set of all old labels along that face.

**A single explicit old nine-colouring, shared by all 163 drawings, extends to every such graph whose new induced graph is a forest.** More generally it extends when the new induced graph is 2-choosable, for example when each component is a tree or is unicyclic with an even cycle. This is a sufficient condition on the supports; simultaneous geometric realizability is not needed for the colouring claim or asserted by it.

The palette and checker verify that the union of the label sets of *any* two old faces, one per page, uses at most seven colours. Thus every new vertex has an inherited list of at least two colours for any allowed old contacts. Colour a forest from its roots outward, avoiding the colour on the parent. For an even cycle, reduce to two-element lists: if they are all identical, alternate the two colours; otherwise start with a colour absent from the previous vertex's list and go around the cycle in the other direction, colouring greedily. Attach any trees outward afterwards.

This is not a closure for arbitrary re-embeddings of the old pages, old-edge edits, all bipartite new induced graphs, or odd cycles. It goes beyond the two-vertex face atlas and the one-disk-per-page bound: face choices here may vary for every vertex, with no cap on the number of new vertices.

The previous atlas checker validates the 163 sphere rotations and their old edges. This standalone checker independently validates the literal palette on every old edge and the two-list bound across every pair of full face label sets, without a search solver.

    python check.py palette.json ../2026-12-06-exact-two-face-stars/certificate.json.gz
