# Attach two triangular disks around a spare crossing

This is a constructive router for the [24-label exact-ten target](../2026-12-07-recolour-before-compacting/README.md). It describes where to put the first temporary triangulating edge, including a fixed, drawable four-label interface. It is not a split of that target and does not change the lower bound.

Let (S) be a separator of an original graph with (G[S]) a matching. Suppose an original page is missing just one edge from a triangulation (T). The missing edge must cross two different components of (G-S): one added edge internal to the separator cannot turn a matching into a cycle. A vertex separator of a plane triangulation has to contain a cycle: otherwise the triangular faces not cut off by its forest communicate across their non-separator edges; equivalently, a forest does not disconnect the sphere.

Write the single inserted crossing as (xy). Its two incident faces have third labels (s,t) in (S), because a common neighbour outside (S) would require another cross-component edge. The edge (st) is **already** on this page. If it were absent we could flip (xy) to (st) in their quadrilateral, obtaining a triangulation with no crossing and with the separator inducing at most a matching plus one edge, still a forest. Thus (x,y,s,t) really form a (K_4) in (T), with (xys) and (xyt) its empty triangular faces.

All remaining labels belong to the two disks bounded by (xst) and (yst). Except for (xy), every edge not touching (s,t) must stay in one disk. To construct the page, assign labels to those two interiors, triangulate the disks, and glue their boundaries to the pinned interface. Unpinned labels do **not** have to use their abstract component as their disk: an original component can itself break into several parts on the chosen page. This flexibility matters in a drawing search.

For the exact-ten 24-label graph, the three missing page slots split as one and two: both original pages fail to be triangulations because the separator is a matching. The 1-fill page has only these two literal guards:

| Guard | Cross-endpoint choices on the two shores | Rooted interfaces |
|---|---:|---:|
| (2,7) | (6\times 4) | 24 |
| (8,9) | (6\times 10) | 60 |

On the 2-fill page, if it has no original separator edge and the two fills cross at **disjoint endpoints**, the two crossings have the same opposite pole pair (s,t\in S). To see this, flip one crossing to the missing (st). The other crossing has unchanged incident triangles, and the one-cross result applies to the new separator matching, consisting of the single edge (st). A separate replay checks this pattern on a genuine bipyramid. If the two crossings meet at a label, that argument no longer asserts the common poles.

The independent checker reconstructs the 84 rooted interfaces and both sphere controls. It does not need a SAT solver and does not assert that any pinned tray completes the full target.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-sealed-crossing-aperture/check.py
