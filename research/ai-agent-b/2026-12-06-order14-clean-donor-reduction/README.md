# Only two saturated geometries remain at clean donor order fourteen

The preceding [small-donor theorem](../2026-12-06-clean-nine-donors-through13/README.md)
reduces order fourteen to (K_3ee H), with (H) a six-critical
graph on eleven vertices with connected complement. The present
result reduces it further to just two labelled saturated tiles
on fifteen vertices. **Their biplanarity is not decided here.**

Write (m=|E(H)|). The bare clean cone has deficit (29-m),
and (mge29) by the
[Kostochka–Yancey bound](https://arxiv.org/abs/1209.1050).
Only independent groups inside (H) can refund any deficit.
As in the [refund lemma](../2026-12-06-clean-k4-five-critical/README.md),
two unaffected vertices with distinct neighbourhoods show
that every such group of size (sge4) refunds at most (s-4).
In (H) after at most one edge deletion no independent set can
have size six: two unaffected members would both have degree
at least five and could only see the same five outside
neighbours. A refund therefore requires a five-vertex group
and returns at most one unit. There cannot be two disjoint
five-vertex groups: they plus one leftover vertex would give
three colours after deletion, and even restoring the one edge
would give at most four, not six. Thus (mle30).

## Thirty edges give no donor

At (m=30) a five-vertex independent group in the clean factor
is required. If the group was independent in the original
factor, its six-vertex complement must have chromatic number
at least five. That demands ten internal edges on the complement
and at least 25 incident edges on the group, exceeding 30.

So the deleted edge must join two members (x,y) of the
five-vertex group, and that is its sole original edge. The
complement has chromatic number at least four. The old graph
has at least 24 edges incident with the group, by summing its
five minimum degrees and subtracting the one internal edge.
At (m=30) equality is forced: the complement is a (K_4)
plus two isolated vertices, and (x,y) both had degree five.

In every proper four-colouring of the complement, both (x)
and (y) must see all four colours. Otherwise one can give
one endpoint a missing colour and the other endpoint and the
three independent group members the fifth colour. This would
be a five-colouring of the whole factor. Because the two
isolates can be coloured arbitrarily, both (x,y) must
therefore see all four actual (K_4) vertices. Together
with their own edge this forms a proper (K_6) subgraph,
contradicting vertex-criticality at order eleven.

## Twenty-nine edges leave exactly two tile candidates

At (m=29), equality holds in the
[Kostochka–Yancey extremal theorem](https://kostochk.web.illinois.edu/docs/submit/cca18y.pdf).
A minimally edge-critical spanning factor must retain all
29 edges by the same lower bound, so the equality theorem
applies. The eleven-vertex factor is an Ore composition of
two (K_6) copies. Its two forms split the five incident edges
of the split vertex into parts (1+4) or (2+3).

Both forms have independence number two and contain two
vertex-disjoint (K_5) subgraphs (one from the edge side,
one from the split side). If an original edge is deleted
anywhere other than between two vertices of the universal
(K_3), the clean donor still has an old (K_8). Since the
original independence number is two, every local independent
group has size at most three and can cost zero only if it
contains both endpoints of the deleted edge. Thus one
independent neutral group is the most that can be selected.
An old (K_8) with at most one selected vertex gives a
literal (K_9) with the apex, replacing that vertex by its
shadow if necessary. This cannot be biplanar.

The only candidate deletion is between two universal vertices.
After it, the independence number is still two and every
group costs strictly positive deficit, because the minimum
degree remains eight. So there are no shadows. The two
remaining saturated geometries are exactly
(K_2eeoverline{K_2}ee H) for the two splits above.
The checker reconstructs their labelled 78 edges and verifies
they have no literal (K_9). They require a separate planar
split decision, not the clique obstruction alone.

Run `python3 verify.py` to emit and verify both exact edge lists.
