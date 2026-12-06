# Order-fifteen clean selective-shadow donors: a narrow residue

**Theorem.** A clean nine-vertex-critical donor on fifteen labels
cannot give a biplanar selective-shadow lift. The proof uses the
[published 13-vertex 7-critical census](https://rstation.ai/problems/earth_moon/papers/97)
and the [false-twin clique obstruction](https://rstation.ai/problems/earth_moon/papers/56).
No overall chromatic lower bound or arbitrary lift rule is claimed.

The construction and accounting come from the
[clean donor catalogue](../2026-12-06-clean-shadow-catalogue/README.md)
and [refund bound](../2026-12-06-clean-k4-five-critical/README.md).
At order 15, if there are u ≤ 3 universal vertices, each possible
refunding group lies in the remainder H. For size s ≥ 4 its refund
is at most min(3,s−4), and groups of size at most three never
have positive refund. The total is at most 3(15−u)/7.

## Gallai splits

With u=0, the only possible split at order 15 is three 5-cycles,
giving 90 old edges. A clean cone on 16 labels already has 104 edges,
so its deficit 20 cannot be refunded.

With u=1, there are either two factors of chromatic number four
on seven labels each, or a 5-cycle and a five-critical factor
on nine labels. The four-critical factors have at least 11 edges
each; the 5-critical factor has at least 19. The old total is at
least 14+min(49+22,45+5+19)=83, giving cone deficit at least 13.

With u=3, a disconnected-complement factor must be the join of a
5-cycle and a 7-cycle. Its old donor has 86 edges and cone deficit
16. With u=2, a disconnected-complement factor must join a
5-cycle with an eight-vertex four-critical factor, or a 7-cycle
with a six-vertex four-critical factor, or a nine-vertex
3-critical factor with a four-vertex four-critical factor.
For the latter two possibilities, the four-critical factor
would have a universal vertex, already counted among u (the
six-vertex case follows from Gallai). In the first possibility,
even minimum degree in the four-critical factor gives at least
12 internal edges, so the old total is at least 27+40+5+12=84
and cone deficit at least 14. All these deficits exceed the
corresponding refund ceilings.

The factors listed are exhaustive by Gallai and the minimum
orders 5, 7, 9, 10 for nonuniversal critical factors of
chromatic number 3, 4, 5, 6. Zero or one universal vertex
forces a split because the residual order is below twice the
residual chromatic number minus one. At least four universals
are covered by the all-orders four-universal theorem.

## Three universal vertices, connected complement

Here H has 12 labels, chromatic number six and at least 32 edges.
The bare cone has slack 31−m, where m is the edge count of H.
Every independent group after clearing one edge has size at most
six. Otherwise two untouched labels with degree at least five in
H would have the same neighbourhood among the at most five outside
labels, which contradicts vertex-criticality. There cannot be two
disjoint groups of five: with the two remaining labels they would
give a 4-colouring after clearing and at most five colours on
restoring the cleared edge. Thus m ≤ 33.

A group of six would have at least 29 incident old edges. If it
was independent in H its complement would be at least five-chromatic;
if it contained the cleared edge, the complement would be at least
four-chromatic. Either way at least six further edges are needed,
contradicting m ≤ 33. Thus m=32 and a group of five is necessary.
Were that group originally independent it would force at least
25 incident edges and ten outside edges. It therefore contains
the cleared edge xy. There are at least 24 old incident edges
and at most eight edges in the seven-vertex outside, which has
chromatic number at least four. It must contain a K₄: any
K₄-free 4-critical graph has at least six vertices and therefore
at least nine edges, by minimum degree three. A 4-critical graph
on five labels, if one existed, would decompose by Gallai and have
only four labels.

In every proper 4-colouring of the outside, both x and y must see
every colour, or that endpoint can take an unseen colour and the
other group members can take a fifth. A missing neighbour in the
K₄ would allow the other three outside labels to avoid its colour:
each has at most two additional outside edges in total. Greedy
use of the other three colours works. Both x and y must therefore
see the whole K₄, yielding a forbidden proper K₆ in H. This closes
the three-universal case.

## Two universal vertices

H has thirteen labels and chromatic number seven. The
[Kostochka–Yancey bound and equality theorem](https://kostochk.web.illinois.edu/docs/submit/cca18y.pdf)
give m ≥ 41; bare slack is 43−m. A group again has at most six
labels: a group of seven leaves at most six outside labels for two
untouched vertices of degree at least six. At most one group can
refund, since two disjoint groups of five and three singletons
would give a 5-colouring after clearing and at most six on
restoring one edge. Hence m ≤ 45.

At m=45 a six-group is necessary, with at least 35 incident old
edges and at most ten outside edges. It cannot have been independent
originally, since that would give at least 36 incident edges and
a six-chromatic outside. The outside therefore has chromatic number
at least five, and exactly ten edges, a K₅ plus two isolates.
Each endpoint must see the whole K₅: otherwise those isolates can
avoid the missed colour, and a 6-colouring extends over the group.
This creates a forbidden proper K₇. The same count shows no
six-group is possible at m=44.

At m=44, a size-five group with a full unit refund is the only
possibility. It must contain the cleared edge xy, since an
original independent group gives at least 30 incident edges and
at least fifteen outside edges. The outside A has eight labels,
at most fifteen edges (at least 29 edges were incident to the
group), and chromatic number at least five. It contains a
K₅: a K₅-free five-critical subgraph on at most eight labels
would have at least 16 edges, by the below-nine classification and
Kostochka–Yancey on eight labels.

The refund requires |N(S)|≤9 in the old donor, of which two
neighbours are universal. Thus some r in A has no neighbour in the
group S. It has degree at least six in A, so it lies in the K₅:
there are at most five edges of A outside the K₅. Fix a
5-colouring of the K₅ with r given colour zero. We can avoid
colour zero at all three labels outside the K₅. In fact if one
of them has four links to the other four K₅ vertices, then of
the five available extra edges at most one touches r, so its
degree is at most five, a contradiction. Otherwise each of the
three has a nonempty list of the four nonzero colours after
removing the colours of its neighbours in the clique. If a
minimal uncolourable list subgraph had t=2 or 3 vertices and
e internal edges, every list size would be at most its internal
degree. This uses at least 4t−2e clique links, and requires at
least 4t−e≥7 extra edges including its own edges. There are at
most five. Hence the lists extend.

Now x sees no colour zero in A. Give x colour zero and give
the other four group members a fresh sixth colour, since xy
was the group's only old edge. This contradiction excludes m=44.

### A tighter shadow bound at 42 and 43 edges

In either case no affordable size-five group exists. It would
have to contain the cleared edge xy; otherwise the original
independent set and its six-chromatic outside cost at least
30+15=45 edges. With xy included its outside has at most 14
edges and contains a K₅, since it is at least five-chromatic.
Any endpoint missing an actual clique vertex forces a label
outside the K₅ to see all four other clique vertices: otherwise
the same short-list argument gives a proper 5-colouring of the
outside where no other label uses the missing clique colour.
This already uses four extra edges. At m≤42 there are only
three available, so both endpoints would have to see the
K₅ and form a K₇ with it. At m=43 the other two outside labels
would have no edges within the outside, since the four extra
edges have all been spent. Their old degrees would be at most
five, contradicting the 7-critical minimum degree.

A size-four group cannot be neutral at m≤43. Its closed shadow
cost of zero would give |N(S)|=9 in the repaired donor, so
at least two distinct labels r,t of H−S have no neighbours
in S. Each has degree at least six in H−S. The outside has at
most 43−(24−1)=20 edges. Removing r and t leaves at most
20−11=9 edges and hence a 4-colourable graph. Give r and t
distinct exclusive colours. Either S was independent in H or
its single old edge was the cleared edge, so those two
colours extend to S, contradicting χ(H)=7.

Consequently at m=43 the clean cone is saturated and has
at most one selected group, a neutral pair or triple containing
both deleted endpoints. Every intact old K₈ then immediately
gives a literal K₉ in the lift. At m=42 the one unit of slack
can also admit some positive-cost groups; we do not exclude
those here.

## Closing the residual factors with the five-class census

The [small-order equality-gadget paper](https://rstation.ai/problems/earth_moon/papers/97),
Proposition 7 and its cited clique-free bound, classify every
edge-critical factor at these orders and edge counts as one of
five exceptional shapes. In the notation of
[the exceptional-family construction](https://rstation.ai/problems/earth_moon/papers/1),
each has disjoint cliques A and B of size six, marked nonempty
subsets A₂ and B₂, a remaining label c, cross edges exactly
A₂ × B₂, and the neighbours of c exactly (A−A₂) ∪ (B−B₂).
The five pairs of marked sizes are (1,1), (1,2), (1,3), (2,2),
and (2,3). In particular all five have independence number two
and two disjoint six-cliques. To apply the edge-critical census
to a vertex-critical H, pass to an edge-minimal 7-chromatic
spanning subgraph; omitting any vertex would contradict
vertex-criticality. Adding its edges back cannot increase
the independence number or eliminate either six-clique.
Only the three 41-edge shapes are used at m=41, where equality
also follows directly from the Kostochka–Yancey Ore theorem.

Let u,v be the old universal pair. After clearing an edge
other than uv, there is still an intact eight-clique, obtained
from one of the disjoint six-cliques and u,v. An old eight-clique
meeting the selected labels at most once gives a literal K₉:
replace the sole selected member by its shadow if necessary
and add the apex. Thus at least two distinct groups must meet
that intact clique. Every group has at most three labels,
and an independent triple in the repaired donor contains both
cleared endpoints, because the original independence number is
two. No singleton is neutral, and a neutral pair or triple absorbs
both deleted endpoints. Indeed a pair with an unaffected old
vertex sees at least eight neighbours and costs at least one.
Every group disjoint from that neutral group is an unaffected
singleton or pair, and costs at least two units by the
minimum degree and distinct independent-pair neighbourhoods.

At m=42 and m=43 the available slack is one and zero respectively.
Therefore there is at most one affordable group after any deletion:
without a neutral group this follows by cost, and with one it
follows because another group costs at least two. So only
clearing uv could work.

At m=41 there are two units of slack. In the three minimal shapes,
c has old degree at least ten in the donor including u,v, and
at least nine after clearing. Therefore a group containing c
is not neutral and a pair containing c does not cost one. A neutral
triple cannot contain u or v, since either has at most one
non-neighbour. A neutral triple wholly in A∪B would contain two
cleared endpoints in one clique and an untouched label in the
other, so it sees at least four old neighbours in the first
and five in the second. This exceeds the eight neighbours needed
by a neutral triple.

A neutral pair, if present, must be the two cleared endpoints
inside one of A,B: no pair through c or a universal is neutral,
and cross-clique pairs see at least nine distinct old neighbours.
The neutral pair misses the intact eight-clique using the other
clique, and at most one additional group can be afforded. This
cannot give two selected members of that intact eight-clique.

If there is no neutral group, any cost-one pair includes both cleared endpoints: an
independent pair touching a universal label must be the cleared
edge, a pair containing c has already been excluded, and a pair
straddling A and B sees at least nine distinct neighbours within
the two cliques alone after deletion. A same-clique independent
pair is the cleared edge. A triple also contains both cleared
endpoints. Thus if two groups cost a total of at most two, they
must both be cost-one singletons, and both must be affected by the
deletion, since unaffected singletons cost at least two. The
endpoints of a cleared edge cannot both lie in a retained clique.
This again rules out every deletion except uv.

Finally clear uv. The repaired donor has independence number
two and minimum degree eight. At m=42 or 43 every group costs at
least two and none can be chosen. At m=41 every possible group
of size two costs at least three: the pair {u,v} has 13
neighbours; no independent pair mixes either universal with H;
a pair containing c sees at least ten neighbours; and all other
independent pairs lie across the cliques and see ten labels
already within those cliques. At most one singleton is chosen,
and substituting its shadow retains a copy of the bare cone.
In all three edge counts the lift therefore contains the bare
cone I₂ joined to the graph obtained by adding one universal
apex to H. That latter graph is eight-vertex-critical and
has at least two seven-cliques, formed by the apex and the two
six-cliques of H. The [false-twin uniqueness lemma](https://rstation.ai/problems/earth_moon/papers/56)
rules out the bare cone.

Run `python3 verify.py` to check the numerical reductions and
the five literal exceptional shapes. This checker does not
re-prove the imported census.

For an independent finite check of the minimal-edge shadow
argument, `python3 shadow_audit.py` enumerates all 3,188
labelled affordable group selections after the 204 labelled
deletions. In 3,151 cases a retained old eight-clique meets
the selected labels at most once. The other 37 all clear uv
and have no shadow or one singleton shadow, so each contains
the same unshadowed double cone for its source shape.
