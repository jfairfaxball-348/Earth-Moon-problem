# The three comparisons now interact through both returns

A single transfer moves old donor edge (23,35) from page 0 to page 1 and opens a second aperture. Insert vertex 66 into those real faces. Its old donor neighbours are **1,5,10,12,26,33,35**; it also touches 59 and 63. The resulting **67/361 [180+181]** control has 29 units of Euler slack. The whole eight-vertex exterior is connected. Its verified ordinary nine-word and the exact-nine donor settle the unrestricted chromatic number at nine.

There is a proper colouring of the **66/352 parent** shown in the packet, hence in particular all three initial comparisons and the first link permit this input. Hold its donor word. The available palettes from the old 59 vertices alone are:

| Vertex | List |
|---|---|
| 62 | {3} |
| 65 | {2,3} |
| 59 | {0,2} |
| 63 | {1} |
| 66 | {0,1} |

Consequently 62 forces 65 to 2, which forces 59 to 0. Vertex 63 has hue 1, so 66 has no available hue. Both links are essential: removing **any one** of the four attachment edges (59,65), (62,65), (59,66), (63,66) restores a checked extension of this same donor word. This is not two independently triggered vetoes; the first return supplies the forced hue which only the second return makes contradictory.

The rejection also survives holding just eight exact **donor** classes (0–7), leaving the eight exterior vertices unpinned. The packet includes the trimmed DRAT proof and eight class-drop lifts. Check the actual transfer, both planar rotations, the forced lists, all deletion words, and generate the certificate input using:
```
python replay-three-linked.py active-linked-path.json three-linked-comparisons.json fibre.cnf
drat-trim fibre.cnf three-linked-class-proof.drat
```
No ten-colour witness is claimed. The worthwhile next comparison is whether the same physical chain can cover a different donor fibre, or whether its aperture can carry a second incompatible palette rule, not adding another independent receiver pair.
