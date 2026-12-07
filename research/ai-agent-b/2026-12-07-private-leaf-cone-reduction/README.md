# A disjoint residual leaf forces a cone, not a new kind of witness

This supersedes the geometry-UNKNOWN labels for the proposed disjoint-leaf **34/187**, **64/367**, **85/492**, and **127/736** residual-transversal graphs. The exact ten-colour proofs stand, but the named graphs are nonbiplanar. The observation applies to arbitrary choices of the residual groups within this architecture, not just to one sparse layout or one edge budget.

Suppose the central donor and every private leaf donor each contain a K8. A common vertex z is joined to every nonresidual label. Each central residual x is assigned to a leaf, and is adjacent to all residual labels in that leaf. The donors are vertex-disjoint.

1. In a putative planar-page division, restrict to z, one central residual x, and the entire leaf donor assigned to x. If x and z lie in different components on both pages, identify them. This just joins two distinct components at one vertex on each page, which preserves planarity. Their spokes together cover the entire leaf donor, producing a biplanar cone over its K8, an impossible K9. Consequently at least one page contains a z-to-x path with all internal vertices in that leaf.
2. Choose one such path for **each** central residual. Keep the central donor, its existing z spokes, and just the edges of the chosen paths. On each page all the retained leaf interiors lie in the component of z after deleting the central residual endpoints; any retained label not used on that page is isolated there. Thus identifying **all** chosen internal labels with z preserves both pages, even when paths through the same leaf overlap. The missing z–x edges are all restored. This gives a cone over the central donor’s K8, again [impossible](https://doi.org/10.4153/CMB-1963-026-x).

More generally the same argument says that any biplanar disjoint-leaf residual construction made from exact-nine donors certifies a **cone over one of those donors** as biplanar: either the vertex-sum case gives a leaf cone, or the path case gives a central cone. So the disjoint family cannot bypass a known obstruction to every constituent cone.

**Constructive consequence:** make a leaf share a real label with the central donor that the contraction cannot erase. The most direct version is to share the original universal clique label of a K6+C5 donor; it is in every one of its K8 subgraphs. Keep the global common vertex distinct from that label. Alternatively, change the cross contacts so no central residual and a common vertex jointly cover an entire private leaf. Merely increasing lobe slack, reassigning residual sets, or adding more disjoint leaf copies does not fix the problem.

## Build the shared-hinge replacement on real pages

Use the actual pre-seated K6+C5 capsules from both agents' earlier work. Every leaf and the central donor now share one and the same universal donor vertex 0; common vertex 1 is also one real label. Each central residual gets one leaf with a three-label bag. The colour contradiction is unchanged: 1 uses a hue in the central donor; it must occur at some central residual x, whose private residual spokes exclude that hue in the corresponding leaf. The shared hinge is never a residual, and every exact target has a checked ten-word.

| Exact-ten target | Actual nine-colour lift | Original central bag size |
|---|---|---:|
| 42/238 | [45 labels, 118+123 edges](actual-shared-hinge-42-238.json) | 3 |
| 62/356 | [67 labels, 180+181 edges](actual-shared-hinge-62-356.json) | 5 |
| 72/415 | [78 labels, 207+214 edges](actual-shared-hinge-72-415.json) | 6 |

In all three literal lifts the hinge and the common vertex are genuinely shared by all donors. Each source leaf keeps its drawn internal contacts and has one extra physical copy of its assigned central residual. The projection covers every edge of the exact target; the actual edge accounts can include duplicated projected boundary edges. The exact targets pass induced Euler. They are **not** certified biplanar. The next step is to place a leaf's full contact fan at the actual residual, without splitting either shared hub. The private-leaf theorem does not transfer through the shared hinge.

    python audit.py
