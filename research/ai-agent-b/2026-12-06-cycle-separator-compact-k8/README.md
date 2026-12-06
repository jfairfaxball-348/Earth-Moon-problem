# A forest separator costs planar capacity

Let $G$ be a biplanar graph, and let $S$ separate two nonempty vertex sets with no edges between them outside $S$. If $G[S]$ is a forest, the total two-page Euler deficit is at least two. If it has at most one independent cycle, the total deficit is at least one. These are necessary conditions for an arbitrary page split, not only for a fixed embedding.

Indeed, if a page is a triangulation then the graph on its vertices outside $S$ is connected whenever that page induces a forest on $S$. Draw a path between the two vertices on the sphere, avoiding the embedded forest (the complement of a finite embedded forest is path-connected). In general position it runs through triangular faces and crosses edges transversely. Every crossed edge has an endpoint outside $S$. Chosen endpoints of consecutive crossed edges lie in the same triangular face and hence coincide or are adjacent. Together with the two original endpoints this gives a walk in the page after deleting $S$. Thus every triangulated page with a separator must contain a cycle on $S$. Two such pages require edge-disjoint cycles, impossible in a graph of cycle rank at most one.

## Exact complete-K8 augmentation of the eleven-label control

If a biplanar graph contains the [11-label nine-critical control](../2026-12-06-eleven-label-nine-critical-control/README.md) and the eight outside vertices induce a complete clique, it is nine-colourable.

By [the compact-seven closure](../2026-12-06-compact-seven-augmentation/README.md), any outside vertex of degree at most eight can be removed and restored. Otherwise each outside row has at least two old contacts, and there are at most 24 contacts in total. The replay enumerates the five old nine-colour palettes up to colour relabelling and applies the degree and capacity limits, the K9 and [compact core](../2026-12-06-compact-saturated-core/README.md) exclusions, and the forest-separator cuts above. To assert non-extension it requires a Hall failure for each old palette. All these conditions are inconsistent; the code generates a new refutation and checks it externally with DRAT.

In the pilot without the separator cuts, a saturated 19-label family appeared in which the new K8 contacts only the old C5. It cannot have two triangulated pages: deleting the old cycle separates the old K6 from the new K8, and the cycle's edges cannot form a cycle on both pages. The scope here includes every complete-K8 contact pattern, not just those sampled leads.

    python check.py /path/to/drat-trim

Requires python-sat. The assertion does not cover a noncomplete outside eight-label graph.
