# Light clique boundaries force smaller critical graphs with one added star

This is an all-order necessary condition for a minimum-order biplanar counterexample G to eleven-colourability. It uses the [light-clique list argument](../2026-12-09-light-low-core-star-reduction/) and the [audited Kostochka–Yancey inequality](../2026-12-09-two-page-low-reduction/). It does not assert that the smaller graphs are biplanar; in fact they cannot be.

Let T be the noncut core of a clique endblock of a low component C, or let T=C be a whole low clique. Suppose two sites x,y∈T have unequal exterior neighbour sets. Write X=G−T and A=N_X(x)−N_X(y), B=N_X(y)−N_X(x). These sets have the same positive size. Both consist of high vertices: a proper clique endblock has the same single low cut neighbour at every noncut site, and a whole clique has no other low neighbours.

In every proper eleven-colouring of X the exterior neighbourhoods are rainbow and their palettes coincide. Otherwise T can be coloured greedily: place any vertex with at least |T| available colours last, or, if all lists have length |T|−1 but two differ, colour one with a colour absent from the other and place the latter last. Thus every colour on A appears exactly once on B and vice versa.

## Compression and peeling

Fix a source a∈A and add all missing edges from a to B in X. The graph Xₐ now has chromatic number exactly twelve: it forbids a's required match, and a fresh colour for a in a proper eleven-colouring of X suffices. Pick any 12-critical subgraph K of Xₐ. It contains a and at least one added edge; otherwise its underlying graph is a smaller biplanar counterexample.

**K avoids the entire low component C, not only T.** If a low v∈C lies in K, no added edge touches v, so d_K(v)≥11=d_G(v) requires all its original neighbours to lie in K. By iterating along a low path toward T, this would place a site of T in K, impossible. In fact any low component other than C is either retained in full or avoided in full. For computation, take G−C, add the same star, and repeatedly peel vertices of current degree at most 10; K lies entirely in the surviving core. This statement also covers the symmetric star from any b∈B.

## Quantitative obligations

Put n_K=|V(K)|, let t be the number of added edges actually used in K, and put

```
D₀ = 6 n_K − 12 − (|E(K)| − t).
```

The old edges of K are biplanar, so D₀≥0. Also K has no K11: a K11 using its added edges would retain K10 on deleting the common source, an impossibility already in the old biplanar graph. A K11 not using added edges is equally impossible. Thus K is not 12-Ore. Kostochka–Yancey gives 22|E(K)|≥130 n_K−86 and therefore

```
n_K ≥ 89 + 11 D₀ − 11t.
```

In particular for a **singleton neighbour difference**, t=1 and deleting **all of C**, adding the one demanded edge, and taking the 11-core must leave at least 78 vertices. If |A| is larger the source-specific weaker threshold is 89−11|A|; the stronger inequality applies with the actual t and inherited deficit of K.

There is a cut version for low-deficit analysis. Let W=V(K), P=V(G)−W, and σ=22|E(G)|−130|V(G)|+86. Because |E(K)|≤|E(G[W])|+t, the same density lower bound for K gives

```
number of G-edges incident to P ≤ 65|P|/11 + t + σ/22.
```

Equivalently, writing δ(v)=d_G(v)−11, the deleted complement must span at least 56|P|/11 + Σ_{v∈P}δ(v) − t − σ/22 edges. It is not valid to substitute P=C in this cut bound: the unknown critical subgraph can omit further vertices, and they matter to the induced edge count. The core test and this cut bound are necessary, not sufficient, and no arbitrary-order closure is claimed.

## Reusable one-omission case

For any all-low clique T, even if it is not an endblock, suppose its equal-sized exterior neighbourhoods are each a common universe U minus one site. The omitted sites all have the same colour in every exterior eleven-colouring by the same rainbow-palette argument. No pair of them can have a path through T on either page, since contracting that path can add their inequality edge in a smaller biplanar exterior. One of the two pages of T is connected (the pages are complementary on the clique), so all but at most one omitted site must have all its contacts on the opposite page. Three or more different omissions would give two such sites sharing a neighbour in a third omission class, impossible. Thus the whole boundary has at most two omission classes. This is the general form of the [domination reduction](../2026-12-09-mixed-core-reduction/); high-terminal hypotheses are needed for peeling C, not for the one-omission claim.

## Both pages connected: two-colour residual interfaces have a rigid normal form

