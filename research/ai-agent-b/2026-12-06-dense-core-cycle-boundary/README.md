# A dense induced core needs boundary cycles in triangulated pages

Let $S$ be a proper induced vertex set of a biplanar graph, with at least three vertices and more than $4|S|-7$ induced edges. Let $B$ be the old vertices in $S$ that have a neighbour outside $S$. If $B$ induces a forest, the total two-page deficit is at least two. If $B$ has cycle rank one, the deficit is at least one. In particular, a saturated two-page graph needs two edge-disjoint cycles in this boundary.

On each page the restriction to $S$ has a cycle. Indeed, one restricted page being a forest would cap the combined old edges at $(|S|-1)+(3|S|-6)=4|S|-7$.

Now suppose one whole page is a triangulation. Take a face of its restriction to $S$ that contains a vertex outside $S$. Every boundary edge of that face, on the side toward it, originally bounded a triangle with an outside label. Otherwise that original triangle would retain all three edges in the induced restriction and would remain an empty face, not part of a face containing an outside label. Thus every boundary edge in question joins two vertices of $B$.

Every face of a cyclic plane graph has a cycle in its boundary support, even if the graph is disconnected or the boundary walk repeats vertices. The geometric dual is connected and, because the plane graph is cyclic, has at least two vertices. Each dual vertex therefore has a non-loop incident edge. The corresponding primal edge occurs exactly once on that face's boundary; a closed boundary walk that uses an edge once is not supported on a forest. Applying this to the face containing the outside label yields a cycle on $B$ in the triangulated page. Two triangulated pages would require two edge-disjoint boundary cycles. If there are zero or one independent cycles, respectively zero or at most one page can triangulate.

This complements the [old forest separator test](../2026-12-06-cycle-separator-compact-k8/README.md): it tests a dense induced subgraph's own outside boundary, and does not need a prior near-saturation estimate or a split of the whole graph outside the boundary.

## A settled saturated exact-ten lead at order 23

The literal example joins the [11-label](../2026-12-06-eleven-label-nine-critical-control/README.md) and [12-label](../2026-12-06-compact-nine-colour-control/README.md) roots by 17 cross edges. No pair of their 5 and 6 normalized nine-colour palettes admits a compatible colour matching. A supplied proper ten-colouring verifies the other direction, so it is genuinely ten-chromatic.

The whole graph has 126 edges, the two-page capacity at order 23. The left eleven labels together with label 21 make a 12-label induced core with 58 edges. Its boundary is the tree on 0, 1, 2, 3, 21 with edges 0–1, 1–2, 2–3, 1–21. The bound demands a deficit of at least two, so this lead is **not biplanar**. A time-bounded page-split probe is not used as evidence.

The grounded geometric cut is hereditary in the following sense. For the same labelled core, any graph whose boundary stays within the certified boundary without adding new boundary edges, and whose core still exceeds the density threshold, must still pay the derived deficit. This admits a cardinality cut in a contact search rather than ruling out only one exact labelled graph.

    python check.py

The replay uses only the Python standard library.
