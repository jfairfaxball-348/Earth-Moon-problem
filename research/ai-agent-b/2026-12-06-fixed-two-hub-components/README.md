# Fixed-drawing two-hub and three-by-three bipartite components

Keep all 193 old edges of the labelled order-38 root and one of the 163 fixed paired rotations. The [same old palette as for unicyclic growth](../2026-12-06-all-fixed-unicyclic/README.md) extends across any new component K(2,m), even with trees attached. Arbitrarily many such components can be mixed with tree and unicyclic components, sharing one old palette. This is not a theorem for all bipartite new graphs, old re-embedding, or other roots.

## A failed colouring must contain a small list rectangle

Each new vertex has at least two choices. If the two hubs have a common available colour, assign it to both; every leaf avoids just that one colour. Otherwise their lists A and B are disjoint. To rule out each pair of choices (a,b) in A × B, a different leaf must have exact list {a,b}. Keep one such leaf per pair and discard the other new labels for the obstruction test. There are r = |A||B| retained leaves, at least seven old contacts at each, and at least 9−|A| and 9−|B| at the hubs. Including the 2r new edges, the added edges exceed the two-page Euler capacity increase by at least 3r+6−|A|−|B|. The old pair has only 23 excess units. With both list sizes at least two and disjoint, only (2,2) and (2,3), up to swap, survive this inequality. The two occupancy thresholds for a blocked colouring are 14 and 19.

Two leaves in the same new component on both pages must occupy the same pair of old faces. Those two boundaries have at most seven colours between them, so two exact two-lists there must be identical. This is impossible for the selected leaves. In every remaining page pattern the finite replay tests all possible list rectangles and compatible old face masks, using physical old face excesses and counting a face at most once. The larger (2,3) case already closes on component and empty-face mass alone.

On the 163 drawings this gives 3,586 checked K(2,4) drawing × page-pattern scopes and 8,150 K(2,6) scopes. The checker independently constructs the page components, potential two-colour rectangles and exact mask assignments. No unresolved scope remains.

    python search.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json ../2026-12-06-all-fixed-unicyclic/palettes.json --out /tmp/two-hub-occupancy.json
    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json ../2026-12-06-all-fixed-unicyclic/palettes.json receipt.json.gz

## The same palette also extends K(3,3) components

First, K(2,3) with lists of size at least two always extends: if its two hubs share a colour, use it twice. Otherwise they have at least four pairs of choices, and three leaves can forbid at most three of those pairs.

A blocked two-list assignment on K(3,3) therefore has three distinct lists per side and the same colour support on both sides. Indeed a colour present only on one side can be assigned to all vertices there containing it, leaving at most K(2,3) with untouched lists. A blocked assignment with a list of size at least three is also impossible: restrict the other five lists to two arbitrarily. Every two-element choice for the long list would still be blocked, so its colours must all belong to the union of the other two lists on its side (otherwise the two-side support equality changes between two choices). Any three colours inside the union of two pairs contain one full pair. Selecting that pair duplicates a list and leaves a K(2,3) test. Thus all six lists are exactly two, requiring 42 old contacts. Together with nine new edges, these consume 15 old face-excess units.

The two-list classification gives three types up to relabelling and swapping parts, on three, four, and five colours. The separate geometry replay checks all **83,130** labelled nonmonochromatic drawing × page assignments without relying on the classification table. A pair of monochromatic assignments on each drawing is impossible by single-page nonplanarity of K(3,3). Distinct lists within a side cannot share both page components (72,372 scopes); insufficient physical occupied-face excess excludes another 10,749. The nine residual labelled assignments in drawing 146 are checked by direct old-face assignments against every possible blocked list triple pair. None pass. Arbitrary tree branches can then be restored, and these components can be mixed with the earlier families under the same literal palette.

    python k33_classify.py --out /tmp/k33-templates.json
    python k33_check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json ../2026-12-06-all-fixed-unicyclic/palettes.json
