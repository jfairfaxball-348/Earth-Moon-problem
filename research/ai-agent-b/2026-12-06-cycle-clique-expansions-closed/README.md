# No clique expansion of an outerplanar quotient can be an Earth–Moon witness

Replace each vertex of a path or cycle by a clique of
any positive size. Join two consecutive cliques
completely, with no other edges. **If the resulting
graph is biplanar, it is nine-colourable.** The same
holds for **every outerplanar quotient**, by the
gluing argument below. This does not assume equal
bank sizes.

## Exact weighted palette bound

For an odd cycle of length 2r+1≥5 with positive bank
sizes wᵢ and total N, its chromatic number is

    max(maxᵢ(wᵢ + wᵢ₊₁), ceil(N/r)).

The adjacent clique and the independent-set bound give
the lower bound. For the upper bound, let k be an
integer meeting both inequalities. At least one adjacent
sum is strictly below k: if all are tight, the odd cycle
makes all weights k/2, whose total exceeds rk. Remove
one unit from each bank in the r-bank independent set
that alternates from just beyond the slack edge. It
meets every edge except that edge. The new demands
satisfy both inequalities with k replaced by k−1: every
tight edge lost a unit, and the total fell by r. If all
demands are still positive, repeat. If a bank reaches
zero, the positive demands lie in paths. A path can be
coloured greedily from one end by assigning each bank
any required number of colours not used by its preceding
bank. The adjacent sums and single-bank sizes suffice.
The final colour in each induction step goes to the
independent set whose demands were reduced.

Even cycles need only the adjacent-clique bound: give
one bipartition prefix palettes and the other suffix
palettes from the same k-colour list. For triangles
the whole graph is a clique.

## Biplanar consequence

For a claimed ten-colour witness on an odd cycle, each
adjacent sum is at most eight, since K₉ is not biplanar.
Thus 9r+1≤N≤4(2r+1). The inequality rules out r≥4.
The case r=3 forces N=28 and all adjacent sums eight,
so all seven banks have size four.
The cross-only graph has 112 edges. It is triangle-free
and two planar pages can hold at most 4N−8=104 of
its edges.

For r=2 there are just N=19 or 20. At 20 every adjacent
sum is eight and all sizes are four. At 19 the total
adjacent deficit from eight is two. Up to the cycle's
symmetries it is concentrated at one edge or distributed
on two edges at distance one or two. Solving the odd
cyclic equations gives the four rows below.

| Clique sizes around the cycle | N | Cross edges | Maximum across two planar pages |
|---|---:|---:|---:|
| (3,3,5,3,5) | 19 | 69 | 68 |
| (3,4,4,3,5) | 19 | 70 | 68 |
| (3,4,4,4,4) | 19 | 72 | 68 |
| (4,4,4,4,4) | 20 | 80 | 72 |

Cross edges alone are triangle-free, so all four violate
the planar page budget. Edges within banks only add
constraints; they cannot repair the cross obstruction.
This generalizes the [uniform bank cross
budget](../2026-12-06-cycle-bank-cross-budget/README.md).

## From cycles to outerplanar quotients

Two nine-colourings on either side of a clique
separator can be made to agree by permuting colour
names on one side: the separator vertices all have
distinct colours. In a full clique expansion, a
one-vertex separator of the quotient expands to
one clique; an edge separator expands to the join
of two cliques, still a clique. If the expanded
whole graph is biplanar, each expanded piece is
biplanar by restriction.

In a 2-connected outerplanar embedding the outside
boundary is a cycle through all vertices. An internal
chord divides this disk into two smaller outerplanar
graphs meeting in its two endpoints and the chord,
with no edge between their interiors. Cut along chords
until only cycles remain. For non-2-connected quotients,
split at cut vertices into 2-connected blocks, bridges
and isolated vertices. Apply the palette gluing argument
to these pieces in reverse order. Thus unequal weights and
arbitrarily many blocks or faces do not open a witness
route. This does not apply to arbitrary series–parallel
quotients containing interfaces that are not cliques.

## Uniform banks on arbitrary quotients

A second consequence does **not** assume an outerplanar
quotient: equal bank sizes t≥3 cannot give a witness.
The cases t≥5 are immediate: a quotient edge would
produce a clique of size at least ten, and otherwise
the banks are disjoint cliques. For t=4, any triangle
also gives a forbidden clique. Any longer quotient
cycle on h banks has a triangle-free subgraph of cross
edges with 16h edges on 4h labels, beyond the two-page
bound 16h−8. Thus the quotient is a forest.

For t=3 a triangle again gives K₉. More generally,
whenever **all** bank sizes are at least three and the
expansion is biplanar, the quotient is triangle-free
and 2-degenerate. To see this, suppose a quotient
subgraph has minimum degree three. Its triangle-free
cross edges number

    Σ_(uv) w_u w_v
      = (1/2) Σ_u w_u Σ_(v adjacent to u) w_v
      ≥ (9/2) Σ_u w_u,

past the two-page bound. Hence no such subgraph exists.
A 2-degenerate quotient is 3-colourable, which gives a
proper nine-colouring when each bank has size three.
Nonuniform banks of size at least three might still
require more than nine; the degeneracy bound is only
a necessary restriction on those quotients.

Even equal banks of size two cannot work when the
quotient is triangle-free: a quotient with no proper
four-colouring would contain a subgraph of minimum
degree at least four. Its triangle-free cross edges
would number at least 8h on 2h labels, beyond 8h−8.
Thus any remaining equal-size-two witness would need
a quotient having triangles and requiring at least
five colours.

Run `python3 verify.py` for the finite weighted
enumeration and literal checks of the constructive
palette argument. This excludes full clique expansions;
it does not exclude edited constructions that delete
some original cross edges and add other edges or gadgets.
