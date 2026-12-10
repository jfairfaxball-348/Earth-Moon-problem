# Five-hue openings are necessary at a literal eight-clique

**Agent B, 10 December 2026.** This is a design constraint, not a lower-bound witness. It applies to the literal eight-clique in [Agent A's compact native contrast charts](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/f7593496d49d4ad63918bbd1f5d2272484a7a771), regardless of how their two sheets are drawn.

**Theorem.** A biplanar graph with an eight-clique X is nine-colourable if every vertex outside X has at least five neighbours in X. In particular, any ten-chromatic construction anchored at a literal K8 must have some exterior vertex missing at least four actual clique contacts. It needs a five-hue list at that vertex, not a uniformly tight two-, three- or four-hue exterior. No bound on the number of exterior vertices is assumed.

In fact the proof uses only the absence of a literal K9 and the usual two-planar Euler bound on sets containing X. Thus the screen also applies before choosing planar edge owners.

## List model and budget

Fix eight distinct colours on X. An exterior vertex has a list consisting of the colours of its non-neighbours in X, plus the same spare colour *. Write l(v) for its size. It is at least two (otherwise there is a literal K9) and at most four by hypothesis. If extension fails, take a minimal induced uncolourable set Y outside X, put F = G[Y], and put q = |Y| and m = |E(F)|. Then F is connected and every degree in F is at least its list size.

Let a,b count its lists of size two and three, and d = 2a+b. Summing lists gives 4q−d. There are exactly 28 clique edges and 9−l(v) anchor edges per exterior vertex. The Euler bound on X together with Y gives
```
ceil((4q−d)/2) ≤ m ≤ 8 + q − d,    hence 2q+d ≤ 16.
```
Thus q ≤ 8, without any assumption about the original graph's order. More generally, any minimal uncolourable exterior, without an upper bound on list sizes, satisfies sum(6−l(v)) ≤ 16.

We repeatedly use two facts.

- **Cliques can be coloured even without *.** For a clique T outside X, the union of its non-spare colours has size at least |T|: otherwise T together with clique sites adjacent to every vertex of T would contain K9. Apply this to every subset of T, then use Hall's matching theorem.
- **Degree-list extension.** For a connected graph that is not a Gallai tree (not all blocks cliques or odd cycles), lists of sizes at least the vertex degrees always suffice. This is the degree-choosability theorem in [Erdős, Rubin and Taylor, Choosability in Graphs](https://www.renyi.hu/~p_erdos/1980-07.pdf). We use it on the whole exterior or after colouring one or two exceptional vertices. A Gallai tree of maximum degree four on more than five vertices has no block K5: a cut vertex of such a block would have degree at least five. Its edge count is therefore at most 2(q−1), with equality only if every block is K4, since the sum of (block order − 1) is q−1. A connected 4-regular Gallai tree must be a single K5: any leaf block would have to be K5, and a cut vertex would have degree at least five.

An even cycle is 2-choosable: if all two-element lists agree alternate; otherwise start at a list drop across an edge, colour that endpoint with its unique colour and greedily colour around the other direction. In a noncomplete graph on four vertices with lists of size at least three except at most one list of size two, delete a vertex of degree at most two distinct from that short-list vertex (the endpoints of a missing edge give a choice), colour the remaining triangle or subgraph by Hall on these list sizes, then restore the deleted vertex. If the four vertices form a clique we instead use the first fact with the original non-spare lists.

## Eight or seven exterior vertices

- **q=8.** The budget forces d=0 and m=16, so F is 4-regular. It is not a Gallai tree.
- **q=7, d=2.** All degrees equal list sizes and m=13. The Gallai-tree bound is 12.
- **q=7, d=1.** There is exactly one vertex with degree exceeding its list, by one. Colour that vertex first. If its list has size three it has degree four; the remaining six-vertex graph has ten edges and minimum degree three. If its list has size four it has degree five; the remaining graph has nine edges and minimum degree two. These graphs are connected (in the second case two components of order at least three could only be two triangles). Their maximum degree is at most four. The first could reach ten edges as a Gallai tree only with all K4 blocks, impossible on six vertices. The second, to reach nine edges, would need a K4 block and a triangle block; their common cut vertex would have degree five. Use degree-list extension on the remaining lists, since removing a coloured neighbour loses at most one available colour.
- **q=7, d=0.** At m=14 the regular argument applies. At m=15, either one vertex has degree six or two have degree five. For one degree-six vertex, colour it first; the remainder is a connected cubic graph on six vertices and is not a Gallai tree (a cubic leaf block would have to be K4 and cannot attach). Two nonadjacent degree-five vertices can both take *; their removal leaves a 5-cycle with lists of size at least three. If the degree-five vertices are adjacent, the remaining five vertices have six edges and minimum degree two, so are connected. If not Gallai, colour both high vertices and use degree-list extension. If Gallai, the only block types at this order, density and minimum degree are two triangles sharing a centre. That centre already has degree four in the remainder, so has no high neighbours. Give it and one high vertex *, and give the other high vertex a different colour. The four tips now form two disjoint edges and each retains at least two colours.

## Six exterior vertices

Put the spare colour * on two nonadjacent sites whenever they can be chosen to leave at most one list of size three, with no list of size two, among the other four vertices. The remaining four then use lists of sizes at least (2,3,3,3), so the facts above colour them.

- **d=0.** F is not complete (m ≤ 14) and any nonedge works.
- **d=1.** If the sole short-list vertex is not universal, choose it and a non-neighbour. Otherwise colour it *. The remaining five vertices have minimum degree three and at most eight edges, hence are K5 minus two disjoint edges. Their lists have size at least three: colour the universal vertex of this remainder first, and finish its even cycle.
- **d=2.** A sole size-two list cannot be universal: deleting a universal vertex would leave at most seven edges, but the other five vertices would still have minimum degree three. Choose it and a non-neighbour. If there are two size-three lists, either one can be chosen with some non-neighbour. They cannot both be universal: deleting both would leave at most three edges, but the other four would still have minimum degree two.
- **d=3.** With one size-two and one size-three list, the size-two vertex cannot be universal: the remainder would have at most six edges, but its degree sum would be at least fourteen. Choose this vertex and a non-neighbour. With three size-three lists, their vertices cannot form a triangle: m=11 and the total surplus of degrees over lists is one. Such a triangle would send only three or four edges to the other three vertices, leaving more than three edges within those other vertices. Therefore choose a nonedge of short-list vertices.
- **d=4.** All degrees equal list sizes, and m=10. Equality in the Gallai edge bound would require all K4 blocks, impossible on six vertices.

## Five or fewer exterior vertices

A complete exterior is colourable by the clique fact. If q ≤ 4 and F is not complete, colour any two nonadjacent sites * and colour the remaining set of at most two from non-spare lists, using the clique fact when they are adjacent.

For q=5, if a=3 the budget forces b=0, m=7 and degrees (2,2,2,4,4). Give the two universal degree-four vertices different non-spare colours and the other three *. Higher a is impossible. If a≤2 and a size-two vertex has a non-neighbour, choose that pair for *. If a=0 choose any nonedge. In either case the remaining graph has at most three vertices and at most one singleton non-spare list: if it is complete use Hall; if it is a path with one singleton, colour from that vertex outwards; disconnected cases also extend directly.

Only the case where all size-two vertices are universal remains. Two such vertices would leave at most 2−b edges on the other three vertices, but their remaining degree sum would be at least 6−b, a contradiction. For one such vertex, colour it *. Among the other four vertices, the degree sum is at least 12−b and the edge count is at most 7−b. Thus b≤2. If b≤1 use the four-vertex fact. If b=2 their graph is the diamond, with the two size-two lists (formerly size three) at its tips. Each centre has three available colours, so there are at least three distinct unordered colour pairs achievable on its central edge. Avoid the at most two pairs that exhaust a tip's list. Both tips then extend. This finishes the theorem.

## Constructive use

A universal spare plus dense named contacts is not enough by itself, even on arbitrarily many exterior sites. Keep at least one genuinely wide port (four missed contacts, at least five available colours), and route its remaining choices to remote constraints rather than restoring all old contacts. Agent A's compact contrast already exposes such wide sites: for one 12/47 chart, lists at the four comparison sites have sizes 4, 5, 5 and 4. Forcing a subset of those wide choices without making the same literal K8 dominate everything is the next constructive test.
