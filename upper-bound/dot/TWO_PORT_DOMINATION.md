# Two-port domination at eleven colors

29 December 2026. This is an arbitrary-order observation for the bootstrap quotient; no reliance on the maximum degree of the two ports.

Let G be biplanar, a,b any distinct vertices, and A⊆(N_G(a)∪N_G(b))−{a,b}. Then G[A] is 10-colorable. For every nonempty W⊆A, the original induced graph on W∪{a,b} has at least |W| edges joining W to the two ports. Biplanar Euler (order |W|+2≥3) gives

    e_G(W) + |W| ≤ 6(|W|+2)−12 = 6|W|,
    so e_G(W)≤5|W|.

If A were not 10-colorable, take a minimal non-10-colorable induced W. It has minimum degree ≥10, hence all degrees exactly 10 by the edge bound. Brooks gives a 10-coloring unless it is K11, impossible because biplanar graphs have no K9. This proves the lemma.

**One extra nonneighbor is permitted.** If A contains at most one vertex missing both a,b rather than none, the same argument gives e_G(W)≤5|W|+1. Take an 11-critical subgraph W if it is not 10-colorable. Kostochka–Yancey (k=11) gives e(W)≥5.4|W|−4.4. Thus |W|≤13. For 11≤|W|≤13, a non-11-clique K9-free graph cannot need 11 colors: any matching of size |W|−10 in the complement would give a 10-coloring by its pairs and singletons. Therefore a maximal complement matching has size ≤|W|−11, and its unmatched vertices form a clique of size at least 22−|W|≥9, impossible. (For |W|<11 trivial.) This is a bounded defect argument covering all graph orders, not an order frontier.

## Corollary for the one-pair quotient

Merge a nonadjacent pair a,b in G−D to p, and assume Q is not 11-colorable. Any minimal non-11-colorable induced subgraph F containing p has the property that its nonneighbors B=V(F)−(N_F(p)∪{p}) cannot be independent and cannot have a one-vertex cover. Indeed, if B is independent, color N_F(p) with 10 colors using the first lemma, and B∪{p} with the eleventh. If every edge in B meets z, add z to the 10-colorable part using the one-extra lemma; the rest together with p is independent. In particular B contains either a triangle or two disjoint edges (the standard characterization of graphs with vertex cover at most 1). A universal merged port is impossible even if the quotient has no planar split.

More generally, for a merged group of p_0 original independent ports and a candidate 11-critical W meeting their union-of-neighborhoods except r vertices, Euler gives e(W)≤5|W|+6p_0−12+r, hence KY implies |W|≤15p_0−19+2.5r whenever the Euler bound applies. This finite envelope is independent of the size of the ambient graph.

The useful structural implication is that a stubborn single-pair core necessarily has **at least two independent edge constraints away from the merged port**. Its nonneighbors are outside original pair neighborhoods, so any attempted global propagation through the port needs a further repair there. Not sufficient alone for universal occurrence.

## Strengthening: four missed vertices permitted, so nonneighbors need vertex cover at least five

For ordinary biplanar G, the above two-neighborhood lemma actually permits **four** arbitrary vertices missing both ports. Suppose an 11-critical subgraph W of that augmented set exists, with n=|W|. Euler gives e(W)≤5n+4. KY gives e(W)≥5.4n−4.4, hence n≤21. This is an analytical local envelope, not a graph-order search. For n=11,12 use the clique/matching argument above. For 13≤n≤21, invoke Gallai's exact small-order critical-edge theorem: when n=k+s with 2≤s≤k−1, e≥binom(n,2)−(s²+1), with equality only the join of K_{k−s−1} and the Dirac class D_{s+1}. See [Picasarri-Arrieta and Stiebitz, arXiv:2310.03584](https://arxiv.org/abs/2310.03584) for the statement and generalization of this classical graph result. At k=11 the lower bounds for n=13,..,21 are 73,81,88,94,99,103,106,108,109. Upper bounds 5n+4 are 69,74,79,84,89,94,99,104,109. All strict contradictions except n=21 equality. There W would be a Dirac 11-critical graph, which contains K10 (the k−1 clique in the Dirac construction), impossible for biplanar W.

Equivalently one may use the stronger [Kostochka–Yancey non-Ore theorem](https://arxiv.org/abs/1408.0846), which for k=11 gives e≥5.4n−3.4, reducing the envelope to n≤18. Every k-Ore graph contains K_{k−1} avoiding any specified vertex by induction on the Ore composition (as used in [rStation paper57](https://rstation.ai/problems/earth_moon/papers/57/v1)), so our W is non-Ore. Either proof gives all-order 10-colorability of the union-neighborhoods plus four arbitrary vertices.

Therefore in the stubborn single-pair critical quotient F, B=nonneighbors of the port p has **vertex cover number ≥5**, since a cover of size≤4 can be absorbed into the 10-colorable neighbor set and p plus the independent remainder assigned color 11. This substantially strengthens the earlier one-cover threshold and guarantees at least three disjoint edges (maximal matching endpoints cover B), independent of ambient order. It is still a necessary condition, not a universal occurrence theorem.

One further consequence of Gallai's same small-order bound: a biplanar 11-critical graph must have at least 21 vertices. For n=13..19 the lower bounds above exceed 6n−12; at n=20 equality at 108 would force K10 via the equality form (K1 joined to a Dirac 10-critical graph). Thus a one-pair quotient on at most 21 vertices is automatically 11-colorable: remove the merged vertex, color the original biplanar remainder with ten, and give the port the eleventh. This is a terminal certificate for arbitrary-size deletions, not a new finite order study. In a persistent critical quotient the original nonport 11-critical subgraph therefore has ≥21 vertices.
