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

In all three literal lifts the hinge and the common vertex are genuinely shared by all donors. Each source leaf keeps its drawn internal contacts and has one extra physical copy of its assigned central residual. The projection covers every edge of the exact target; the actual edge accounts can include duplicated projected boundary edges. Induced Euler alone does not see the next obstruction.

## Why the unextended shared-hinge controls are still closed

Write r for the number of single-residual branches. Each branch is separated from the rest by {hinge 0, common vertex 1, its assigned residual x}, inducing the path 1–0–x. Complete each of the two hypothetical pages to a spanning triangulation. A separator of a triangulation contains a cycle (take the boundary of the faces incident with a separated component). For each branch, on **each page**, a new edge must either cross that branch's cut or supply 1–x to complete its separator triangle. One edge can cross at most two branch cuts; an edge that supplies 1–x crosses none. This requires at least r added edges across the two pages. But the exact controls have deficit r−1. Thus 42/238, 62/356 and 72/415 are closed even though sharing the hinge invalidates the original private-leaf contraction.

When r is even and the deficit is exactly r, all fills must pair up the branch interiors, with no other fills. On each page each matched pair is now separated by {0,1,x,y}. Its only possible cycle is 0–x–y–0. This requires every 0–x edge on **both** pages, impossible. So a one-leaf stretch of the six-branch control, with deficit six, would not suffice either.

## Extend the leaves, not the edge set

Replace three or four leaves of the six-branch construction by true 21-vertex Hajós donors around the shared hinge. In each stretch, delete one hinge edge in each of two old donor pieces and insert the cross-piece edge. This keeps the donor nine-chromatic: an eight-colouring would make both removed-edge endpoints agree with the hinge, contradicting the inserted edge. In contrast to merely adding a bridge, this operation does not retain the closed control as a subgraph. Each replacement buys one extra filling slot.

- **102/592:** three stretched leaves, eight filling slots. A literal labelled lift is supplied.
- **112/651:** four stretched leaves, nine filling slots. A second literal labelled lift is supplied.

In each exact target the same residual-spoke proof gives ten and the explicit word gives the matching upper bound. In the actual lifts the universal hinge and the common vertex remain genuinely shared; the split labels elsewhere still matter. Full planar splits are **open**. First try removing the extra copies around a stretched donor's bridge while keeping the two shared labels fixed.

    python audit.py
