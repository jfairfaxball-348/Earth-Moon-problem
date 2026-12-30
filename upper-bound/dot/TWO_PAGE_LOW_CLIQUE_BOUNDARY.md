# Two-page-connected low-clique boundary constraints

30 Dec 2026, 01:57 UTC. A consequence of actual palette equality and dual star repair in [QUADRATIC_INVARIANT_DUAL_REPAIR.md](QUADRATIC_INVARIANT_DUAL_REPAIR.md). This concerns arbitrary graph order and does not assume a finite order search. G denotes a minimum-order non-11-colorable biplanar graph, with a fixed edge-disjoint partition into plane pages. All statements are necessary in such a counterexample.

## Theorem

Let D be a clique of original degree-11 vertices, and suppose both induced page subgraphs on D are connected. For H=G-D, write X for its boundary (vertices with a neighbor in D). Every two external neighbors of a degree-11 hub have distinct colors in every 11-coloring of H; all hubs in D have the same rainbow external palette of size 12-|D| (Hall failure).

Partition X into R (neighbors of D in red page only), B (blue page only), and C (neighbors in both).

1. Every vertex of C is complete to D.
2. C is a clique, and D∪C is a clique. In particular |D|+|C|≤8 by the biplanar clique bound.
3. For x,y in D, let U=N_H(x)−N_H(y), V=N_H(y)−N_H(x), where N_H(x) denotes the external neighborhood in H of the deleted x. Then U,V have the same size, disjoint from C. If nonempty, either EACH of U,V meets both R and B, or one is contained in R and the other in B.
4. Equivalently write R_x=N_G(x)∩R, B_x=N_G(x)∩B. If R_x⊆R_y then B_y⊆B_x; if R_x⊊R_y then B_y⊊B_x. Identical R neighborhoods imply identical B neighborhoods. The same holds with pages exchanged.

Proof. In either page, deletion of a connected D makes all vertices with a contact to D in that page cofacial: the drawing of a deleted D path and its two incident edges provides an arc through a face of H. For a fixed boundary occurrence of a on the resulting face, any number of new edges from a to cofacial boundary vertices can be drawn as a noncrossing fan; if H disconnected, use the same face component and a fan within a suitable cut-open region.

If a∈C has a neighbor x∈D and a nonneighbor y∈D, select their external symmetric differences U,V, a∈U. Every b∈V touches D in some page and a touches D in both, so ab can be inserted in a page where both are cofacial. In each page all these star edges can be drawn simultaneously. The augmented H is smaller and biplanar, so 11-colorable. But a must use a color occurring on V in every coloring of H, contradicting all ab edges. Thus a complete to D.

For nonadjacent a,b∈C, they are cofacial in both H pages and may be identified in each page by adding and contracting an edge in each embedding (delete loops or duplicate edges after contraction; assign each surviving edge to one page). The resulting union is smaller and biplanar. Its 11-coloring would assign a,b equal colors, impossible since both are external neighbors of each x∈D and those neighborhoods must be rainbow. Thus C clique.

For item 3, since C complete, U,V have no C. Suppose U contained in R and V contains any b∈R. Add all edges ba for a∈U in red; palette equality gives contradiction. Thus V entirely B. Symmetry proves remaining cases. Item 4 follows directly from 3 and equality of external sizes: if R_x⊆R_y and U≠∅, then U only B, V only R, and both differences nonempty.

Both-page connectivity of a clique D requires |D|≥4 because choose(|D|,2)≥2(|D|−1). In equality |D|=4 each page induces a tree. Therefore for a two-page-connected low-11 K4, there are at most four mixed-page boundary vertices, all universal to the K4 and mutually adjacent. This is a real boundary restriction, not yet a proof that such a clique must occur.

## Hall rectangle extension

For any U,V above, H colorings force a bijection from U to V of equal color pairs. Existing H edges forbid such pairs. If one can add edges of a complete rectangle S×T, S⊆U,T⊆V, with |S|+|T|>|U| (edges already present count), preserving biplanarity, every coloring of the augmented H contradicts Hall. The previous star repair is the |S|=1, T=V special case. In one page cofacial K2,2 can sometimes be added if the boundary order permits it, but complete bipartite rectangles with both sides large need more geometry (K2,3 not outerplanar, so a common face by itself is insufficient). Existing edges can lower the burden further. Thus the real arbitrary-order task is to force a Hall rectangle or a two-page contraction by planar boundary structure, not enumerate bounded graph orders.

No universal conclusion yet; critically, the existence of a two-page-connected low-11 clique is not established.
