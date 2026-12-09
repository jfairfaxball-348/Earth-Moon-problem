# Zero excess on a three-vertex twin core

In a minimum-order counterexample to biplanar eleven-colourability, a **heavy proper K4 endblock is impossible if its eight common high neighbours all have degree 12**. For a heavy **whole K3 component** with all nine common high neighbours of degree 12, their induced graph is necessarily **K4 disjoint union K5**. The latter boundary survives the local biplanarity and list checks. These are necessary local results, not an improvement of the universal bound.

## List test

The three low twins form a clique T, with nine common outside neighbours W. For a proper K4, W=A∪{z}, where A has the eight high sites and z is the degree-11 cut vertex. In a whole K3, W=A. Because a repeated exterior colour on W would let T extend, use the [greedy list-capacity obstruction](../2026-12-09-four-twin-support-profiles/): after fixing colours outside T∪S, the list at v in S has size at least

    b_S(v) = 2 + d_{G[S]}(v) + 1[v = z].

Here use S=W, or additionally S=A with no cut site to keep its colour fixed. Each list exceeds the degree in S. If a nonadjacent pair shares one available colour, precolour it and greedily complete S and T. Thus every colour's available sites form a clique in S. For every subset U of S, using the *same* lists formed with S,

    Σ_{v∈U} b_S(v) ≤ 11 ω(G[U]).

Also ω(W)≤5 (otherwise T gives K9). The tests use no condition on the degrees of vertices elsewhere and no numerical oracle.

## Complete finite scope

[verify.cpp](verify.cpp) generates representatives on one through eight vertices: for every graph of order n−1, attach the new vertex to each of the 2^(n−1) subsets. Canonicalisation takes the least adjacency bit word over all permutations having nondecreasing degrees, exhaustively permuting within tied degree classes. Isomorphic graphs have the same canonical word; equal canonical words give the same labelled graph. This is a complete self-contained generation, not an assumed graph atlas.

- For a proper K4, 9 of the 12,346 order-eight A classes survive all A tests. Attach z to every subset in these nine classes and apply the W tests with the extra unit on z. **Zero of 2,304** extensions survive.
- For a whole K3, extend every order-eight class by all 256 subsets and apply the W tests with no extra unit. Of **3,160,576** tested presentations, just three survive. All three are different presentations of K4 disjoint union K5. Keeping the attaching vertex distinguished can give several presentations of the same unmarked graph.

This finite certificate is a deterministic enumeration of an actual 8/9-site boundary condition, not a census of critical graphs or a SAT status. Run without disabling assertions:

    c++ -std=c++17 -O3 verify.cpp -o /tmp/three-twin-check
    /tmp/three-twin-check
    python verify-control.py

The [12/46 control](whole-k3-zero-native.json) is the join of T=K3 with K4 disjoint union K5, drawn in two planar layers and requiring exactly eight colours. Its W lists at demanded sizes five on K4 and six on K5 can use disjoint common palettes, fitting eleven everywhere. The control does not have degree-12 exterior sites or an eleven-colour-critical exterior. Its purpose is to show the remaining boundary survives these local geometry and list tests. To progress, exploit which actual vertices outside W block the remaining colours, rather than rerunning the same local catalogue.

## A rigid exterior in the surviving whole-triangle case

The local survivor forces more in a genuine minimum counterexample than its 12-site drawing shows. Let W₄ and W₅ be its two high cliques, let X=G−(T∪W), and let Uᵢ be the neighbours of Wᵢ in X. Fix **any** proper eleven-colouring of X. The sites in W₄ each have exactly six exterior neighbours and hence lists of size at least five; the sites in W₅ each have exactly five exterior neighbours and lists of size at least six. Since the cliques are anticomplete to one another, the two unions of their lists must be disjoint: any shared colour can be preassigned to a pair and the rest greedily completed, then T extended. Consequently these list unions have sizes exactly five and six and partition the eleven colours. Every site of each clique has precisely that clique's list, so each site of W₄ sees the six opposite colours at its exterior neighbours, and each site of W₅ sees the five opposite colours.

It follows that **U₄ and U₅ are disjoint**, and any cross pair a∈U₄,b∈U₅ is coloured differently in **every** proper eleven-colouring of X. In particular, a nonadjacent cross pair cannot have paths through T∪W on both pages (with every internal vertex deleted): the two planar contractions would show X/(a=b) biplanar, contradicting minimal order and this palette rigidity. This is an exterior route obstruction through a region that includes degree-12 sites; it is stronger there than testing only paths through T. The next proof obligation is to make the two exterior neighbourhoods and the two actual page embeddings force such a cross route or another list conflict.


### Thirty necessary bichromatic connections

In this same exterior, write P₅ for the six-colour palette seen by W₄, and P₄ for the five-colour palette seen by W₅. For each (i,j)∈P₅×P₄, all sites of colour i in U₄ and all sites of colour j in U₅ belong to **one** connected component of X induced by colours i,j. The two sets of sites are nonempty. If any cross pair were in different components, swapping i and j in the component on one side would give a proper exterior colouring with a shared colour on the two outside sets, forbidden by the list argument. The same argument for every cross pair puts all the specified sites in a single component.

Let Y be the union of these 30 bichromatic components, counting every vertex just once. Their edge sets are disjoint by their colour pairs and Y is bipartite across the two palettes. Each site of U₄ is in five of the components, each site of U₅ in six, and every other vertex of Y is in at least one. Counting edges of connected graphs and then using planar bipartite Euler in the two pages gives
`5|U₄|+6|U₅|+|V(Y)−(U₄∪U₅)|−30 ≤ e(Y) ≤ 4|V(Y)|−8`.
In particular `|U₄|+2|U₅|−22 ≤ 3|V(Y)−(U₄∪U₅)|`. This does not assume a two-colour path stays in one page. The bound is useful only if the extra exterior sites can also be controlled; it is not itself a contradiction.


### At least seven forbidden cross pairs

The actual bipartite subgraph with sides W₄∪U₅ and W₅∪U₄ retains all 24 edges from W₄ to U₄, all 25 from W₅ to U₅, and the edges between U₄ and U₅. Bipartite Euler on the two pages gives
`e(U₄,U₅)≤4(|U₄|+|U₅|)−21`.
Its number of missing cross pairs is therefore at least `(|U₄|−4)(|U₅|−4)+5 ≥ 7`, since the two outside sets have sizes at least six and five. None of these missing pairs may have interior paths through T∪W on both pages. In particular the two pages cannot both be connected on T∪W while **every** exterior site in U₄ or U₅ uses both pages to meet that region. If both pages are disconnected on the region, their components through any fixed vertex of T cover the region, because that vertex is universal there. The exclusive parts must be anticomplete (no path joins them on either page inside the region), hence belong to opposite W cliques and exclude all of T. Each misses at most two sites: otherwise the three sites of T and three missed sites yield a K₃,₃ on the opposite page. Thus in the two-disconnected case there are giant components of size at least ten on each page, with small exclusive parts in opposite W cliques.
