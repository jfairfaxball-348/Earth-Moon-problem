# Whole heavy low pentagons need excess 17 and a support degree at least 15

Let G be a smallest biplanar counterexample to eleven-colourability. Suppose a whole degree-11 component T is a five-cycle, fully joined to nine outside sites A. Set q(v)=d(v)−12. The conclusions are

```
sum over v in A of min(q(v),4) >= 17,
max over v in A of d(v) >= 15.
```

These are necessary restrictions on the whole heavy-pentagon case, not a universal colouring result. This uses the [rainbow-slot inequality](../2026-12-09-rainbow-support-surplus/) and [contact-profile geometry](../2026-12-09-heavy-pentagon-equality/).

## Geometric restrictions

For a site a on A, its box is the Cartesian product of the sets of page-i components of the five-cycle that a contacts, i=0,1. Any two sites with overlapping boxes must be adjacent: on both pages they route through T and every low vertex of T sees the pair. Nonedges therefore have disjoint boxes.

1. If A contains a K6 there cannot be two other sites anticomplete to that clique. The [six-plus-two replay](verify-k6-and-two.py) considers all four page-split symmetries of the cycle. It sorts six clique masks and two anticomplete-site masks independently; the ninth site is unrestricted. Every paired conflict involving that ninth site and the clique demands a real edge. Six demands immediately make a K9 with an edge of T. Otherwise the checker tries both ownerships of every required edge (the clique and all demanded edges); no other A-edges are required. All pruning tests are necessary: bipartite Euler loads and penalty, absence of K3,3 in the bare spokes, the box test for the stated nonedges, or exact page nonplanarity. The first candidate counts are 70,315 / 41,829 / 46,397 / 14,295; of these, 55 / 37 / 59 / 13 have two planar spoke-and-cycle pages. None fits the required edges. The replay uses NetworkX for bare planarity and checks the subdivision returned at each rejected edge addition independently by suppression and adjacency.
2. A cannot be partitioned into anticomplete sets of sizes five and four. The [five-by-four replay](verify-five-four.py) needs no internal support edges: the four split types leave 0 / 0 / 9 / 9 profiles after the same filters. For each, already at least one bare page contains an explicitly checked Kuratowski subdivision.

A separate native planarity kernel reproduced these counts and the negative extension outcome. The provided replays need only Python and NetworkX.

## Consequences for the critical graph

Write S for the safe sites (q≤3), b=|A−S|, and κ for the sum over u∈S of |N_S[u]|−ω(G[N_S[u]]). The prior inequality gives truncated excess at least 27+b+κ−2ω(G[S]). If the clique number of G[S] is at most five, this is at least 17. Otherwise let C be a safe K6. By item 1, at least two sites outside C meet C. At least 2−b such sites are safe. Each edge from C to S−C increases κ at its endpoint in C by at least one: the closed neighbourhood there has size six plus its extra neighbours and cannot contain a clique of order seven, since all of A joins an edge of T. Hence b+κ≥2 and the same lower bound 17 follows.

If every site has degree at most 14, all nine are safe and each lacks at most one of its permitted colour slots: d_S(u)+3 possible slots before excluding any, and at least d_S(u)+4−q available. (Equivalently, there are one's own, one's neighbour slots, and two spare colours.) The two-spare lemma from the rainbow analysis therefore forces A to be two disjoint cliques, both of sizes at most six. The only sizes are 6+3 and 5+4; item 1 excludes the former and item 2 the latter. Thus a degree of at least 15 is necessary. The result does not apply to a proper five-cycle endblock.
