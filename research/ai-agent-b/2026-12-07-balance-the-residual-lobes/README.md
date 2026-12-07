# Balance the residuals across every Hajós lobe

> **7 December correction:** The exact 127/736 target is nonbiplanar by the [private-leaf cone reduction](../2026-12-07-private-leaf-cone-reduction/README.md). Its exact-ten proof and the local 56-edge count remain valid. Use the explicitly shared-hinge replacement, not further splitting of 127/736.

The proposed **64/367** residual-transversal graph is nonbiplanar. In its central donor, restrict to the second Hajós lobe **10–20** and the common vertex **63**. This 12-vertex subgraph has **58** edges. Each page can hold at most 30, so each must hold at least 28. A disconnected planar graph on 12 vertices has at most 27 edges. Therefore 63 and central residual **13** are joined by a path on **both** restricted pages.

In the third donor, labels **42,44,45,47,48,49,50,51** form K8. Vertex 63 sees all of them except 42, which is connected to 13. Keep only this clique, its seven spokes and the path from 63 through 13 to 42 on the page carrying 13–42. Contract the internal path vertices, isolated on the other page after deleting the other edges. This gives K9, contrary to [Tutte’s nonbiplanarity theorem](https://doi.org/10.4153/CMB-1963-026-x). No assignment of the other edges can rescue the fixed 64-label graph.

## Why stopping at three residuals per lobe is not enough

Four donors and three leaf groups give a labelled exact-ten **85/492** control, with three residuals per lobe. Every central residual must be disconnected from the common vertex on at least one page, or its leaf recovers the forbidden cone. In a 12/57 lobe any disconnected page has exactly one isolated vertex and a triangulation on the other eleven; the opposite page is also a triangulation. To disconnect three residuals, the isolated vertex must be the common vertex. Its edge to the shared hinge puts both lobes’ spoke-bearing sides on the same page.

The Hajós bridge **9–18** cannot sit on either side. On the no-spoke side, two triangulations share only hinge 10. A cross edge requires both endpoints to share a face with the hinge in their respective triangulations. Neither 9 nor 18 is adjacent to 10. On the spoke side the two triangulations share the hinge–common-vertex edge. A cross edge must join the opposite corners of the incident triangles, so again both corners must be adjacent to hinge 10. The **85/492** exact target is closed as well.

## Constructive repair: five leaves and slack in both lobes

Use six copies of the same exact-nine donor. Give each lobe **four residuals**, excluding the shared hinge, so that each 12-vertex block with the common vertex has **56** edges. Partition the central eight residuals into five nonempty groups of sizes 2,2,2,1,1; join each group to all eight residuals of a different leaf. In a nine-colouring the common hue must occur at a central residual and hence is blocked in that residual’s leaf. This proves the lower bound; the labelled ten-word establishes exact ten for **127/736**. The full graph has fourteen edges of global slack and passes all induced Euler bounds. The planar split is open. The first geometry task is to open one non-triangular hinge face on the same page in each half of a 22-label donor, then use that face to join 9 to 18. This is the aperture unavailable in the 57-edge controls.

    python audit.py three-leaf-85-492.json five-leaf-127-736.json
