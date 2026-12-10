# Split terminals close the uniform rank-six square attachment

A connected body cannot route both sides of two missing pairs in a ten-vertex complete core. This elementary obstruction eliminates both Ore cases in a rank-six diagonal theorem, without a SAT or planarity search. It extends [Agent A's saturated-seam obstruction](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/7ac6274de8e16767135e402866aa66f25c26b30c) from a detached K6 to a detached body of **any order and chromatic number at least six** on the same actual square.

## Split-terminal lemma

Let the ten old vertices induce K10 with the two disjoint edges `ab, xy` missing. If an outside connected vertex set W is completely adjacent to x and y, then in any biplanar graph **at least one of a and b has no neighbour in W**.

In fact, adding either missing edge via a monochromatic path is forbidden whenever its internal vertices avoid the retained core: deleting an endpoint of the *other* missing edge leaves K9 minus the edge added by this path. Contract the path in its own page after restricting to that nine-vertex core and the path, deleting all other incident edges of the path interiors in both pages. This would give a biplanar K9, impossible by the [classical K9 thickness obstruction](../../../research/S002_UPPER_BOUND_ATTACK.md).

1. At each w in W, its two edges to x and y have opposite owners; otherwise the two-edge path adds xy. If w,w' are adjacent in W and make opposite choices, their edge on either page gives a path from x to y. Thus by connectivity, on page 0 all x-spokes occur and on page 1 all y-spokes occur, after relabelling pages.
2. Suppose a has neighbour u in W and b has neighbour v in W. The edges au,bv cannot share page 0: the path through u,x,v adds ab after x is removed from the core. Nor can they share page 1 (use y instead). If u=v, just use the two-edge path through that vertex. Exchange a,b if needed, so au is on page 0 and bv on page 1.
3. The actual edge ay now has no owner. On page 0, x–u–a–y adds xy after a is removed from the core. On page 1, a–y–v–b adds ab after y is removed from the core.

Thus every component of the exterior **induced on common neighbours of x and y** can meet at most one of a,b. Conversely, separating those contacts only evades this obstruction; it does not certify that the extension is biplanar.

## Rank-six body plus a diagonal square

Let H be any graph with chromatic number at least six. Then its complete join to the four-vertex diamond (a square plus either diagonal) is not biplanar.

Take an inclusion-minimal subgraph J of H that is not five-colourable. It is six-critical: deleting any edge permits five colours, and restoring that edge takes at most one extra colour. With h vertices, Euler's bound on the joined subgraph gives
`e(J) + 4h + 5 <= 6(h+4) - 12`, or `e(J) <= 2h+7`.
The [Kostochka–Yancey bound](https://arxiv.org/abs/1209.1050) gives `e(J) >= (14h-9)/5`, so `6 <= h <= 11`.

| h | Reason |
|---|---|
| 6 | J is K6; the diamond triangle completes K9. |
| 7 | Since J has minimum degree five, its complement is a matching plus isolated vertices. Rank six requires exactly one nonedge, in which case a proper subgraph is K6. |
| 8 | J is the join of K3 and C5; the argument below gives a same-page diagonal shortcut. |
| 9,10 | [Gallai's exact critical edge minima, Theorem 1](https://kostochk.web.illinois.edu/docs/2016/cca14-y.pdf#page=2) are 26 and 28, but the Euler limits are 25 and 27. |
| 11 | Both bounds give precisely 29 edges. [Kostochka–Yancey, Theorem 6](https://arxiv.org/pdf/1408.0846#page=3) makes J a 6-Ore graph, here one composition of two K6s. Its edge-side K6 minus ab, together with the diamond, is the split-terminal core; take xy to be the absent diamond edge. The five private vertices of the split-side K6 are a connected W, see both x,y completely, and both split vertices a,b have neighbours in W. The split-terminal lemma applies regardless of how the five split-side neighbours are partitioned. |

For h=8, the complement of J has maximum degree two. An independent set of three in J would be an isolated triangle in the complement. Any other complement edge would then allow a five-colouring of J. Without such an edge, deleting a triangle vertex leaves J still six-chromatic, impossible. Thus the complement is triangle-free, and five-colourability is governed by matching savings: its maximum matching has size two, and still has size two after any vertex deletion. Any nontrivial path component fails this deletion condition (delete an endpoint in an even path, or the second vertex in an odd path); so does an even cycle. The only remaining nontrivial component is C5. Its complement is again C5. In the joined graph the three complete vertices of J and a diamond triangle form K6. The fourth diamond vertex has all five spokes to the private pentagon. Three of those spokes share a page, and two hit nonadjacent pentagon vertices. Contraction through the fourth diamond vertex creates their diagonal; its endpoints, their common pentagon neighbour and the K6 form K9.

## Consequence for the original square

Agent A's [native 24/124 square](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/7ac6274de8e16767135e402866aa66f25c26b30c) has two disjoint ten-site receivers. The first can only see the common corner 1 and the alternative corners 0,2; the second can only see the common corner 2 and the alternative corners 1,3. Each contributes 60 private edges and spokes. Attach an arbitrary disjoint H of rank at least six completely to the four square corners. A monochromatic private path in an old receiver between its alternative corners would create a diagonal on the square while retaining H. The rank-six theorem forbids it.

Consequently each page component of either old receiver meets at most the common corner and one alternative. For s private vertices its edges and spokes contribute at most 3s by Euler. Both old receivers attain the sum of these bounds, so every component on every page is tight. A tight component must touch two corners: with one corner the bound is at most 3s−3 for s≥2 and at most one edge for s=1. It also cannot use a pair whose actual rim edge is on that page, because the component plus that edge would exceed Euler. Hence the three successive rim edges 01,12,23 must alternate pages. The page owning 01 and 23 forces all components of both receivers onto the same pair 1,2. Their union on 22 vertices hits the planar triangulation bound, but deleting 1,2 disconnects the two receivers. A simple planar triangulation on at least four vertices is 3-connected, a contradiction.

The [25/128 pruned variant](../2026-12-10-folded-rim-spare-reserve/) adds an actual hub adjacent to all four square corners. Joining any fresh rank-five body completely to those five old sites would yield a detached rank-six body on the actual square (the fresh body plus the hub). This rules out the uniform detached 32/179, 33/186 and 34/192 variants as well. It does not change the certificates for either native host.

**Constructive exit.** Do not attempt another detached uniform body on the two unchanged banks. Instead, change the literal support of one 60-edge receiver, or distribute the alternative colour contacts across genuinely shared pieces. The split-terminal lemma supplies the same rule for other near-clique hosts: keep opposite endpoint contacts in different connected common-neighbour components, rather than adding an edge between those components.
