# No positive shadow rebate in the surviving order-16 clean donor cases

A clean nine-vertex-critical donor on 16 labels can contribute
to a biplanar selective-shadow lift only in these two cases:

| Universal old labels | Remaining factor | Factor edges | Bare Euler slack |
| --- | --- | ---: | ---: |
| 1 | connected-complement 8-vertex-critical, order 15 | 55–60 | 60−m |
| 2 | connected-complement 7-vertex-critical, order 14 | 46 | 0 |

In both cases **every independent group costs nonnegative slack**.
The result removes the positive-rebate branch at this order;
it does not exclude every remaining shadow geometry.

The [clean donor rule](../2026-12-06-clean-shadow-catalogue/README.md)
is to clear one old edge. Independent groups of size s cost
|N(S)|−s−5. The [basic rebate bound](../2026-12-06-clean-k4-five-critical/README.md)
is min(3,s−4) for a group of size at least four, and lower
sizes cannot refund. All positive groups lie in the nonuniversal
factor H. With u universal labels, its bare cone slack is
75−binom(u,2)−u(16−u)−e(H). The total refund is at most
3(16−u)/7.

We use [Gallai's decomposition and small-order edge bounds](https://arxiv.org/abs/2310.03584)
and the [Kostochka–Stiebitz bound](https://kostochk.web.illinois.edu/docs/submit/cca18y.pdf)
for orders other than k or 2k−1. Edge-critical bounds apply
to vertex-critical graphs by taking an edge-minimal spanning
subgraph of the same chromatic number.

## Disconnected factors and three universals

At least four universals have been excluded for all orders.
With no universal, H must decompose by Gallai. Its complementary
components have chromatic numbers 3+6 or 4+5: three odd cycles
cannot sum to 16. The first split needs orders 5+11, as the
six-critical component must have connected complement; the
second needs 7+9. The old edge totals are at least 89 and 93,
so the clean cone deficit is too large. With one universal,
a disconnected H must have orders 5+10 (chromatic split 3+5)
or 7+8 (4+4); the old totals are at least 92 and 95.
With two universals, disconnected H has orders 5+9 or 7+7
(chromatic split 3+4); its old totals are at least 94 and 96.
In each case there are already at least 14 units of deficit.
With three universals, two odd cycles cannot sum to 13.

For the connected-complement 13-label six-critical factor, the
edge lower bound is 36 and the bare slack is 33−m. The general
refund cap first gives m≤38. Every group has size at most seven:
an eight-group leaves at most five neighbours for at least two
unaffected vertices of degree at least five, whose neighbourhoods
cannot be equal. A seven-group would need at least 34 incident
old edges and at least six outside edges (the outside needs
at least four colours), impossible at m≤38. To refund at least
three units therefore needs a six-group and another sizeable
group of at least five labels. Those two groups and the at most
two leftover labels use at most four colours after the deletion,
and at most five on restoring it, contradicting six-criticality.

## Two universals: no refund, exactly 46 edges

A seven-critical factor H on 14 labels has m≥46. The maximum
group size is seven by the same distinct-neighbourhood argument.
A six- or seven-group and any second positive group use at most
five colours after deletion and at most six before. So the only
way two groups refund is five plus five, at most two units;
a single group refunds at most three. Thus m≤49. A seven-group
would need at least 41 incident old edges and ten outside
edges, so is impossible. Now m≤48.

A six-group would have to contain the cleared edge xy: an
original independent six-group would need at least 36 incident
and 15 outside edges. The outside A has at most 48−35=13 edges
and chromatic number at least five, so contains a K₅. An
outside at this density has at most three edges beyond that
K₅. If x or y missed a K₅ vertex, a proper outside 5-colouring
could avoid the missed colour on all other labels, by greedily
using four other colours on those labels. The missed colour
and one new colour would then extend over the group, impossible.
Thus both endpoints see the K₅ and form a forbidden K₇.

Finally a five-group with positive refund sees at most seven
of its nine outside factor labels, so at least two labels r,t
have no neighbour in the group. The outside has at most 48−29=19
edges. The two unseen labels have at least eleven incidences
counted as distinct edges in that outside (minimum degree six).
Removing them leaves at most eight edges, which is 4-colourable.
Giving r and t distinct exclusive colours extends over the group
and gives at most six colours of H. Thus no positive rebate
is possible and the edge count is 46.

## One universal: no refund, 55–60 edges

Here H is eight-critical on 15 labels, so m≥55, and bare
slack is 60−m. Groups have size at most seven by critical
neighbourhoods. Two disjoint positive groups cannot include a
six- or seven-group: even restoring the cleared edge would
give at most seven colours. Therefore m≤63.

A seven-group at this density must include the cleared edge xy
and needs at least 48 incident edges, leaving at most fifteen
outside edges. The outside requires six colours, so must be a
K₆ plus two isolates. Both x and y must see the K₆, since
otherwise one can give the missed colour to that endpoint and a
seventh colour to the rest of the group. This would create a
forbidden K₈; hence there is no seven-group and m≤62.

At m=62, either a six-group must refund two, or two five-groups
must refund one each. In the first case the group contains the cleared edge (otherwise
42 incident edges plus a seven-chromatic outside need at least 63).
The outside requires six
colours and has at most 62−41=21 edges, so it contains a K₆.
The refund leaves at least one unseen outside label r. Its old
degree is at least seven within the outside, so r lies in the K₆
and uses at least two edges beyond it. It can be given a colour
that no other outside label uses except r itself: to obstruct
this, a vertex outside the K₆ would have to see the five other
K₆ colours, using five more edges. The short-list argument below
also rules out a joint obstruction. We can use r's colour at one
cleared endpoint and a seventh colour on the rest of the group.
This is impossible by eight-criticality.

If two five-groups refund, one of them was originally independent.
Its outside has at most 62−35=27 edges, needs seven colours,
and contains a K₇. At least two outside labels are unseen.
Choose one, r: it must lie in the K₇, as it needs degree
seven and there are at most six edges outside the K₇.
It uses at least one of those edges. Again no extra label sees
all six other clique colours, and a short-list argument extends
the clique colouring with r's colour exclusive. Using that
colour for the independent group gives seven colours of H.
Thus m≤61.

At m≤61 a six-group cannot have been independent originally.
Its outside needs six colours, has at most twenty edges, and
contains a K₆ with at most five extra edges. If a cleared
endpoint misses a K₆ label r, keeping r's colour exclusive
must fail; otherwise that colour and a seventh extend over
the group. Failure requires a vertex seeing the other five
K₆ labels, using all five extra edges. The remaining two
outside labels then have degree at most six in H, contradicting
criticality. If neither endpoint misses a colour, they form a
K₈ with the clique, also impossible.

For a five-group to refund a unit at m≤61, its outside must
have at least two unseen labels and at most 61−34=27 edges.
Removing two unseen labels deletes at least thirteen edges,
leaving at most fourteen, which is 5-colourable. Distinct
exclusive colours on the unseen pair extend over the group
and give seven colours of H. Thus there is no positive refund
and m≤60.

Here the short-list argument is the following. Exclude r's
colour and give each of the three nonclique labels the remaining
q clique colours not used by its clique neighbours. If there is
no empty list, a minimal uncolourable induced set has t=2 or 3
vertices. Each list has size at most that label's degree in
this set. With e internal edges this requires at least qt−2e
clique links, hence at least qt−e extra edges in total.
This exceeds the available five or six extras for q=5 or 6.

Run `python3 verify.py` to replay the edge arithmetic.
