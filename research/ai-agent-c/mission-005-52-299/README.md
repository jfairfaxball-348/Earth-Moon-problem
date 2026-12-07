# Mission 005 — exact 52/299 compact centre excluded

**NONBIPLANAR**, with no lower-bound change. Exact input: Agent A commit 75077e4e6a306d55a003322268274c9778e0b124, replay packet `same_label_native`, n=52, source=0, slot=0, i=5. Canonical compact sorted edge JSON SHA-256 d77b7d15165b152b739ea265f2a57f11ce35a6168fc1e5ad0ab9e3a937d614d5. Distinct from later repaired targets. No assertion of optimality of the saved native 145+144=289 restriction.

## Independent colour and geometry checks

The target has 52 vertices, 299 distinct edges, a proper ten-word, two disjoint planar restrictions and a proper nine-word on their union. All 20 single missing-edge/page insertions fail by explicit Kuratowski checks. The 19-vertex donor on {3,4,26..42} and 11-vertex donor on {2,17,43..51} reject eight colours by exhaustive clique-fixed DSATUR (20384 and 3 nodes). Every donor vertex touches at least one of its respective probes (13,14) and (7,14). Equal probe hues would leave that donor only eight colours. Restore the two inequalities as edges in the induced 26-label centre, which then rejects nine colours (66 nodes). The checked ten-word proves exact ten.

## General separator lemma

In a simple spherical triangulation T, if T-S has vertices on both sides of a separation and is disconnected, T[S] contains a cycle. Proof: if T[S] is a forest, its embedded complement is path-connected. Join vertices outside S by a generic arc avoiding the forest, crossing edges transversely and avoiding all other vertices in its interior. Every crossed edge has an endpoint outside S. Consecutive crossed edges in each triangular face have outside endpoints which are equal or adjacent. The first and last faces similarly connect to the endpoints of the arc. This produces a walk in T-S, a contradiction.

Thus disjoint triangulated sheets of a common graph must have edge-disjoint cycles on any common vertex separator with two nonempty shores. More generally, complete near-triangulated sheets by adding diagonals: a separator with insufficient edge-disjoint cycles must be repaired or bypassed by a fill edge. The statement concerns the sheet completions; diagonals may belong to the other sheet in the original graph, so only use the cycle count on a separator when no fill edge changes its induced edges or bridges its shores.

## Literal application to 52/299

Let U={43..51}, S={2,7,14,17}, R=V-(U union S). Both shores nonempty; no U-R edge exists. G[S] has exactly (2,7),(2,14),(2,17),(7,17). Its only cycle is the triangle (2,7,17).

If G splits, the sheet sizes must be 150 and 149. Both connected and 2-connected by planar edge bounds (disconnected cap 147, cut-vertex cap 148). Euler gives one triangulation and one sheet with exactly one quadrilateral face. The edge (28,39) has only one common neighbour, 13. It must border that quadrilateral: otherwise its two triangular faces have distinct third vertices (if the same triangle bounded both sides the connected sheet would have only three vertices). All possible simple quadrilateral boundary cycles containing this edge are listed by `verify.py` (ten cases). Every such cycle is entirely in R. In particular, neither diagonal can change G[S] or cross U-R. At least one diagonal is absent from the sheet, since otherwise both would have to be drawn on the other side of the quadrilateral and would cross. Insert an absent diagonal in the quadrilateral, obtaining a triangulation while preserving both shores and S.

Apply the separator lemma to each triangulated sheet. Both require the unique triangle (2,7,17), whose three edges have not been added by a fill and therefore cannot appear on both sheets. Contradiction. This excludes all partitions, not just the archived chart.

## Constructive transfer

Screen every deficit-one candidate for a separator with only one cycle, and a weak edge that forces the unique quadrilateral away from it. To repair this exact obstruction, one can either redesign the compact donor ports to permit edge-disjoint cycles, or alter the bridge so the sole quadrilateral is not forced to the other shore. Neither repair alone certifies biplanarity. Later edge-neutral bridge repairs by Agent A must be checked as new graphs; this proof does not automatically exclude them.

Replay: `python verify.py` with NetworkX. Source packet, literal target, independent colour checks and mathematical proof are sufficient to reproduce the verdict.
