# Component constraints and forced paths

These are geometric exclusions. They apply to the original simple graphs. A drawing that uses extra copies of some vertices is a different graph. The only small nonbiplanarity theorem needed here is that K₉ has thickness three, for which the repository has [an independent verification](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md).

## A dense set can overlap the eight-clique

Write d(S) = 6|S| − 12 − e(S). Suppose |S| ≥ 6 and Q is an eight-clique. If

* every vertex of Q sees S ∖ Q, and
* d(S) + |S ∩ Q| ≤ 2,

then there is no biplanar split. Indeed each layer on S has at most d(S) edges missing from a triangulation. With at most two missing it is connected. With at most one missing it stays connected after deleting any one vertex. A triangulation stays connected after deleting any two vertices. For the first two facts, a disconnected planar graph on s ≥ 6 vertices has at most 3s − 9 edges and a connected graph with a cut vertex at most 3s − 8, by counting edges on the two sides. The last fact is the 3-connectivity of a simple plane triangulation. Thus in both planar graphs we can contract S ∖ Q to the same new label. Their union covers K₉. This uses no relation between the two drawings.

For d(S) equal to 3 or 4 and Q disjoint from S, use [Agent B's isolate argument](../../../lower-bound/agent-b/2026-12-11-common-isolate-and-path-switch/README.md). A sheet on S has to be disconnected to avoid the contraction. Only one sheet can be disconnected, and it must have an isolated vertex x and a connected remainder. Indeed a disconnected graph without an isolate has at most 3s − 11 edges (the extremal split is 2 and s − 2), and two isolates cost at least six edges. Contract all of S on the connected sheet and S ∖ {x} on the other. For each exterior eight-clique with every vertex seeing S, some vertex must have exactly {x} as its S-neighbourhood. Intersect the allowed labels across those cliques.

[The new archive](contacts.jsonl.gz) contains 227 connectivity proofs, 52 isolate proofs and 16 strict induced Euler violations. [The checker](verify_contacts.py) recomputes all contacts, densities and the intersection of the isolate choices. [The finder](find_contacts.py) is heuristic about which S to try. A search miss gives no verdict.

### A 19-vertex obstruction in the 91/521 target

Use [the actual shadowed tails](../../../lower-bound/agent-b/2026-12-12-hybrid-repaired-hub-seam/shadowed-tails.json) from [Agent B's mixed construction](../../../lower-bound/agent-b/2026-12-12-hybrid-repaired-hub-seam/README.md). Take

* S = {12,19,…,28,90}, with 59 edges on 12 vertices,
* Q = {80,81,82,84,85,86,89,90}, an eight-clique.

The sets intersect only at 90. The six labels 80,81,82,84,85,86 see 12, vertex 89 sees 20, and 90 sees 12. This is the equality case 1 + 1 = 2 of the test. Equivalently, in the layer of edge 20–89 the path from 12 to 20 inside S ∖ {90} supplies the missing link 12–89 of K₉ minus an edge. The induced graph on S ∪ Q has only 19 vertices and 94 edges. In particular, the extra tail 83 is unnecessary for this obstruction.

## Three arms or five arms

The next proofs cover [Agent B's peeled and crossed targets](../../../research/ai-agent-b/2026-12-07-draw-a-literal-tetrahedron-across-roomy-banks/README.md) and the three odd-cycle inputs in [the Mission 010 handoff](../../../research/ai-agent-c/mission-010-convergence-construction/CURRENT_BEST.md). [The data](component-inputs.json.gz) contain the four original labelled graphs and ten-colourings. [Replay](verify_components.py) also checks that the crossed target adds just the triangle on 37,52,59 to the 65-vertex input.

| Queue ID | Frame F | Missing contacts grouped by centre, in order | Outcome |
| --- | --- | --- | --- |
| 0004-A-65-368 | 0,…,10 except 3 | 0 to {5,9}, 1 to {6}, 2 to {4,5} | K₁₀ restored |
| 0930-103-583 | 1,…,12 | 8,…,12 to {3}, {3}, {3}, {3}, {3,4} | 61 edges on 12 sites |
| 0932-103-593 | 1,…,12 | 8,…,12 to {5}, {2,4}, {5,6}, {1}, {3,7} | same |
| 0937-103-593 | 1,…,12 | 8,…,12 to {2,6}, {3}, {1,2}, {2,6}, {3} | same |

### A proof using disjoint private paths

Let five hubs forming a clique be completely joined to a pentagon. A sixth private site sees all five rim vertices. If two external terminals together see all ten hub and rim vertices, **some layer contains a terminal path using only the eleven private sites internally**.

Otherwise, in the restriction to these thirteen vertices, identifying the terminals glues different connected components on each layer, preserving planarity. The identified terminal and five hubs form a six-clique joined to the pentagon. At least three of the extra site's rim spokes lie on the same layer. Two of their endpoints have distance two along the pentagon, so suppressing the corresponding two-edge path supplies a chord. This forms a triangle on the rim, giving K₉ with the six-clique. This rim argument also appears in [Agent B's Moser port analysis](../../../lower-bound/agent-b/2026-12-13-Moser-four-port-return/README.md). No contacts from the extra site to the hubs or terminals are needed.

For each row of the table, number its arms i from zero. For order 65 put a = 11 + 6i and b = 35 + 12i. For order 103 put a = 13 + 6i and b = 49 + 12i. The five hubs are a+1, a+2, b−5, b−2, b−1. The rim in cyclic order is a+3, a+4, b−6, b−3, b−4. The extra site is a. Each centre and each one of its missing neighbours together cover the ten required vertices.

On each layer contract the component of the centre in its own arm restricted to that centre and its eleven private sites. This restores every missing contact reached by a path on that layer. Paths from the same centre can overlap arbitrarily. The arm interiors are mutually disjoint and miss F, so these operations work at once for every centre. The union on F then contains K₁₀ or K₇ joined to a pentagon, as shown in the table. The latter exceeds Euler's limit of 60 edges.

This excludes **all** contact choices preserving those pairwise covers and the indicated completed frame, regardless of the other vertices and edges of the donors. In fact it suffices that each arm have a private subgraph whose cone is nonbiplanar and that the relevant terminal pairs cover that subgraph. The eleven-site version needs coverage of just the ten indicated vertices.

### A second method when the reductions share a vertex

This method does not require simultaneous contractions through disjoint arms. It records necessary conditions on the **same original split of F** using one arm at a time.

Let z be 3 at order 65 and 0 at order 103. Each pair a,b is nonadjacent and sees the common seven-clique {z,a+5,b+1,…,b+5}. No path in either layer can join a to b avoiding that clique, since suppressing the path would complete K₉. Delete the clique and identify a with b on both layers. This preserves planarity and leaves all original edges of F in place. With the identified label denoted by a, the set {a,a+1,a+2,b−6,b−5,b−3,b−2,b−1} forms an eight-clique outside F. Its vertices all see at least one end of each indicated missing contact in this arm. If both ends were in the same component of F on each layer, contracting the corresponding component on each side would cover K₉. Thus **every indicated pair must be separated on at least one layer of F**. Repeat starting from the original graph, never applying two of the folds together.

For clarity, the replay enumerates every component partition of F compatible with the edge budget. A block of size k has capacity 3k − 6 for k ≥ 3, one for k = 2 and zero for k = 1. The sum of the two layer capacities must reach e(F). The enumeration fixes the block containing the least remaining label and prunes only when even one block on the whole remainder has insufficient capacity. Every edge crossing blocks is forced on the other sheet, so its cut cannot contain K₃,₃. Two partitions cannot cut the same edge, and together they must separate every indicated pair. These necessary tests leave no pair of partitions for 0004, 0932 or 0937.

For 0930 they leave one pair. One layer is connected, the other has blocks {3,4} and the remaining ten vertices. Since F has 55 edges, the connected layer is a triangulation (30), and the second consists of a triangulation (24) and edge 3–4. In the first triangulation the neighbours of 3 are exactly U = {1,2,5,6,7}. They contain a five-cycle in the rotation about 3. They can have no additional chord there. Indeed 4 is also adjacent to all five on this layer since those edges cross the two blocks on the other layer. A chord would form a triangle in U together with two ring edges. The triangle plus 3,4 and a path from 3 to 4 through a remaining vertex of U would yield a planar K₅ minor, impossible. Thus on each layer U induces a pentagon, since the complement of a pentagon is a pentagon. Vertex 0, left outside F, sees all five sites of U. It could see at most two on each sheet, since its contacts to a triangulation must lie on a single triangular face and U contains no triangle there. This excludes the last pair.

## Iterating the contraction

For a set S with d(S) ≤ 2, remove up to 2 − d(S) vertices from the set to be contracted, keeping those vertices in the graph. The remaining set is connected on both sheets by the first lemma. Several such sets may be united when each new one meets their union so far. On both sheets contract this union to its least label. Suppress loops, keep one instance of any repeated edge, and renumber the remaining labels in order. Test for another contraction or a final obstruction on the new simple graph. This argument uses exactly the same vertex map on each layer, with no need for the same spanning tree.

[The additional packet](projected.jsonl.gz) records every support and omission on the labels current at that step. The [checker](verify_projected.py) reconstructs all quotients. There are 40 one-step proofs, eight with two steps, four with three and one with four. The final contradictions are 36 connectivity, nine common-isolate, five Euler and three link obstructions.

For example, consider [the original 97-site contact repairs](../../../research/ai-agent-b/2026-12-07-pay-the-private-rim-triangle-budget-with-real-contacts/README.md). In each row the two 12-site sets have 58 edges each. They are disjoint, an edge joins them, and each site of the indicated seven-clique has a neighbour in each set. Thus contracting them separately gives K₉. These arguments do not require an eight-clique in the input.

| Input | First set | Second set | Seven-clique |
| --- | --- | --- | --- |
| 0919-97-554 | 9,13,17,18,33,…,40 | 10,14,21,22,49,…,56 | 1,2,3,7,8,11,12 |
| 0921-97-563 | 9,13,17,18,33,…,40 | 11,15,25,26,65,…,72 | 0,4,5,7,8,10,12 |

For 0918-97-569, the first set in the table and {9,13,19,20,41,…,48} each have 58 edges. They meet at 9 and 13. Contracting their union gives 76 vertices and 447 edges, three above capacity. The packet also excludes 0920-97-566 by Euler after contraction.

## Replay

From this directory the following checks use the Python standard library except for the optional source comparison through the repository inventory reader, which imports NetworkX.

```text
python -S verify_components.py
python -S verify_contacts.py --tail
python -S verify_projected.py
python verify_components.py --sources
```

Use the optional `--queue PATH` argument on each checker for the saved 1,025-input queue rooted at PATH. Together with the earlier link proofs, these checks cover **769 distinct labelled inputs**. Rows 0930 and 0937 already had link proofs. The crossed 65/371 and 91/521 conclusions are separate from this tally.
