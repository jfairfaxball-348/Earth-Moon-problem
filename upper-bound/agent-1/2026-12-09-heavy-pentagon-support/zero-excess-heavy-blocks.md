# Zero support excess excludes four remaining heavy block types

Work in a minimum-order non-eleven-colourable finite simple biplanar graph G. The reductions here concern **only the degrees on one heavy block’s actual high-neighbour support A**, not a global maximum-degree assumption. If all its high support sites have degree 12, none of the following configurations is possible:

- a heavy proper K5 endblock;
- a heavy whole K4 low component;
- a heavy proper C5 endblock;
- a heavy whole C5 low component.

Other light or smaller heavy blocks and supports with positive degree excess are not ruled out. In particular this does not settle even the maximum-degree-twelve class by itself.

## List inequalities in the zero-excess case

Let T be the noncut low core (proper block) or whole low component. Its order r is four, except for the whole pentagon where r is five. The high support A is the same actual set at every site of T. A repeated colour in A lets an eleven-colouring outside T extend through T: it leaves enough colours to colour the clique, or three for the path/cycle, with at most one further loss at a path endpoint due to the cut vertex. In the clique cases T has an entirely common outside set W; W=A for a whole block and W=A∪{z} for a proper endblock with low cut vertex z. A repeat anywhere in W also suffices in those clique cases.

Fix the colours outside T∪S, where S=A, or S=W in the common-boundary clique case. The list at a site v∈S has size at least `r−1+d_{G[S]}(v)−(d_G(v)−12)`, hence strictly greater than its internal S-degree by the degree assumptions (z has degree 11). If nonadjacent sites share a list colour, precolour both and greedily extend over S, then over T, a contradiction. Thus lists on independent sets are pairwise disjoint, and each colour occurs only on a clique of S. In particular
[
 (r-1)|S|+2e(G[S])-sum_{vin S}(d_G(v)-12)le11,omega(G[S]).
]
For S=A and r=4, a nonadjacent pair has sum of A-degrees at most five, and an independent triple has sum at most two.

The [independent-set blocker count](mixed-charge.md) gives `∑_{v∈Z}(d_G(v)−12) ≥ (r−1)|Z|−11` for independent Z⊆A (clique or pentagon). Hence α(A)≤3 if r=4, and α(A)≤2 if r=5. Use also the elementary bound α(A)≥|A|²/(|A|+2e(A)) explained in the mixed-charge note.

**A reusable small consequence.** If r=4 and a maximum clique C of A has order four, then A−C must be a clique and anticomplete to C in the cases `|A|∈{7,8}`. Every vertex outside C misses some clique site and therefore has A-degree at most two. If two such sites u,v are nonadjacent, their clique-neighbour sets must cover C: otherwise an independent triple with a clique site already has degree sum at least three. Consequently they each meet exactly two distinct members of C, and every anchor in C has degree at least four. A missed anchor and u then have degree sum at least six, impossible. Thus A−C is complete. If it has four vertices this already contradicts its degree bound; if it has three, every one has degree exactly two and cannot meet C.

## Apply the inequalities

- **Whole K4 (A has eight sites).** Independence at most three gives e(A)≥7. The list total is at least 24+14=38, so omega(A)≥4. It cannot exceed four, as a K5 in A together with T makes K9. The four-clique consequence above with |A|=8 excludes it.
- **Proper K5 (A has seven sites).** The list total and α(A)≤3 force omega(A)≥3 (e(A)≥5); it is at most four by K9 exclusion. Suppose omega(A)=3. Then e(A)≤6. If A has no isolate, an independent triple would have degree sum at least three, so α(A)≤2, which gives e(A)≥9. If A has an isolate, deleting it leaves six vertices of independence at most two. There is a nonadjacent pair among those six, whose neighbourhoods together cover the other four (otherwise an independent triple there). The pair and the isolate form an independent triple of degree sum at least four. Both cases contradict the list inequalities. Thus omega(A)=4, so the four-clique consequence forces A=K4 disjoint union K3. Now use the lists on the full W=A∪{z}. A nonadjacent pair from the two cliques has internal degree sum five already; the pair capacity forces z to have no neighbour in either clique. One site from each clique together with z is an independent triple in W with required list sizes at least six, five and four, totalling fifteen. Contradiction.
- **Proper C5 (A has nine sites).** Independence at most three gives e(A)≥9, so 27+18≤11 omega(A) requires a clique of order at least five. It has order at most six because every actual low core edge is complete to A. Take a maximum clique of order t in {5,6}. Each outside site misses an anchor and has degree at most 6−t, hence at most one. There are at least three outside sites, so choose two that are nonadjacent. They together meet at most two anchors; adding a missed anchor gives an independent triple with degree sum at least t−1>2, impossible.
- **Whole C5 (A has nine sites).** Independence at most two gives e(A)≥16. The list total is at least 36+32=68, demanding omega(A)≥7. A K7 in A together with an actual cycle edge makes K9.

This list-capacity argument is stronger than a bare local page obstruction. For example the five-colour and six-colour local controls in the other notes do not have a critical eleven-colour exterior, and their support sites need not have degree 12 in the full graph.
