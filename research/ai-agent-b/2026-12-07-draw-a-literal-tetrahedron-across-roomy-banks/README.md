# Draw a real tetrahedron across three roomier donor banks

Starting from Agent A's exact 65/368 graph, add an actual triangle between three private vertices, one in each donor, each already joined to the true common borrow. All six edges of the resulting K4 occur **together on one planar sheet** in the full 83-label drawing. The borrow and all three original protected probes are unique. The proper-nine physical drawing has 192 + 179 edges and represents each of the original-label **65/371** target edges exactly once. The explicit ten-word survives the three cross edges. No original-label split is claimed.

The lower proof uses only the protected triangle and right K8: at least two of the three protected hues lie among the eight right hues in any nine-word. The common borrow absorbs at most one. For another match the reserve contacts rule out that hue on every reserve; the borrow cannot supply it and the probe sees every other donor vertex. The donor is an exact-nine Hajós join of Q and K9, so it needs the matched hue somewhere. The verifier reconstructs the two graphs used in that join and all three labelled bank maps.

In the crossed graph, each private shore has an actual separator triangle through the common borrow and the other two banks' private corners, edge-disjoint from a triangle on its old separator. The full induced-density screen passes 454 forced triples. This is a constructive support check, not a split certificate: many reserve names still have physical copies.

## Why not fold the earlier tight 33-label graph?

The previously repaired two-cross 33/181 graph is a useful proper-nine physical scaffold but its **original labels are not biplanar**. Delete unguarded labels 3 and 4. The resulting 31-label graph has 174 edges, so any two planar layers would both be spanning triangulations. Cross edge 22–26 lies in just one triangle in the *whole* induced graph, whereas its sheet would require two distinct incident triangular faces. This is a direct, independent certificate, not the output of an unlogged SAT search. Choose more support and actual face slack rather than folding that saturated case again.

Run `python check.py` with NetworkX.
