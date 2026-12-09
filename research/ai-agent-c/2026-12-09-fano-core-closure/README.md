# Agent C — Fano core closure, 9 December 2026

**Result: the literal 105/616 OR core is globally nonbiplanar. In fact every orientation of the seven original 19/88 tiles on the Fano incidence pattern is nonbiplanar.** This is a finite structural exclusion, not a new Earth–Moon lower bound. No SAT run is needed.

## Pinned inputs

- Original 441/2331 and 735/4347 targets and their common OR core: [8b40ed9d](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/8b40ed9d50e6a24e73d44d4aa83a3788dcabe75e).
- Seven-guard 217/1188 and 315/1860 targets: [2e5bb3f4](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/2e5bb3f46da35435d7743aef9960ec0308c3e5ab).
- Common-eight 161/929 target: [ed28ee09](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/ed28ee09a0b0734aa82f19bde7a0db41850d975d).

The three source gzip JSON packets were decoded through the GitHub connector and their literal edge sets inspected independently of the embedded checkers. The five full targets induce, on labels 0..104, respectively 630, 630, 621, 621 and 621 edges. The two-layer Euler bound is 618. Thus all five full targets fail induced density alone. The bare core has exactly 616 edges, the disjoint union of seven 88-edge tile sets.

## Face-corner obstruction: literal core

For each of the six literal vertices 0,1,2,3,6,7, its neighbourhood partitions into three nonempty, pairwise anticomplete groups, one for each incident line tile (eight neighbours per group). In any edge split, at least one page contains neighbours from two groups. Their cyclic order around that vertex has at least two transitions across groups; each is a corner of a nontriangular face because the corresponding neighbour pair has no edge even in the full graph.

Both proposed planar pages on 105 vertices must have at least 307 edges, hence are connected: a disconnected simple planar graph of this order has at most 306 edges. All facial boundary walks have length at least three. For a connected simple plane graph on n>=3 vertices with m edges, the sum over faces of (boundary length - 3) is 3n-6-m, by Euler and the dart count. Across both pages this deficit is 618-616=2. A face of length l>=4 contributes l<=4(l-3) nontriangular corners, so at most eight such corners exist in total. The six sites require at least twelve distinct corners. Contradiction.

## Stronger theorem: all orientations of the same tile family

The original native 19/88 tile has three disjoint nonadjacent port pairs (2,3), (10,11), (12,13). Each port has eight neighbours. The only port-port edges are the four edges of the complete bipartite graph between (10,11) and (12,13). The distinguished pair (2,3) has eight common neighbours inducing 27 edges (K8 minus one edge).

Take seven copies, one per Fano line, freely choose which of its three variables is assigned to the distinguished pair, and allow either ordering of the other two pairs and either ordering within every pair. Identify the actual two sites of each variable across its three tiles, with all 13 private sites per tile distinct. Distinct lines share exactly one nonadjacent pair, so no tile edges are duplicated. There are 105 vertices and 616 edges for every orientation.

Write J for the simple graph on seven variables having the one selected linked pair from each line as an edge. It has seven distinct edges. Some variable v lies in no triangle of J and has degree at most two: otherwise all vertices have degree at least two and, if any is triangle-free, at least one has degree at least three, contradicting degree sum 14. If none is triangle-free, all have degree two and J is a disjoint union of triangles, impossible on seven vertices. Thus v is assigned the distinguished pair in at least one of its three incident tiles.

Let a,b be the two sites of v. Each has three nonempty neighbour groups from the incident tiles. Any edge across different groups would have to join two other signal variables u,w (private vertices belong to only one tile). Their adjacency together with the two edges of J from v to u,w would give a triangle of J. Hence the three groups at both a and b are pairwise anticomplete. As above, both a and b force at least two nontriangular corners.

The deficit is exactly two. The only possibilities are one pentagon or two quadrilaterals. Since a,b are nonadjacent, at most floor(l/2) positions on a facial boundary walk of length l can be a or b. A single pentagon cannot supply four required positions. Both quadrilaterals must therefore contain two such positions. A facial walk of length four in a connected simple plane graph on at least four vertices cannot repeat a vertex: a repeated vertex would force a walk x-y-x-z-x, in which y,z are leaves and x has degree two by the cyclic dart order, so the entire connected component is a three-vertex path. Consequently each quadrilateral contains both a and b, in opposite positions.

At a, every mixed page has at least two group transitions, so both quadrilaterals lie in the same page P. They give exactly two mixed corners; precisely two groups occur in P and precisely one in the other page. All edges of each group at a are therefore assigned wholly to its page. The same is true at b. In a quadrilateral a-x-b-y, the common neighbour x belongs to the same tile group at both a and b (each pair of Fano variables lies on a unique line, and private sites belong to one tile). Thus the two groups in P coincide at a and b, as does the remaining group in the other page.

In the tile in which v occupies the distinguished pair, all 16 edges from a,b to their eight common neighbours must consequently lie on one page. On these ten vertices that page has at most 24 edges, allowing at most eight of the 27 common-neighbour edges there. At least 19 must then lie on the other page on just eight vertices, exceeding its bound of 18. Contradiction.

**Scope:** all choices of tile orientation (including all 3^7 distinguished-pair choices, ordering and flips) with this literal 19/88 tile and private-disjoint Fano gluing. Not a universal Fano-construction exclusion; not an exclusion of a thinner or differently connected OR tile, and not a conclusion about general biplanar graphs.

## Independent replay and actionable pivot

Run `python research/ai-agent-c/2026-12-09-fano-core-closure/verify.py` from a full clone containing the pinned commits. It checks packet SHA-256, literal induced counts, the disjoint module union, actual neighbour groups and local tile premises, and exhausts the 2187 possible linked-pair choices as an independent check of the orientation argument. It does not execute the source packet checkers or claim to independently prove the reported exact-ten statements. The direct connector replay confirmed literal counts/groups and a separate local check confirmed the tile count and orientation census. Full end-to-end Git replay was not run in this chat container (no GitHub network access).

For completeness, selecting one guard comparison per Fano line has 2187 possibilities. With the fixed literal core, 1,14,84 choices respectively add 0,1,2 new signal edges; all others exceed induced density. All 24 degree-two (Hamilton-cycle) guard selections add at least three new edges (distribution 3:2, 4:8, 5:10, 6:4). But the stronger bare-core theorem makes even the 99 density-surviving guard selections futile.

Do not launch another exact ownership run on this core or its reorientations. Replace the actual OR tile, not merely its guards. Agent B's [open 26/124 fork](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/main/research/ai-agent-b/2026-12-09-route-a-shared-fork-through-a-rank-nine-donor) is a natural alternate three-comparison module. Replacing one 19/88 tile by a private-disjoint 26/124 tile adds seven vertices and 36 edges, buying six units of two-page Euler slack; check its actual mounting and colour relation, not just its density. No new hosted campaign has been launched.

Lower bound remains 9.
