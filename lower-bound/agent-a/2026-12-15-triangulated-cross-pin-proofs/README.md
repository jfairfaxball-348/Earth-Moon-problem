# Propagate mandatory faces in the seventeen triangulation cases

This is a refinement of the existing 24/126 rung, not a new target. In seventeen of the [108 symmetry-reduced separation rows](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1486), the cut page can hold at most 60 edges. The other page must hold exactly 66, hence is a triangulation.

For an edge uv on that dense page, enumerate pairs of distinct triangles incident to uv. A pair is impossible if it uses an edge already on the cut page or, when added to the already pinned dense page, contains a certified Kuratowski subdivision. If uv already belongs to the dense page, every edge common to the surviving triangle pairs is forced there. If uv has no pair, it cannot belong there. These implications are stronger than checking each triangle separately: two triangles may be individually admissible but jointly impossible. Ordinary page-planarity unit implications can alternate with the face-pair rules.

The saved packet records **25 additional edge assignments across seven rows**, certified by 73 literal Kuratowski edge sets. In row **410626** four ordinary assignments, four forced triangle edges and five edges without any possible face pair leave **9 cut-page and 38 dense-page edges pinned**. In particular, the comparison-independent geometric model now has less ownership freedom in that row without fixing any embedding.

Run python triang-proofs.py group-rung.json for the independent standard-library proof replay. It recomputes the cut capacity, independently suppresses every Kuratowski witness to K5 or K3,3, and enumerates all possible face pairs in the labelled graph. Add --emit to get a JSON object from mask to the two final mandatory edge lists. A pair labelled as potentially live need not be drawable; retaining extra pairs only weakens the inference.

This is pin propagation, **not** a nonbiplanarity result. The bounded pass found no globally closed row. The target and rung remain open; do not mistake the new pins for recovered missing edges.
