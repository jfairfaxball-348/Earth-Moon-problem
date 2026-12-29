# Exact SCC criterion for rainbow list locks

29 Dec 2026, 23:08 UTC. This is a critical-coloring constraint of arbitrary interface order, not a finite graph-order exclusion. It can be used with an actual coloring of G−x where x has degree 11 and G is a minimum non-11-colorable graph.

## General theorem

Let J be any graph on a finite vertex set V. Use V itself as the palette, with lists L(v) containing the distinct baseline color v. Define allowed digraph D: arc v→u iff u∈L(v); include loops. Suppose L(v)⊆N_J[v] for every v. Then the following are equivalent:

1. Every proper L-coloring of J is injective (rainbow).
2. For every distinct v,w and c, if v→c and w→c, and c can reach at least one of v,w in D, then vw is an edge of J.
3. For each c, every incoming neighbor v in the SCC of c is adjacent to every other incoming neighbor w≠v of c.

Equivalence 2↔3 follows because v→c implies a path back is exactly membership in the same SCC.

**Necessity of the local-neighborhood premise:** if some nonneighbor u≠v is in L(v), recolor only v from its baseline label to u. That is an immediate proper noninjective coloring. So the premise is automatic in a rainbow-locked instance.

Proof 1⇒2: Suppose v,w are nonadjacent and both allowed color c. Then c≠v,w by the premise. Without loss, take a shortest directed path from c to {v,w} (it exists if c can reach either). It ends at v or w, has no internal target among v,w, and is simple. Assign v and w color c; shift each color along the path by assigning each nonterminal path vertex the label of its successor. Keep every other vertex at its baseline color. Every assignment is allowed. Only c is repeated, exactly on the nonadjacent pair v,w. Thus proper, not injective.

Proof 2⇒1: A proper noninjective coloring gives a functional digraph of chosen arcs, one outgoing arc per vertex. At least one functional component has a nonempty in-tree feeding into its directed cycle (otherwise all components cycles and coloring injective). At a cycle vertex c with an incoming tree edge w→c, let v→c be its cycle predecessor, allowing v=c if a loop. Both v,w have color c and so are nonadjacent because the coloring is proper. The cycle gives a path c→...→v, contradicting 2. This proves the characterization including colorings with many repetitions, by a certificate with only one repeated color.

## Application to a critical degree-11 root

Let G be non-11-colorable and G−x 11-colorable, d_G(x)=11. Fix any proper coloring of G−x and name its eleven colors by the eleven rainbow vertices N=N_G(x). For J=G[N], set L(v) to the colors missing among G-neighbors outside N∪{x}. Every proper L-coloring must remain rainbow or it extends to x, so L(v)⊆N_J[v] and the exact SCC condition holds. The allowed arc v→u, u≠v, corresponds to adjacent root neighbor u being the unique neighbor of its color for v in G−x. The number of missing outgoing arcs among actual J-neighbors is at most d_G(v)−11, since G−x has d_G(v)−1 neighbors and must see all ten colors other than its own (otherwise recolor v to break rainbow). In particular a degree-11 neighbor has all arcs; degree-12 has at most one missing arc.

Thus in each SCC, at each vertex c, its internal in-neighbors are a clique and are completely adjacent to every external in-neighbor of c. In any sink SCC, all exterior edges from a low vertex must be missing outgoing arcs, so a degree-11 member has no outside J-neighbor and a degree-12 member at most one. This is much stronger than mutual-arc triangle checks: an arbitrarily long directed path makes the same recoloring possible. In a critical graph the condition holds for EVERY exterior coloring.

No universal occurrence theorem yet. The next step is to apply this exact lock structure to the two cyclic link partitions, including high vertices with multiple missing arcs, and integrate it with the monotone bootstrap barrier. The root-size 11 interface is bounded but the coloring/path theorem and the obstruction it expresses do not depend on graph order.
