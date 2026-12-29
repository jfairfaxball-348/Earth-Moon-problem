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
