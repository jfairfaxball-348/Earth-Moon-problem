# All triangle-free-page growth preserves different terminal colours on the left piece

Keep the 19-label, 95-edge unexposed left terminal piece, with terminals 7 and 8. Assign old edges to either planar page and allow arbitrary re-embedding. Add any number of new labels, provided the graph induced by the new labels is triangle-free on **each page**. The augmented union always has a proper nine-colouring with **different** colours at 7 and 8. Triangles of the new union whose edges are split across the pages are allowed.

The [face-budget lemma](../2026-12-06-left-triangle-free-page-growth/README.md) reduces a failure to at most seven new labels by peeling new degrees up to eight. The [six-label theorem and palette bank](../2026-12-06-six-label-unexposed-left/README.md) covers at most six. At seven, that same face-budget lemma forces all seven full degrees to be nine, their induced subgraph H on each page to be connected, and the common pool of all old contacts to have at most nine labels. This proof does **not** need to rule out the old geometry with two isolated page labels.

## The residual new graph

Fix a proper old nine-colouring with different terminals. Every new list has size at least its degree in H: at a full-degree-nine vertex, each old neighbour can exclude at most one colour. By the [Erdős–Rubin–Taylor degree-choosability theorem](https://www.renyi.hu/~p_erdos/1980-07.pdf#page=19), independently due to Borodin, H is list-colourable unless every block is a clique or an odd cycle.

Each page restricted to a block must be connected. A simple path between two vertices of a block cannot leave the block and return at a different vertex, by the block-cut tree. Thus every block on s labels needs at least 2(s−1) edges for the two edge-disjoint connected restrictions. That excludes bridge blocks, triangles and odd-cycle blocks. A complete block on six or more labels is impossible: any two-colouring of the edges of K6 has a monochromatic triangle, by looking at three same-colour edges incident to one vertex. The only remaining block sizes are four and five. On seven labels, the identity that the sum of block sizes minus one per block is six leaves just two K4 blocks sharing a vertex.

## One old palette suffices for the two K4 blocks

Take any one peripheral vertex from each K4. Their old supports have union U of size at most nine. If there are at most eight labels in U, they automatically see at most eight colours between them in any proper old palette. If there are nine, the literal check below shows U cannot be a clique even with the terminal edge added. The existing palette bank equalizes every nonedge other than the terminal pair while keeping the terminals different. Choose the palette equalizing such a nonedge of U; again the two sampled leaves see at most eight colours between them.

The central vertex has an inherited list of size at least six, and each peripheral list has size at least three. After fixing a centre colour, an arm could fail to colour its K3 only if the three original peripheral lists were identical exact triples containing that centre colour. Indeed after deleting the centre colour all three lists have size at least two, and Hall can fail only if all three reduced lists are the same two-set. Thus each arm forbids either no centre colour or an exact triple. If both forbid a triple, they intersect: the sampled peripheral lists then are those two triples, and their intersection contains a colour outside the union of their old seen colours. The two arms therefore forbid at most five centre colours. Pick one of its at least six remaining choices, colour the arms, and restore peeled vertices in reverse order.

This proves the stated extension property on the specified left piece alone. It does not close new growth with a triangle entirely on a new page, exposed-terminal growth, or the whole Earth–Moon problem.

    python check.py ../2026-12-06-six-label-unexposed-left/evidence.json
