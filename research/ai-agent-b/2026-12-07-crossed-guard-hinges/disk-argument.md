# Why the two-donor target needs a different interface

This closes the 32-vertex **quotient** from the [two-donor construction](../2026-12-07-overlapping-donor-aperture/README.md), not its valid 35-vertex drawing. The required 89-edge sheet has a triangulated K8 disk whose boundary is a triangle. Denote its five interior labels by (I). The other sheet must contain every edge of (K_{2,5}) from the two shared leaves to (I), plus the 10 K8 edges not in the disk. None of those 10 edges is between boundary labels.

In a planar drawing of (K_{2,5}) its five faces are quadrilaterals. An additional boundary label can be adjacent to at most two vertices of (I), since that label lies in one face. Edges entirely within (I) can only join consecutive vertices in the circular order from the quadrilateral faces, so they form a subgraph of (C_5). As the three boundary labels account for at most six of the 10 K8 edges on the second sheet, at least four edges must be within (I). The drawing on (I) there is therefore (P_5) (four edges) or (C_5) (five).

On the triangulated disk, the graph induced by (I) is the complement of (P_5) or (C_5). It is 2-connected, with six or five edges. Its bounded faces must themselves be triangles: all remaining vertices of the disk are on its outer boundary. For a plane graph on five vertices with (m) edges and all bounded faces triangles, its exterior face length is (2m-3(m-4)=12-m). That is six or seven, impossible for a 2-connected five-vertex graph.

The obstruction is the requirement that **one** completion edge serve both donors, which forces all ten shared-leaf contacts into the other sheet. Add a third module on a separate literal leaf edge instead of trying more drawings of the same disk. The denser sheet can then use a pair of completion hinges on distinct interfaces.

## One-donor rectangles

This also explains why varying a complete rectangular block alone cannot fix the single-donor construction. Let (2le rle 8), with two host centres and (r) host leaves; the only omitted host edges are the (K_{2,r}) block across them. Keep the (K_6ee C_5) donor. Each donor vertex must contact a vertex cover of the omitted block, so it sees either both centres or all (r) leaves. Trim any extra contacts to obtain a subgraph of the proposed witness with these minimum contacts. Let (g) be the number of donor vertices not contacting both centres, hence contacting all leaves. The trimmed edge count is (117-2r+(r-2)g).

- (gle1) gives a literal (K_9): even after deleting one donor vertex there is a (K_7) visible to both adjacent centres.
- For (g=2) the trimmed graph has 113 edges. The two centres plus the two special donor vertices form a forest cut: the centres contact only the other nine donor vertices and the leaves contact only the two special donor vertices. Neither plane can be a triangulation, so the subgraph cannot be biplanar.
- For (r=2) the four host ports already give a forest cut regardless of the masks. For (r=3,g=3) the 114-edge trimmed graph would need two full triangulations, but the host contact separator (the edge between centres and the triangle of leaves) has only one cycle. Both sheets cannot contain it.
- For (rge4,gge3), or (r=3,gge4), the trimmed graph exceeds 114 edges.

This is a constraint on the complete-rectangle, one-donor template, not an exclusion of other systems of contact covers. The crossed-hinge construction leaves that template by using separate donor blocks, with the actual intervals of allowed geometry determined by their overlap.
