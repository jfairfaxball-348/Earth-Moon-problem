# Completion of the argument: no triple-separated group in a full split

The routing proof in README.md reduces a triple-separated group A on page P to two singleton outlets a,b and one non-singleton outlet c. Write Q for its triangulated page. The only possible Q traffic by that first pass is a single comparison, two comparisons in c's row, or all three in c's row. Each remaining case is actually impossible.

## A single comparison on Q

Page P of B is a triangulation on 23 vertices plus isolated x (see the traffic proof). Both a and b are isolated within A on P. At least one of them sends all three of its comparisons on P. That vertex lies in a face of the B triangulation and cannot touch three independent B outlets there: a triangular face contains at most one outlet. Contradiction.

## Two comparisons, both in c's row, on Q

On P of B the unique isolate is the B outlet receiving c's remaining comparison, and the other 23 vertices triangulate. Both a and b send all three comparisons on P and therefore need to reach two independent outlets of this triangulation from the same face. Again impossible.

## All three comparisons in c's row, on Q

B is disconnected on Q by the Q detachment rule, so it has at most 63 Q edges and at least 63 P edges. Both a and b send all three comparisons on P. If B on P is disconnected, it must be a 23-site triangulation plus one isolate, and again at least two of the three B outlets are in the triangulation. That is impossible.

If B on P is connected, its face-length excess over triangles is
`66 - |E(B^P)| <= 3` by Euler. A face containing three distinct independent outlets has boundary length at least six (no two outlets can be consecutive). Thus exactly one such face exists, its length is six, and its three outlets each occur exactly once along its boundary. Both singleton A outlets must lie in that face.

There cannot be two interior vertices each joined to the same three distinct ports of a disk. Cap the disk and add a third apex on the other side joined to the three boundary ports: this would draw K3,3. To justify the disk even for a facial walk with repetitions, take the contour of a sufficiently small regular neighbourhood of the connected drawing of B on P. The chosen face gives one boundary circle, and each of the three outlets occurs in one sector on that contour. Truncate the six comparison arcs at the contour and identify their two landing points for each outlet along its own short boundary interval. The three intervals lie in disjoint outlet sectors. This would embed K2,3 with all three ports on the boundary of a disk, yielding the same contradiction.

## Consequence

**No group on either page in a full split of the 47/261 graph can separate all three outlets outside the common anchor.** By the existing necessary separation theorem (#1482), a full split must still realize a genuine 2+1 outlet separation on at least one group-page. The 21+1+1 seed and all variants maintaining triple separation may be retired as full completion templates. This does not close the exact-ten graph itself: the 2+1 cases remain open.
