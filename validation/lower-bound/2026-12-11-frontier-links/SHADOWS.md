# An obstruction for arbitrary partial shadow constructions

**All choices of shadowed sites on the 87/410 mixed parent fail.** This covers each of the 2⁸⁷ subsets in the one-copy construction and also arbitrary sharing of new proxies. Only 29 old labels are needed. The obstruction extends to an unbounded family of replacements. It concerns the following specific colour argument.

## Definition

Keep a finite simple parent P, choose any subset S of its vertices, and partition S into nonempty groups. For each group A make one new vertex p(A), adjacent to the union of the old neighbourhoods of the vertices in A. The proxies are distinct from one another and from the old sites. Add a new vertex z adjacent to every proxy and every old site outside S. Call this a lift. Extra edges can only make the geometric obstructions below stronger.

In a nine-colouring of this graph the old vertices using the colour of z form an independent subset of S. Recolour each of those vertices with its proxy's colour. Its old neighbours avoid that colour and the vertices being changed are pairwise nonadjacent. This leaves an eight-colouring of P. So a nine-chromatic parent gives a graph requiring at least ten colours. For singleton groups it needs exactly ten, by giving each proxy its old vertex's colour and z a new one. This is the mechanism in [Agent B's 87-site construction](../../../lower-bound/agent-b/2026-12-12-hybrid-repaired-hub-seam/README.md). Its rotations and rank proof are replayable there.

## A condition forcing both layers to stay connected on old sites alone

Let W be a set of w ≥ 6 old vertices with at least 5w − 7 internal edges. Suppose every nonempty T ⊆ W satisfies

```text
|union of the open neighbourhoods in W of vertices in T| ≥ min(w, |T| + 6).
```

Then in any planar split of a lift, the old vertices of W induce a connected graph on **each** layer.

* If any outside vertex sees all of W, the graph on that vertex and W has at least 6w − 7 edges. Each layer is at most one edge short of a triangulation. Deleting the outside vertex keeps each layer connected. This also covers the case S ∩ W is empty, using z.
* Otherwise let r be the number of groups meeting W. Take W, z and just those r proxies. Each T = A ∩ W supplies at least |T| + 6 edges to its proxy. These contacts are counted separately for distinct proxies. Including edges from z to all r proxies and the w − |S ∩ W| covered old sites gives at least 6w − 7 + 7r edges. The limit is 6w − 6 + 6r. Thus r ≤ 1. At r = 1 equality forces two triangulations. Removing both the proxy and z leaves W connected on each layer by 3-connectivity.

The second argument only uses contacts in W. Groups may cross between different sets W. A simpler version for singleton groups uses just minimum degree at least seven inside W.

### Application to all lifts of the 87-site parent

Use the two sets L = {0,…,10}, R = {12,19,…,28}, and the seven-clique C = {11,13,…,18}. Both L and R have 48 edges on eleven vertices. The [checker](verify_shadows.py) checks all 2,047 nonempty subsets of each for the neighbourhood bound. Edge 2–12 joins L to R. Every vertex of C has a neighbour in each.

Contract L and R separately on both layers, using only old vertices in each contraction. Keep C. The resulting layers cover K₉, impossible. No choice about the shadows of C or any other sites can affect this proof. This generalises the [short obstruction for the exact 91/521 labels](COMPONENTS.md). It also works in any larger parent retaining these 29 sites and the required edges.

## An unbounded reduction using K₉ minus one edge

Suppose P contains a copy W of K₉ with the edge xy absent. In every biplanar lift the following two conclusions hold.

1. **The old W is connected on both layers.** To see this, each of its two eight-cliques must have at least two shadowed vertices. With none, add z to get K₉. With just one, replace the shadowed vertex by its proxy and again add z. No two members of an eight-clique can use the same proxy, since this would join that proxy to the whole clique. The only other possible shared pair x,y is also impossible. The seven common sites joined to x,y and their common proxy give the [forbidden K₇ joined to three sites](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md).
2. **At least one old vertex of W sees z.** Indeed let a count shadowed sites among the common seven and b count shadowed endpoints in {x,y}. The local proxies are distinct. In the subgraph on W, those proxies and z, the planar slack is at most 4 − 2a − b. There are 35 old edges, nine incidences at z and at least 8a + 7b proxy-to-old edges. The two eight-clique conditions give either a ≥ 2 or a = 1 and b = 2. Equality in the edge bound is forced, and only (2,0) and (1,2) survive. There are unshadowed old sites in both cases.

To finish the first conclusion, the equality subgraph is triangulated on both layers. Delete z and the proxies. To see why connectivity survives more than two deletions, first delete z. Any traversal through a proxy can now be replaced by a walk along its cyclic link in the triangulation, omitting z if present. At most one link vertex was removed, and all the others are old vertices because there were no proxy-to-proxy edges in the counted subgraph. This proves connectivity of the old W. The checker enumerates the 512 local subsets after the sharing restriction. It finds 25 eight-clique failures, 459 Euler failures and 28 equality cases.

**Reduction.** Contract W to one vertex in the parent, suppressing loops and repetitions. If the original lift was biplanar, the contracted parent also has a biplanar lift. Contract just W in each drawing. Restrict the groups to the remaining old vertices and discard empty groups. The new old vertex is unshadowed, since the second conclusion gives its edge to z. Each retained proxy still sees the required old neighbours, including the contracted vertex whenever needed. Delete surplus edges. In particular the reduction works even for a proxy shared with sites outside W.

Consequently no sequence of inverse operations starting at a forbidden parent rescues this approach. One may repeatedly split an old vertex into x,y, distribute its contacts between them, and put a private seven-clique adjacent to both. Contraction recovers the previous parent. This statement does not impose a choice of contacts, a drawing of the intermediate parent, or a limit on the number of repetitions.

## The terminal block of the rolling construction

A second immediate forbidden parent is six hubs with one missing hub pair, completely joined to a pentagon. It has 49 edges on 11 sites. A universal outside neighbour is impossible by the rim argument in [the private-path proof](COMPONENTS.md). The same neighbourhood bound as above holds on all 2,047 nonempty subsets. The count for r proxies meeting this block improves by one edge to 6w − 6 + 7r, forcing r = 0 and making z a universal neighbour, also impossible.

This block is a literal subgraph of each of [Agent B's six K₈-free rolling donors](../../../lower-bound/agent-b/2026-12-12-direct-rolling-rank9/README.md) and of every longer chain finished with that same block. For a chain instead ending in a cut K₉, peel those tiles by the reduction above. An initial Sulanke K₆ joined to a pentagon contains the forbidden block too. The existing nine-colour drawings remain valid. The exclusion concerns these lifts.

## Arbitrary ordinary Hajós joins of small nine-critical graphs

**Theorem.** Let P be built by ordinary Hajós joins of any finite list of nine-critical graphs of order at most 14. No lift of P as defined above is biplanar, even with pooled proxies. The join tree, its size and all edge and endpoint choices are arbitrary. One leaf can even be any graph already known to have no biplanar lift, for example the mixed 87-site parent. This result does not allow extra identifications between the operands. It is a restriction on the lift construction.

Here nine-critical means that every proper subgraph admits eight colours. Such a graph has minimum degree at least eight, since a vertex of degree at most seven could be coloured last. Its open neighbourhoods are distinct. In fact if one is contained in another, the corresponding vertices are nonadjacent and we could copy the second vertex's colour onto the deleted first vertex.

### What remains after deleting any one seed edge

For a seed G of order n let H be G with one edge removed. In the restriction of a lift to H, z and the r proxies used by its shadowed sites, each nonempty local group T costs

```text
c(T) = |N_H(T)| − |T| − 5
```

units of Euler slack relative to the cone over H. Here N is the union of open neighbourhoods. Indeed each proxy adds one vertex, its edge to z and at least |N_H(T)| old contacts, while z loses |T| old contacts. Thus the slack is at most 5n − 6 − e(H) − Σ c(T). This holds also when a proxy has other customers outside H.

For n = 12 or 13, [Gallai's minimum edge counts, Theorem 1 as stated by Kostochka and Yancey](https://kostochk.web.illinois.edu/docs/2016/cca14-y.pdf#page=2), are respectively 56 and 61. Hence e(H) ≥ 5n − 5, and a universal neighbour of H already violates Euler. Consider a local group T whose neighbourhood misses a nonempty set U = V(H) ∖ N_H(T). The sets T and U may intersect. There are no H edges from T to U.

If c(T) were negative, |T| + |U| ≥ n − 4. Both sizes are at most n − 7 by minimum degree in H, so both are at least three. Each then contains a vertex unaffected by the deletion, improving both upper bounds to n − 8, hence both lower bounds to four. Each now contains two unaffected vertices with distinct neighbourhoods of size at least eight. Their union has size at least nine. This gives |T|, |U| ≤ n − 9, contradicting the sum bound for n ≤ 13. All costs are therefore nonnegative, leaving the Euler violation in place.

For n = 11 the only seed is the six-clique joined to a pentagon. To see this, the complement has maximum degree two. A degree-one vertex and its neighbour in the complement give comparable old neighbourhoods, which is impossible. Nontrivial complement components are therefore cycles. Partitioning the complement into cliques must save exactly two colours compared with singleton classes. A triangle saves two and a longer cycle of length l saves floor(l/2). Deleting a vertex must preserve the two savings, so neither a triangle nor an even cycle works. Only one pentagon remains. The same degree-one observation excludes n = 10. Order nine gives K₉.

For the 11-site seed the cone over H has zero slack. All three types of deletion have nonnegative costs whenever the proxy misses at least one label, by the same neighbourhood argument. A universal outside neighbour is impossible. A hub deletion gives the forbidden terminal block above, and a spoke or rim deletion leaves an eight-clique. In the latter two cases some retained eight-clique must have at least two shadowed vertices, yet it has at most one vertex belonging to **any** zero-cost group. The finite check in [verify_join_seeds.py](verify_join_seeds.py) tests this directly for all 30 spoke and five rim cuts. It exhausts all groups with non-full neighbourhood by picking a missed vertex v and enumerating all nonempty subsets of V(H) ∖ N_H(v). Only zero-cost groups can occur, since a positive cost would exceed capacity. Thus each 11-site deletion also forbids a lift.

### The order-14 equality case

Here Gallai's bound gives e(G) ≥ 65. The upper bound on local slack after deleting one edge is

```text
65 − e(G) − Σ c(T).
```

We show that whenever a split exists this bound is zero. First we rule out a universal neighbour of H, including a proxy that sees the whole block. With such a neighbour, H plus that neighbour has e(G) − 1 + 14 ≥ 78 edges, the full capacity on 15 vertices. Thus e(G) = 65 and both layers are triangulations.

Use the equality clause in [Gallai's theorem, stated as Theorem 6 in Kostochka's survey](https://kostochk.web.illinois.edu/docs/2008/book06.pdf#page=7) with k = 9 and p = 5. The excess 2·65 − 8·14 is 18, equal to 5(9 − 5) − 2. Thus G is the join of three hubs forming a triangle and a member of the family D₆ in that survey. The latter has two disjoint anticomplete cliques A and B of sizes four and five. Two further nonadjacent vertices a,b both see A, and their neighbours in B partition B into two nonempty sets.

Both B and A ∪ {a} form five-cliques, each giving an eight-clique with the hubs. Unless the deleted edge joins two hubs, one eight-clique survives and the universal neighbour gives K₉. So write x,y for the two hubs that lose their edge. The new universal neighbour and the third hub, together with any of B, A ∪ {a}, A ∪ {b}, give a common seven-clique of x and y. No single layer can have an x–y path avoiding any one such clique.

For each of the eleven vertices v of D₆ the two spokes xv and yv must therefore lie on opposite layers, since a common seven-clique can be chosen to avoid v. Moreover, for any edge uv of D₆ a common seven-clique can avoid **both** ends. Use B for edges in A ∪ {a,b}, use A ∪ {a} for edges within B, and use A with the other letter for an edge from a or b to B. Consequently xu and xv must have the same layer. Otherwise the layer of uv has a three-edge path between x and y through u,v. By connectivity all eleven spokes from x lie on one layer. This leaves degree at most two for x in the other triangulation, impossible.

For a negative-cost group with non-full neighbourhood, the preceding size argument forces |T| = |U| = 5 and cost −1. In fact these are the only two possible configurations.

* If r = |T ∩ U| is positive, vertices of the intersection can see at most 4 + r old vertices in H. Minimum degree seven forces r ≥ 3. At r = 3 at least one vertex was unaffected by the deletion and needs eight neighbours. At r = 4 at least two were unaffected and would have identical neighbourhoods. Thus T = U and T is independent in H.
* If T and U are disjoint, write D for the four remaining vertices. D is a clique. Otherwise colour it with three colours and use five others on each of T and U, assigning distinct colours within each five-set and permuting one side to respect the at most one edge between them in G. This contradicts nine-criticality. In H at least four vertices of T see all of D and form a clique. Indeed every unaffected vertex in T must see all eight other sites of T ∪ D. If both deleted-edge endpoints are in T, each of them must still see all seven available vertices there. The proxy sees T ∪ D by definition of U, giving K₉ with an eight-clique, impossible.

Two distinct negative groups of the surviving type cannot coexist. They would be disjoint independent five-sets in H. Give each one colour, use four more on the remaining vertices and at most one fresh colour to restore the deleted edge. This contradicts χ(G) = 9.

When e(G) = 65 the equality structure above precludes any independent five-set in H. Even before deletion, G can be covered by three cliques, using A with a, B, and the hubs with b. A single deletion therefore leaves independence number at most four.

Therefore, when all proxy groups have non-full neighbourhoods, the total slack is at most zero. In an actual split equality forces both layers to be triangulations. As in the cut-clique argument, deleting z and then the pairwise nonadjacent proxies preserves connectivity on the old vertices. Moreover z must see an old site, since otherwise its neighbours are independent and it is incident to no triangular face.

### Peeling the join tree

Use the convention that joining disjoint graphs deletes an edge in each, identifies one endpoint of each into a common root and inserts an edge between the two other endpoints. No two old labels in a single operand become identical. In a tree with t ≥ 2 leaves the t − 1 joins delete just 2(t − 1) edges. Each leaf loses an original edge at its first join. Thus at least two leaves lose exactly one original edge each over the entire construction, even if later joins delete some of the inserted edges. Choose such a leaf among the small seeds, avoiding the optional exceptional leaf.

If this leaf has order 11, 12 or 13 the forbidden restriction above remains on its old labels. For orders nine and fourteen, use the contraction reduction. At its first join the contraction gives back precisely the other operand. The inserted edge becomes the deleted edge of that operand. All edges outside the leaf project bijectively at that stage. Each later join still deletes a genuine edge of the projected operand since it never deletes another internal leaf edge. The other operand is disjoint before the join, so the new bridge remains distinct and the same projection property continues. This gives a lift of a tree with one fewer leaf. Induct down to a single seed. For a single 14-site seed the extra old edge violates the saturated local bound obtained by deleting it. The other small seeds are already excluded. A single exceptional leaf is excluded by hypothesis.

### One more order for separate copies

With **singleton groups only**, the theorem extends to seeds of order at most 15. First, every one-edge deletion of a 15-site seed is either impossible in a lift or contractible by the same argument.

To see this, write m = e(G) ≥ 68 by Gallai. On the deleted graph H the cone has slack 70 − m. Each local shadow costs at least one since minimum degree in H is at least seven. If m ≥ 69, there can be at most one local shadow. With none the old sites are connected on both layers after deleting z, since the slack is at most one. With one shadow equality forces triangulations, and we can remove z and that shadow. In both cases z sees an old site.

If m = 68 and two local shadows occur, the same saturation and link argument works. With zero or one local shadow we have the cone over H as a subgraph, using the copy in place of its original when necessary. This cone is impossible. Gallai's equality case is now two hubs joined to D₇. The cliques A,B have sizes five and six. Again only deletion of the hub edge avoids K₉ in the cone. The same three choices of common seven-clique align all thirteen spokes from the first hub on one layer and all thirteen from the second on the other layer. Each hub has degree at most one on its sparse layer. Deleting that vertex and applying Euler shows a loss of at least two edges on **each** layer, but the total slack is two.

Second, a full 15-site seed has cone slack 69 − m, and each individual shadow costs at least two. Larger m fails the edge count. At m = 68 a literal eight-clique is guaranteed by the equality case. At m = 69 the following argument forces one as well. In either case the cone contains K₉.

**Lemma.** Every 15-vertex, 69-edge nine-critical graph G contains K₈.

Suppose otherwise. If G has an independent triple, deleting it leaves a 12-site graph needing at least eight colours with at most 45 edges, by minimum degree eight in G. A minimal obstruction to seven colours there must have ten, eleven or twelve vertices, since K₈ is forbidden and order nine is impossible by the degree-one complement argument. Gallai's minimum edge counts for these three orders are 40, 45 and 49. Each vertex outside the obstruction has degree at least five in the 12-site graph. For order ten this costs at least nine more edges and for order eleven at least five more. All cases exceed 45.

Thus the complement J is triangle-free with 36 edges. We need to find eight independent vertices in J. By [Gallai's decomposition, as stated before Theorem 6](https://kostochk.web.illinois.edu/docs/2008/book06.pdf#page=7), J is disconnected since 15 ≤ 2·9 − 2. No component has order 14. Otherwise the remaining isolate represents a universal vertex in G, leaving an eight-critical graph of order 14 whose complement is connected, again impossible by the same theorem.

Use the triangle-free bound of floor(s²/4) edges on s vertices. This follows by summing the inequality deg(u) + deg(v) ≤ s over edges and applying Cauchy–Schwarz. If all components have order at most eleven, the sum of these bounds is at most floor((11² + 4²)/4) = 34 by convexity. A component of order 12 or 13 leaves only isolates, since J is triangle-free and degree one contradicts neighbourhood incomparability in G. Thus one component on 12 or 13 sites has all 36 edges. In the 12-site case equality in the triangle-free bound forces degree six throughout. A neighbourhood and the three isolates suffice.

For 13 sites a bipartite component would suffice as well. In the other case take a shortest odd cycle of length l. It is induced, and every outside vertex sees at most floor(l/2) of its sites. For l = 7,9,11,13 the edge bound

```text
l + (13 − l) floor(l/2) + floor((13 − l)²/4)
```

is at most 34. Thus l = 5. The eight remaining vertices have at least 15 internal edges and at least 15 edges to the pentagon. They induce a bipartite graph, since the same shortest-cycle bound on eight vertices gives at most 13 edges if nonbipartite. Its sides have sizes 4,4 or 5,3 with at most one cross edge missing. Take the larger side and a vertex on the other side that sees all of it and has two contacts on the pentagon. Such a vertex exists since at most one of the eight has fewer than two pentagon contacts. Its two contacts are nonadjacent and both avoid the whole larger side by triangle-freeness. They give at least six independent vertices there, and the two isolates finish the proof.

### A single seed at order 16

Even a single 16-site nine-critical parent has no biplanar lift with separate proxies. This statement does not cover join trees with multiple order-16 seeds.

Write m for its edge count. Gallai gives m ≥ 70. The cone has slack 74 − m, and each shadow costs at least two. We may take m ≤ 74. In this range there must be an eight-clique. Otherwise the independent-triple argument above leaves 13 sites needing at least eight colours, with at most 50 edges and minimum degree at least five. For an eight-critical subgraph of order 10, 11, 12 or 13 the respective edge minima are 40, 45, 49 and 52. Counting five degrees at each remaining vertex, discounting possible edges among them once, raises the respective minima to 52, 54, 54 and 52. Thus the complement is triangle-free. Gallai's decomposition again makes it disconnected. With at least 46 edges it must have a component on 14 or 15 vertices, since floor((13² + 3²)/4) = 44. The others are isolates. The large component has a vertex of degree at least seven, whose independent neighbourhood together with an isolate contradicts the absence of K₈.

Two shadows are required on that clique. Only m = 70 has the necessary slack. Gallai's equality case then gives a single hub joined to D₈. As before B and A ∪ {a} give two eight-cliques with only the hub in common. They require at least three shadows in total, which is too expensive.

### Labelled challenge to the proof

The checker independently reads [Agent A's critical-bank packet](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/df42965e) at its recorded SHA-256. Pinning a literal eight-clique to eight distinct colours loses no possible eight-colouring. The checker searches all remaining choices, checks the nine-words and every deletion eight-word, and computes the minimum local proxy cost after each cut.

| Input coverage | Count |
| --- | ---: |
| Cuts of 12- and 13-vertex seeds | 679 |
| Hub, spoke and rim cuts of the 11-vertex seed | 15 + 30 + 5 |
| Cuts with minimum cost 0, 1 and 2 respectively | 17, 424, 288 |

The finite tests check the named seeds. The argument using the edge minima covers the unenumerated seeds of these orders as well. The checker also constructs each equality model using all nontrivial sizes of the split of B. The four labelled order-14 models give 248 clique failures and 12 spoke failures under a universal neighbour after one deletion. The five order-15 models give 335 and five respectively. Some models are isomorphic.

## Replay

Run `python -S verify_shadows.py` and `python -S verify_join_seeds.py` here. Both use only the standard library. The first reads the archived original pages, verifies the 91/521 edge reconstruction, and checks the two central sets, the cut-clique counts and the six terminal block maps. The second checks the twelve seeds and all 729 deletions. The contraction arguments apply to whole families and are proved above.
