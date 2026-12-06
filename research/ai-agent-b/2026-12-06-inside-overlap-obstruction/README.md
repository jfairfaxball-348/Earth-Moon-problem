# Forcing half the hub palette at every odd rim bank does not work

Consider an odd full clique-expanded rim with hub weight h and a
single internal bank u_i along each spoke to weight w_i. Suppose
the individual overlap lower bounds force at least ceil(h/2)
hub colours at every rim bank. If h is odd, an adjacent pair
already violates the disjointness of the hub colours, so the
series–parallel fan with those two spokes excludes the graph.

If h is even, the only possibilities are 2, 4, 6, since the hub
and any adjacent positive bank have at most eight vertices.
The one-internal-bank overlap inequality is
x_i ≥ h+w_i+u_i−9. For h=2 this forces u_i+w_i=8 everywhere.
Let a be one hub vertex, and let Y be the eight-clique formed
by one internal bank and its rim bank. The nonneighbours of a
in Y are exactly the rim-bank vertices. For each such y, use the
eight-clique from an adjacent spoke, disjoint from Y and a: a sees
its entire internal bank and y sees its entire rim bank. The
literal [K9-linking rule](https://rstation.io/papers/13) excludes the graph.

For h=4, each u_i+w_i≥7 and u_i≤4 imply w_i≥3.
An adjacent weight bound gives w_i≤5. For fixed w_i, raising
u_i+w_i above seven raises the edge count by more than six per
new vertex, so the minimum excess over the total two-page
Euler budget occurs when each u_i+w_i=7. At that minimum the
excess is
```
  -6 + sum_i [7 − 2(w_i+w_(i+1)) + w_i w_(i+1)]
= -6 + sum_i [3 + (w_i−2)(w_(i+1)−2)] ≥ 4n−6 > 0.
```
For h=6, each u_i+w_i≥6 and u_i≤2 imply w_i≥4, and each rim
edge then forces both weights to be four. Consequently u_i=2
everywhere, with a total Euler excess of 7n−9.

## Hub weight two: all one-internal-bank inside-total obstructions

More generally, when h=2 allow missing or direct spokes as well as
one internal bank. If the local overlap constraints are feasible,
an inside-total obstruction would mean every feasible assignment
has overlap sum above n−1. The adjacent upper bound of two
forces sum at most n. Equality on an odd rim forces x_i=1 at
every vertex, because all adjacent sums must be exactly two.
If any individual overlap interval contains zero, reduce that
coordinate to zero: its adjacent sums become one, still at least
the lower edge bounds B_i≤1. That gives sum n−1. Hence an
inside-total obstruction needs every individual interval to have
lower bound at least one. Missing and direct spokes are impossible,
and all one-internal-bank spokes must have u_i+w_i=8, the literal
linking class above. This rules out only the inside-total
mechanism, not an outside-total shortage or incompatibility
between the two total budgets in general.

## A resulting full exclusion with a weight-two hub and no direct spokes

Assume the odd rim has n=2r+1≥7 vertices, the hub has weight two,
and each rim vertex either omits its spoke or uses one internal bank.
There are no direct spokes in this statement. By the adjacent-clique
bound the rim weights sum to at most 4n. Equality forces every
adjacent sum to be eight and hence every weight to be four (the
rim is odd). The literal four-by-four cross edges around the rim
would then exceed the triangle-free Euler cap. Thus the sum is at
most 4n−1, and the outside palette of size seven needs an overlap
sum at least sum(w_i)−7r ≤ r+3 ≤ 2r.

At each rim vertex the individual overlap interval contains one.
If it contains zero at some vertex, set that overlap to zero
and all others to one. The adjacent lower bounds are at most
one, and the resulting total 2r meets both inside and outside
requirements. If no interval contains zero, each spoke must
have a single internal bank and u_i+w_i=8; literal K9-linking
excludes that alternative. This excludes the stated class for
all n≥7, without bounding the expanded order.
