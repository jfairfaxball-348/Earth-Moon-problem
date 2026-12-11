# A forced leaf match and two exact-ten five-leaf lifts

The `HFF` chart adds two real leaf edges to the `HHH` centred palette ring. It is a verified 26-vertex, 117-edge, eight-chromatic biplanar graph. Its opposite sheets have 60 and 57 actual edges. In every ordinary eight-colouring the missing leaf pair (3,4) has the same colour. Each of the two five-clique rows must use one of the respective rail anchor hues. They exhaust both available slots, leaving the first row with only four anonymous palette hues because both of its rails use distinct anonymous colours. Its five leaves induce a five-clique minus one edge, and the endpoints of that edge are forced equal. The exact ordinary-nine relation still has 395 nonzero palette modes.

There are two distinct 24-vertex, 129-edge exact-ten targets. Neither is claimed biplanar.

- **Full apex.** Use five-clique leaves in all rows and omit the three unused centre sites. A common apex forces the old graph to fit in eight colours. In each row at least one of the two respective rail anchors must be used, but there are three rows and only two slots across the two rail triangles.
- **Three actual omissions.** Forbid the first anchor on every first rail, removing that rail's triangle. Omit one literal apex spoke per row and connect the three omitted leaves by a real triangle. Any row not taking the apex hue on its omitted leaf must use the second anchor on its second rail. Only one such slot is available, so at least two omitted leaves would need the apex hue, contradicting their triangle. The chromatic proof does not rely on total terminal coverage.

`python -S check.py` verifies the exact labelled geometry of the native control, its exact colour projection, and the incidence and upper words for both ten-colour targets. Their supplied partial layers are only starting drawings.

## Checked geometric status

The full apex is unresolved after a bounded unrestricted run. The three-omission graph is **not biplanar**, not just unplaceable in the supplied drawings. Its certificate validates 745 exact Kuratowski/contraction obstructions and 1,128 necessary clauses and independently verifies a regenerated DRAT refutation. This excludes the fixed labelled triangle construction, not all ways to distribute the same hue constraint.

With PySAT and NetworkX available, run `python verify_omissions_geometry.py SOLVER_TOOLS_DIRECTORY PATH_TO_DRAT_TRIM`. The ordinary colour-and-native-layout replay above uses no external libraries.
