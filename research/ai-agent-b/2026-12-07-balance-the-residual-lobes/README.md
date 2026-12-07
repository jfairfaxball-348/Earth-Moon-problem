# Balance the residuals across every Hajós lobe

The proposed **64/367** residual-transversal graph is nonbiplanar. In its central donor, restrict to the second Hajós lobe **10–20** and the common vertex **63**. This 12-vertex subgraph has **58** edges. Each page can hold at most 30, so each must hold at least 28. A disconnected planar graph on 12 vertices has at most 27 edges. Therefore 63 and central residual **13** are joined by a path on **both** restricted pages.

In the third donor, labels **42,44,45,47,48,49,50,51** form K8. Vertex 63 sees all of them except 42, which is connected to 13. Keep only this clique, its seven spokes and the path from 63 through 13 to 42 on the page carrying 13–42. Contract the internal path vertices, isolated on the other page after deleting the other edges. This gives K9, contrary to [Tutte’s nonbiplanarity theorem](https://doi.org/10.4153/CMB-1963-026-x). No assignment of the other edges can rescue the fixed 64-label graph.

## Constructive repair: three leaves instead of two

Use four copies of the known exact-nine 21/99 donor. Give each lobe **three residuals**, excluding the shared hinge, so its 12-vertex subgraph with the common vertex has 57 edges rather than 58 or 59. Split the centre donor's six residuals into three pairs. Join each pair to all six residuals of a different leaf donor. A nine-colouring would have to place the common vertex's hue at a central residual, which blocks that hue throughout the corresponding leaf's residual set. Thus the new graph needs at least ten; the labelled upper word proves exact ten. The **85/492** target passes the exact induced Euler test and has no K9. The planar split is open.

For the centre of a possible drawing, each residual must be disconnected from the common vertex on at least one page, or its leaf recovers the forbidden cone. In a 12/57 lobe, any disconnected page must have exactly one isolated vertex and 27 edges, while the other page is triangulated. Since three residuals need the disconnection, the isolated vertex must be the common vertex. The common hinge spoke places the two lobes' spoke-bearing sides on the same page. Construct the two charts there first; use the other page as the first option for the three cross-contact groups.

    python audit.py three-leaf-85-492.json
