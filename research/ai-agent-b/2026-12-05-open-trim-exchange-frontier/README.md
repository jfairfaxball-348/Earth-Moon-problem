# Two explicit 32-vertex exact-ten leads with open geometry

These are candidate graphs for planarity work, **not witnesses**. Each
requires ten colours from directly checkable marked capacities and has
a supplied proper ten-colouring. Neither has a verified two-layer split.

* The second descendant of core 0 deletes [2,25] and [2,27]; it has
  177 edges. The [first trim](../2026-12-05-peeled-core0-one-edge-trim/README.md)
  was nonbiplanar. Its geometry certificate does not transfer downwards.
* The marked exchange of core 5 removes [6,15] and inserts [2,15]; it
  has 178 edges. The [parent closure](../2026-12-05-peeled-core-5-two-fill/README.md)
  does not settle this exchange.

Run `python3 verify.py` from the repository to check their exact
colouring and labelled relationships to the archived cores.

## Inherited forbidden fills

If adding a missing edge contains an independently proved nonbiplanar
graph, neither page of any hypothetical split can be completed using
that edge. The certificate checks exact labelled containment for each
seed arc and transports it along verified automorphisms. This rules
out eight specific missing-edge fills on either page of the second trim,
and 150 on either page of the marked exchange (the inserted-back parent
edge plus 149 witnessed isomorphisms into the earlier closed catalogue). These arcs can also be
omitted from cofacial rosters: if both endpoints bound one face,
one could draw the missing edge in that page. This is a gate for future
geometry work rather than a rejection of either whole graph.

## A compact route to the three-fill deck

For the 177-edge trim, the two modes have **72,101** and
**213,307** orbit representatives, respectively. No statement about
the geometry of those orbits follows from the counts.

An abstract three-edge fill pattern has at most six incident vertices.
Assign these vertices to true-twin banks, and choose one bank assignment
under the product of the pattern's page-preserving automorphisms and
the weighted quotient automorphisms. Let S be the stabilizer of the
chosen assignment in that product. The labelled orbit weight is the
product of the bank falling factorials times the quotient group order,
divided by |S|: every labelled filling has exactly the pattern group
order many incidence-role labellings, which cancels that factor.
A pair repeated in opposite pages is allowed only if absent from the
original graph. Both within-page fill sets are injective.

Build the C++ enumerator with
`g++ -O3 -std=c++17 fast_fill_pattern_orbits.cpp -o fast_fill_pattern_orbits`.
Then run
`python3 burnside_fill_counts.py two-edge-trim.json --out counts.json`
and
`python3 fast_three_fill_deck.py two-edge-trim.json --out deck.json --burnside counts.json`.
The labelled sums and both orbit counts must match. The deck can be
large; it is generated rather than committed. NetworkX is required
for the two orbit tools.