Now let T be any all-low clique with both page restrictions connected. Its footprint at an outside site a is N_G(a)∩T. Call a boundary site partial when its footprint is nonempty and proper. Every partial site is **pure**. If a had contacts in both pages, choose x in its footprint and y outside. The light palette equality requires a's colour on the opposite difference set N_X(y)−N_X(x). But contract T to a separately in both pages, using its available attachment in each. In the smaller exterior this adds edges from a to all opposite-difference sites, since each attaches on at least one page. Retain every original exterior edge. This smaller biplanar graph admits eleven colours, forbidding the required match, a contradiction.

A second conclusion applies without assuming just two residual colours: **if distinct partial sites a,b are forced equal in every eleven-colouring of X, their footprints are complements and their pure pages are opposite**. They cannot share a pure page: a path through its connected T adds the forbidden inequality there. Now contract T to a in a's page and to b in b's page, add the resulting stars and retain the original exterior edges. In the smaller biplanar graph neither any red-attaching nor any blue-attaching site other than a,b can take their shared hue. That hue still appears in every T-neighbourhood by palette equality. Thus the footprints cover T, and they are disjoint by rainbowness.

Suppose in particular each vertex of T has exactly two partial neighbours, as would be required for a hypothetical low K6 with four common sites. The common sites consume their distinct colours, leaving two residual hues, both used in each T-neighbourhood. Define J on the partial sites, joining two whenever they share a T-neighbour or are adjacent in G. In every proper eleven-colouring of X, J uses those same two residual hues. Thus it is bipartite; its same-side pairs in any connected component are forced equal, and it has no isolated vertices.

- If J is **connected**, each bipartition part must have at least two vertices (one alone would have full footprint), and can have at most two (any forced-equal pair must have opposite pure pages). Hence J has exactly four vertices, two per part, and each part consists of two complementary footprints on opposite pages.
- If J is **disconnected**, every component has just two sites, with identical footprints. Otherwise a part in a larger component contains two forced-equal sites, whose complementary footprints already cover T. At every low vertex the other partial site shares a footprint vertex with one of them, so belongs to that same component, a contradiction. The common footprints of the pairs partition T. Each pair must span opposite pure pages, except that exactly two components may consist of a same-page pair on each of the opposite pages. To see this, a monochromatic-page pair in J excludes any partial site of that page in another component: making that other site the single contraction root on the page would forbid its colour at both endpoints of the pair, which need both residual colours. Thus every other pair would have to lie wholly on the opposite page, and there can be at most one such pair there.

This reduces the actual neighbourhood shapes in the maximal-common-support K6 case when its two pages are connected. It does not show that every light K6 has that maximal support or that both core pages are connected.

## Exterior colour saturation and a Kempe-tree cost

These conclusions hold for every all-low clique T, with no connectivity requirement on either page. Write r=|T|, k=12−r, U=N(T)−T, and m=|U|. Every eleven-colouring of X=G−T uses exactly k colours on U, each realised exactly once in each core neighbourhood.

A partial site a sees **all ten other colours in X**. If it could use another boundary hue, that hue would repeat at any core site a meets. If it could use a spare hue (one of the r−1 colours absent from the boundary), some core sites would see that hue and others would not. Both results contradict the palette property. In particular d_G(a) ≥ 10+|N_T(a)|: a degree-12 site can have at most two partial contacts. With q(a)=d_G(a)−12 this gives, for W the full common support,

```
r(k-|W|) ≤ 2|U−W| + Σ_{a∈U−W} q(a).
```

For a boundary hue i and spare hue j, all boundary sites of colour i belong to the same bichromatic component of X. Otherwise swapping i,j in a component containing only some of them would create some core neighbourhoods with the spare hue while others retain the old hue. The footprints of a single boundary colour are disjoint and cover T, making this argument independent of the chosen exterior colouring. For two boundary hues i,i' a corresponding switch shows that any opposite-hued sites that share a core neighbour lie in the same (i,i') component.

For each of the k(r−1) boundary–spare pairs take a tree spanning the boundary sites of that boundary hue (a singleton tree is allowed). Distinct pairs use disjoint edge sets. Write h for the number of unmarked vertices in their union, where only the sites of U are marked. The total number of tree edges is at least (r−1)(m−k)+h, counting each marked site once for its pair with each spare hue. Form a bipartite subgraph with T on the spare side and retain all rk contacts to U; the trees are bipartite between the original boundary and spare colour sets. The planar bipartite edge bound in each page gives

```
(r−5)m + 20 − 5r ≤ 3h.
```

No common layer was assumed for a Kempe tree, and its helper vertices may be reused across different hue pairs. This is an exterior cost, not yet a global contradiction.
