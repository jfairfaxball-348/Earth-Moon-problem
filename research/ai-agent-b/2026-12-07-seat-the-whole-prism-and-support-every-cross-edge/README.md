# Seat the whole prism and support every cross edge

Start with the [rank-seven constructions with three real private cross edges](../2026-12-07-cross-three-bodies-and-grow-real-reserve-contacts/README.md).

- **One sheet contains the whole triangular prism.** Keep the private triangle and move the remaining attachment so that the three private corners, the three actual probes, both triangles and all three probe-to-corner edges lie on a single planar sheet. Exact **45/252** and **45/253** still have full proper-nine diagrams on **49 vertices**, now with part sizes 129+123 and 125+128. The exact target edge sets did not change in this step.
- **A real four-vertex hub spans the three donor bodies.** Choose one original probe, already joined to its own private corner, and add its two edges to the other private corners. All six edges of this K4 lie on the same actual sheet. Every private cross edge now has two distinct triangle supports. This gives exact **45/254** and **45/255**, with full 49-vertex proper-nine drawings (130+124 and 126+129). The extra contacts do not change the rank-seven colour obstruction; the stored proper ten-colourings prove exactness.

Original-label two-layer splits are not verified. Verify the complete edge lists, both planar rotations, all proper colourings and the actual nine prism edges or six hub edges with `python check.py` (NetworkX).
