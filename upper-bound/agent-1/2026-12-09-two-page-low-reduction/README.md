# Two-page low-vertex reduction rules out heavy K7 endblocks

**Result.** If an 11-colouring counterexample exists, take one of minimum order and then minimum size among finite simple biplanar graphs. In every such counterexample, at most five degree-11 vertices have the same closed neighbourhood. In particular, a degree-11 endblock K7 cannot have the same five actual high neighbours at each of its six noncut vertices. The argument is all-order and uses no SAT result. It does not rule out light K7 endblocks or prove the universal bound 11.

The arithmetic from [S003](../../../research/S003_UPPER_BOUND.md) was independently checked against [Kostochka–Yancey, arXiv:1408.0846v3, Theorem 6](https://arxiv.org/pdf/1408.0846): with k=12 and y₁₂=86, a non-12-Ore 12-critical graph satisfies 22m ≥ 130n−86, hence n ≥ 89+11D for D=6n−12−m. The non-Ore condition follows because a 12-Ore graph contains K11. In detail, inductively any nontrivial k-Ore graph contains two disjoint K_(k−1)'s. The edge-side graph retains one such clique after deleting a single edge (or retains one from K_k); the split-side graph has a K_(k−1) avoiding the split vertex, by disjointness or the base K_k. The latter lies entirely on the split side and is disjoint from the former. Biplanar graphs exclude K9 by the [classical theorem](https://jgaa.info/index.php/jgaa/article/view/paper582). The density bound remains only necessary. For the Gallai setting and the low-block programme see [S006](../../../research/S006_CRITICAL_DENSITY.md), [S007](../../../research/S007_CRITICAL_PALETTES.md), [S010](../../../research/S010_BIPARTITE_RESET.md), and [Kostochka–Stiebitz (1998)](https://doi.org/10.1016/S0012-365X%2898%2900100-9). The configuration excluded below does not depend on the Gallai or critical-density theorem.

## 1. Layer-safe colour identification

Let G=P₀∪P₁ be the minimum counterexample above. It is 12-critical: the classical edge-count bound gives χ(G)≤12, and the two minimality choices imply all proper subgraphs are 11-colourable. Let L be its set of degree-11 vertices.

Let R be a nonempty subset of L and let some disjoint independent classes of vertices of G−R be designated for identification. Suppose:

1. In each page, each nonsingleton class can be joined by a connected subgraph with all its additional vertices in R. In each page these connected subgraphs are pairwise vertex-disjoint; their choices need not agree between pages.
2. Each component of G[R] has a vertex adjacent to at least two members of a single designated class.

Then the configuration is impossible.

Indeed, in each page contract the designated connected subgraphs separately and delete all unused vertices of R. Discard edges not descended from edges of that page in G−R, loops and duplicates (including any edge appearing on both resulting pages). The result is the same simple quotient of G−R on both sets of retained labels, partitioned into two planar layers. Class independence ensures no edge of G−R becomes a loop, so an 11-colouring of the smaller quotient by minimal order pulls back to a proper colouring of G−R with every designated class monochromatic.

For u in R the available list has size at least d_R(u), since d_G(u)=11. A vertex in condition 2 has at least d_R(u)+1 available colours because its outside neighbours repeat one colour. In each component take a spanning tree rooted at one such vertex and colour in any order with children before parents. Every nonroot sees at most d_R(u)−1 already-coloured neighbours, and the root has a spare list entry. This extends through R, a contradiction.

**Single-pair form.** If T is a nonempty *connected* induced subgraph of G[L] and distinct nonadjacent a,b outside T have a common neighbour in T, the pair cannot be joined by a path with all interior vertices in T on both pages. Paths may use different interior vertices. The same argument works if T is just two low vertices, one witnessing a–v–b on each page: each component of T has a slack vertex. In particular the same nonedge has length-two paths through low vertices on at most one page. These are separate planar contractions, not an assertion that arbitrary contractions preserve biplanarity.

A [control replay](verify-control.py) checks the historical [42-vertex minimum-degree-11 drawing](../../../validation/degree11_witness.json). It has 30 unordered nonedges with such a length-two route in each page (42 choices of witness pair), including a=0 and b=18 through 12 on the first page and 2 on the second. The control has a proper seven-colouring; the forbidden pattern is a consequence of counterexample minimality, not raw geometry or degree.

## 2. Excluding six degree-11 true twins

Suppose six degree-11 vertices have the same closed neighbourhood. They form a clique T=K6, and their common outside neighbourhood W has exactly six vertices. Write W=A∪{z} with |A|=5, choosing z arbitrarily. No member of W is assumed high. Every edge between T and W is present. The graph on A is triangle-free, since a triangle in A with T would give K9. Extra edges outside these requirements are allowed. In the heavy endblock application, T consists of the six noncut vertices, z is their cut vertex and A is their common high neighbourhood.

For each i, write T_i for the restriction of page i to T. Say w∈W is *pure in page i* when all six w–T edges are on that page.

**At most one member of W is pure in each page.** Otherwise page i contains K₂,₆ on those two members and T. In any of its plane embeddings, all six faces have length four and each boundary has exactly two vertices from T. An additional vertex can meet at most two of T in page i, since it lies in one face. Edges internal to T in page i can also be drawn only as chords joining the two T vertices of individual faces, so there are at most six such edges. Restrict the other page to T and the other four members of W: it contains at least 15−6=9 edges inside T and at least 4·4=16 cross edges. This is at least 25 edges on ten vertices, exceeding 24.

**The two T_i cannot both be connected.** Each a in A that is not pure has contacts to T on both pages. If both T_i are connected, any pair of such vertices is joined through T on both pages, so by the single-pair form it must be adjacent in G. At most two can form that clique in triangle-free A. At least three of the five are therefore pure, exceeding one per page. At least one T_i is connected, since T₀ and T₁ are complementary on T (if one is disconnected the other joins every two of its different components).

Call the disconnected page 0. Its component partition cannot have a collection of components totalling three vertices, otherwise page 1 contains the K₃,₃ across that cut. The only partitions of six into at least two parts that remain are **5+1, 4+2, 4+1+1 and 2+2+2**.

- **5+1.** Among A, sites with a page-0 neighbour in the five-vertex component consist of at most one page-0-pure site, plus at most two other sites. The latter sites contact the connected T₁ on page 1 and each other through the large component on page 0; the reduction forces them to be a clique. At least two of the five A sites therefore have no page-0 neighbour in that component. They and the singleton of T₀ each see all five on page 1, a K₃,₅ in one plane.
- **4+2 or 4+1+1.** Page 1 contains K₂,₄ between the two small-side vertices and the large component. Its quadrilateral faces allow any a∈A at most two neighbours from that four-vertex side in page 1. Thus every a attaches to the large component in page 0. At most one is pure in page 0; the rest, at least four, pairwise route on both pages and must form a clique. This contradicts triangle-free A.
- **2+2+2.** Page 1 contains the octahedral graph K₂,₂,₂ on T, a triangulation in which every face uses one site from each 2-block. Every w∈W is outside this triangulation and has page-1 neighbours only in a single face. It follows that w meets each of the three T₀ components on page 0. Contracting those three components on page 0 produces K₃,₆ (retain just the cross edges), a contradiction.

All planar bounds here are on an individual page or a planar subgraph. They do not equate rotations, and the path reduction uses connectedness of the full low core T, which is a clique regardless of the disconnected page.

## Scope and next test

This removes all clusters of six or more degree-11 true twins, and in particular the **heavy proper K7 endblock** case left by the S008/S010 reductions. Whole heavy K7 components already fall under the previous K7–independent-five exclusion; light K7 blocks and blocks with different actual exterior sets remain. The proof does not give an upper bound on the order, remove smaller heavy cliques, or guarantee a family of available reductions. The next useful step is to derive equally strong support/rotation restrictions for heavy K6 and C5, and seek a simultaneous branch-set reduction for multiple light components. In particular do not treat two cofacial observations from different components as compatible for multiple identifications unless their per-page branch sets are certified disjoint.
