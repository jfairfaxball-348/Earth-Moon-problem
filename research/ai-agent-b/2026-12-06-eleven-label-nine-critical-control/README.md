# An eleven-label nine-vertex-critical biplanar control

Delete label 10 from the [12-label control](../2026-12-06-compact-nine-colour-control/README.md), then relabel its old label 11 to 10. The resulting graph is the complete join of the 5-cycle on labels 0–4 and the six-clique on labels 5–10. Its 50 edges inherit two disjoint planar pages; the restricted rotations are included.

At least three colours are needed on the cycle and six on the clique, and no colour can occur on both. Hence the graph needs nine colours. Deleting a cycle vertex leaves a path (two colours) joined to the six-clique; deleting a clique vertex leaves the cycle joined to a five-clique. Thus every vertex deletion admits eight colours. This is a small critical positive control at the existing lower bound nine, not a ten-colour witness. No novelty or global minimum claim is made.

Run `python check.py` here to verify both spherical rotations and the literal nine-colouring.
