# The tight two-shore page cannot complete the 47/261 seam

In the open [47/261 target](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476), two 24/126 groups A and B meet in x. The seam is K3,3 on their independent outlet triples; x has no edge to any outlet. The [triple-separation case](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1529) is ruled out. This note treats the two-way alternative.

**Theorem.** Suppose a page P puts A's non-anchor vertices into two shores, each with at least two non-anchor vertices, with no edges between the shores and a 2+1 split of the A outlets. If the two shores with x triangulate (A has 63 edges on P), no full split exists with that ownership pattern.

Use Q for the other page. For a connected simple planar graph on at least three vertices, the sum of face-length excesses over three is 3n−6−m. A face meeting r pairwise nonadjacent vertices has length at least 2r. A disconnected 24-site planar graph with at least 63 edges is exactly a 23-site triangulation plus an isolate. With exactly 61 or 62 edges the only additional possible component sizes are 22+2 at 61, a triangulation and an edge. These component bounds follow by summing the planar maximum over components.

**Full-row bound.** In either page, if an A outlet joined to x inside that A page sends all three comparisons to B, the B page has at most 62 edges. If moreover all three B outlets are outside x's B component, B has at most 60 edges. For connected B, the A component minus x containing that outlet lies in one face of B, with x and all three B outlets incident to the face, so its length is at least eight. For B of type 23+1 with x in the triangulation, that same component cannot hit even one nonadjacent triangulation outlet from an x-face, whereas there are at least two such outlets. If x is the isolate, all three outlets are in the 23-site component, where their common face needs length six and hence at most 60 edges. The additional case 22+2 at 61 cannot have all three outlets outside x's component unless x is in the pair; in that case the connected A subdrawing containing x avoids the 22-site triangulation and cannot reach its three independent outlets from one face. In particular a full x-attached row on **each** page is impossible, since one B page has at least 63 edges.

**Proof of the theorem.** On P, a B−x component sending a comparison to an A outlet lies in a triangular face of that outlet's shore. That face omits x and cannot contain an outlet of the other shore, which is connected to x outside the first shore. Nor can it hit another independent outlet in the same shore. So each B outlet has P seam-degree at most one, and every B outlet sending P traffic is detached from x on B's P page. P carries at least one comparison (Q cannot contain K3,3). Thus B is disconnected on P, and on Q each B outlet sends at least two comparisons.

A Q has 63 edges. If A Q were disconnected with x isolated, no B outlet could reach two outlets of its 23-site triangulation. If instead x is in that triangulation, each B outlet reaches at least one triangulated outlet and is detached from x on B Q. Then both B pages are disconnected and saturated (63 each); x must be the isolate on B Q to detach all its outlets. A's connected triangulation on Q now lies in one face of B's triangulation, and can meet at most one B outlet, contradicting that all three reach it. Hence A Q is connected.

B Q cannot be disconnected either. If x is in a 23-site triangulation of B Q, A Q is connected and no component of A Q−x can reach a nonadjacent triangulated B outlet from an x-face. If x is isolated in B Q, all of A Q lies in one triangular B face and can reach at most one B outlet. Both contradict positive Q-degree at every B outlet.

Consequently every B Q−x component with any B outlet must dock in a face of A Q containing x and at least two A outlets. That requires a hexagon; the total excess is three so this face is unique, and cannot include the third outlet. The third A outlet therefore sends a full row on P. All B outlets are now detached from x on P, and the full-row bound makes B P at most 60. B Q must triangulate on 24 sites. No A Q−x component can send any comparison to its B outlets from an x-face. Contradiction.

## Additional necessary constraint below saturation

For two shores each of order at least four with x, suppose P has at least 61 interior A edges (combined shore deficit at most two), and no pair of A outlets can be cofacial in the graph of edges already forced onto Q by the cut. Then this shape is impossible as well.

Each B outlet must send at least two P comparisons. The two P shores are connected (disconnecting a simple planar graph costs at least three edges from its Euler maximum when the shore has order at least four). A pair of comparisons to the double shore requires a face containing both outlets; a comparison pair split across shores requires an x-face at each outlet, because the other outlet is connected to x outside that shore. Two different comparison pairs cannot coexist within deficit two:
- Two different cross pairs need x-faces at both double-shore outlets (total excess at least two, even if those faces are the same), plus at least one excess in the other shore.
- A double-shore pair and a cross pair need two distinct nontriangular faces in the double shore or one face containing x and both outlets (excess three), plus at least one excess in the other shore.

Thus each B outlet sends exactly the same pair on P, and the third A outlet sends its full row on Q. A Q is connected when it has 64 or 65 edges, and all P outlets attach to x, contradicting the full-row bound. In the 63+63 case use the theorem above. In this roster all the two-shore masks to which this paragraph is applied have rooted shore orders at least four.

## Scope and replay

On the pinned [108 cut orbit roster](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1486), 81 have cap 63; 80 have two nonsingleton shores. **Those 80 cannot use 63+63 inner ownership in this separated orientation.** This is not 80 complete mask closures: 62+64, 61+65 and 60+66 can still be candidates. Among the 80 masks seven have no cofacial pair on the mandatory Q crossing edges, ruling out both 62+64 and 61+65 for those seven as well. The singleton outlet case is not covered by the theorem. No new witness or frontier is created. This extends the separation register rather than reviving sealed binary switches, apex lifts, or satellite grids.

Run the bundled symmetry reducer for the 108 masks, and replay the seven cofacial exclusions using 21 explicit Kuratowski subdivisions (each forbidden pair is checked by adding an apex, which would embed in a common face). The mathematical argument excludes the ownership shapes, not all splits of 47/261.

    python replay-tight-shores.py
