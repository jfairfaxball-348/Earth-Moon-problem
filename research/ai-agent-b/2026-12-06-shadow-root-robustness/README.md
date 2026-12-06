# Root robustness for selective shadow lifts

For each of the ten labelled 21-vertex, 99-edge bodies in
`roots.json`, retaining the body and adding an apex with any nonempty
family of shared colour-class shadows is too dense for biplanarity.
The same conclusion holds after **up to four edge replacements** if
the repaired body remains spanning 9-vertex-critical. At five
replacements, only 354 exact local neighbourhood profiles survive
these tests; more checks are needed there.

An edge replacement deletes an original edge and inserts an original
nonedge. A spanning 9-vertex-critical body has chromatic number nine,
and deleting any one of its 21 vertices makes it eight-colourable.
The result excludes nonempty selective shadow lifts, not the bare
cone, and does not presume that a repaired graph is critical.

## Exact edge accounting

A shadow represents a nonempty independent old set (S); it is
adjacent to the union (N(S)) of its old neighbourhoods. The new
apex trades its (|S|) spokes to (S) for one spoke to this shadow.
Relative to a bare cone, the single shadow changes the Euler deficit
by (-c(S)), where
[
c(S)=|N(S)|-|S|-5.
]
This identity sums over disjoint groups even when neighbourhoods
overlap. The bare cone of a 21-vertex, 99-edge body has zero Euler
deficit. Consequently any biplanar lift with at least one shadow
must have some group of cost at most zero.

The standalone replay enumerates every independent set of each old
body, and every group has cost at least two before edits. It also
checks the repair range with the following bounds.

1. Minimum degree is at least eight in a 9-vertex-critical body.
   If two nonadjacent vertices have nested neighbourhoods, delete
   the one whose neighbourhood is smaller, eight-colour the rest,
   then give it the other's colour. So such a pair is forbidden.
   It follows that groups of size one, two or three always have
   strictly positive cost: two or more vertices cannot use an
   identical eight-element neighbourhood.
2. For a larger candidate (S), all (i(S)) original internal
   edges must be deleted. An old external neighbour with (j)
   contacts to (S) costs (j) more deletions to remove from the
   union. Delete the cheapest such neighbours first as a lower
   bound on the remaining union size; new edges cannot decrease it.
3. Each vertex of (S) must also reach degree eight using only
   external neighbours. Sum the shortages of its original external
   degree against eight. Each insertion can repair at most one
   shortage, because the final group really is independent.
   With four replacements these two tests remove every larger
   group of nonpositive cost on every labelled root.

At five replacements, all groups surviving the preceding tests
have size four. Their neighbourhood union must have exactly nine
vertices. Eight would force identical neighbourhoods; with nine,
a degree-nine member would dominate every other. Thus all four
members have degree eight and omit four distinct old labels from the
nine, one per member. The checker enumerates this exact menu and all
its mandatory incident-edge changes. The 354 profiles consist of
114 on root 00, 150 on root 02 and 90 on root 03; the other seven
roots have none. Each profile spends all five insertions and either
four or five deletions. In the four-deletion case, one additional
original edge with both endpoints outside the group must be deleted.
A local profile is not yet a confirmed chromatic or geometric lead.

## Standalone replay

Run `python3 verify.py` for the complete standard-library
enumeration, or `python3 verify.py --deck` for the labelled five-edit
deck. The input file gives all ten old edge sets.
