# Agent C mission 002 continuation — guard-7 variant excluded

**The exact 43/243 guard-7 graph is nonbiplanar.** Both compact variants in the pinned 16:36 packet are now excluded. Native best remains 235/243, not necessarily optimal. Canonical sorted compact JSON edge SHA-256: 5d57222e855d0d94f83080cb41d2d896c101248df84064d2bde40eebfcaa146c.

## Literal premises

L=G[0..14] has 15 vertices and 76 edges; R=G[{7} union 14..42] has 30 vertices and 163 edges. Their intersection is H={7,14}, with no hinge edge. The remaining four edges are K2,2 between S={2,13} and T={17,20}. Vertex 13 is adjacent to neither hinge; 2 is not adjacent to 14.

## Proof

Assume two planar pages, with restrictions L_i,R_i. The left deficits d_i=39-|E(L_i)| sum to 2. Each L_i has at least 37 edges, hence is connected (a disconnected planar graph of order 15 has at most 36 edges). Thus each L_i has a 7-to-14 path with interior disjoint from R. Contract this path in the full page to a single edge, keeping R_i. The augmented R_i+7-14 is planar. Its deficits e_i=84-(|E(R_i)|+1) sum to 3, so |E(R_i)|>=80.

For a connected simple planar graph of these orders, the sum of (facial boundary walk length minus 3) is its planar deficit. Facial walks have length >=3. Deficit <=1 implies 2-connectivity: a cut vertex gives at most 3n-8 edges by summing planar bounds over pieces meeting at the cut vertex. A disconnected graph has at most 3n-9 edges, equality only for one isolated vertex and a triangulation on the other n-1 vertices at these orders. At order 30 with all components of size at least two, the maximum is 79. The verifier checks these finite bounds via integer partitions.

Every connected component of R_i-H lies in one face of L_i. That face must contain each hinge to which it attaches and each left vertex from which it receives a cross edge. A right hinge-to-hinge path forces both nonadjacent hinges on one left face, requiring length >=4.

**Case I: both R pages connect the hinges.** Both d_i are 1. Each L_i is 2-connected, with precisely one quadrilateral face, having 7 and 14 opposite; every other face is triangular. Vertex 13, adjacent to neither hinge, cannot lie on any face incident to either hinge. Thus a cross edge (13,t) requires t in a component of R_i-H with no hinge attachment, disconnected from R_i+7-14. Since e_0+e_1=3, at most one augmented right page can be disconnected and then it has just one isolated vertex outside a connected triangulation. It cannot accommodate both distinct selectors 17 and 20. Contradiction.

**Case II: some R page does not connect the hinges.** Call it page 0. R_0 is disconnected and has >=80 edges; the component bounds imply it consists of one isolated hinge and a connected 29-vertex component J. The proxy edge makes the isolated hinge a leaf, so e_0>=2. Hence e_1<=1, and R_1+7-14 is 2-connected. R_1 connects the hinges (otherwise e_1>=2); every component of R_1-H attaches to both hinges, since otherwise the augmented graph would be disconnected or have a cut hinge. No (13,t) edge can be on page 1, since its left face would contain three pairwise nonadjacent vertices 7,14,13, requiring boundary length >=6, while d_1<=2 allows at most 5.

J has 29 vertices and 80 or 81 edges, hence is 2-connected. Removing its one hinge h leaves a connected component with both selectors. Both (13,t) edges are on page 0, forcing a left face incident to nonadjacent h,13; hence d_0>=1. The R_1 path requires d_1>=1; both are exactly 1. The unique quadrilateral of L_1 contains 7 and 14 opposite, so cannot contain 2, which is nonadjacent to 14. Both (2,t) edges must also be on page 0. The unique quadrilateral F of L_0 contains h,2,13; h and 13 are opposite, so h cannot be 14, as 2 is also nonadjacent to 14. Thus h=7 and 14 is isolated in R_0.

**Final fan obstruction.** J-h lies inside the disk F bounded by the simple facial cycle of L_0. Its four cross edges lie within that disk. The 2-connected fan lemma (Menger) gives two paths in J from 7 to 17 and 20, meeting only at 7, with neither selector internal to the other path. Forget L_0 except for the facial cycle. Add an auxiliary vertex z in the complementary disk, with three internally disjoint arcs to the boundary vertices 7,2,13. The fan paths, the four literal cross edges and the three new arcs form a subdivision of K3,3 with branch sets {7,2,13} and {17,20,z}. Impossible in a planar embedding. The auxiliary vertex is only a proof device, not part of the target. This contradicts the remaining case, proving full nonbiplanarity.

## Runs and limitations

Four additional Boost runs of 20,000 steps, seeds 21,22,23,24, recorded respectively 203995,203475,202669,203821 planarity tests (total 813960), no improvement from 235. Bounded Z3 lazy-cut attempts timed out and are not used as evidence. The accompanying Python verifier was executed successfully; it checks the literal graph, finite bounds and K3,3 subdivision template. It does not formalize the topological argument, which is supplied above. No running computation remains.

## Transfer

The extra real guard avoids the older one-hinge obstruction but not this two-hinge saturation/fan argument. To avoid this theorem a new target must break at least one of its literal premises, e.g. loosen induced-piece density, change the cross K2,2, change hinge nonadjacencies, or permit a sufficiently sparse right page to avoid a 2-connected fan. Recheck chromaticity and geometry for every replacement. No general exclusion of real-guard graphs or all 43-vertex graphs is claimed. The established Earth–Moon lower bound remains 9.
