# Arbitrary critical-bank replacements on two short-spoke decks

This order screen applies to the 61 labelled parents in the
[one-spoke deck](../2026-12-06-threaded-wheel-26-thickness/README.md)
and the 581 in the
[two-spoke deck](../2026-12-06-two-shallow-spokes/README.md).
It is not a closure of arbitrary nonclique wheel expansions.

In a full join substitution one can shrink each bank to an induced
(or edge-minimal within it) critical subgraph of the same chromatic
number. The joins between banks remain full, the literal graph remains
biplanar if it was biplanar before, and the quotient palette criterion
is unchanged. Thus a replacement for weight k can be taken k-critical.
The only 1- and 2-critical banks are K1 and K2; the 3-critical banks are
odd cycles. For k≥4 the [Kostochka–Yancey bound](https://arxiv.org/abs/1209.1050)
gives an internal edge cost of at least
```
binomial(k,2) + ceil((k/2 − 1/(k−1)) d)
```
for a k-critical bank on k+d vertices.

There is no k-critical bank on k+1 vertices. Its complement has maximum
degree one by minimum critical degree; one matching edge saves the
only colour, and deleting its endpoint loses that saving. On k+2
vertices the complement has maximum degree two. If it has a triangle,
it can have no disjoint edge (that would save three colours), and
deleting a triangle vertex would destroy the required two-colour saving.
Otherwise the complement has matching number two, unchanged by every
vertex deletion. A path with an edge or an even cycle has a vertex
whose deletion lowers its matching number, so the complement must be
a 5-cycle and isolates. Thus the only k+2 critical bank is
K_(k−3) joined to C5, which costs exactly 2k−4 extra internal edges.

For the quotient cross edges, increasing bank i by d_i costs
```
sum_i d_i sum_(j adjacent i) w_j + sum_(ij an edge) d_i d_j.
```
The page Euler limit grows by 6 times the added order. If all allowed
individual pressure coefficients are positive, this gives a finite
box for all excess orders. Each vector is then tested against the
same full Euler inequality on every collection of whole banks, and
the two triangle-free page bound on the cross edges when that induced
quotient has no triangles. All bounds are necessary; no survivor is
called biplanar.

Of 642 labelled parents, 30 do not admit this positive-coefficient
bound. Among the other 612, no order vector at all survives for 425,
and only the unchanged bank orders survive for 46. The other 141 have
1,704 nontrivial necessary order vectors. In particular, no nontrivial
critical replacement of the independently excluded 26-vertex wheel
can pass the order screen. Its only potentially expandable bank is
the weight-six internal bank. It has pressure 4/5 and total slack 2;
the only possible nonzero excess is two, whose exact C5 replacement
consumes four units of slack. Thus **arbitrary full substitutions on
that one order-26 template cannot produce a witness**, even when
the replacement graphs are not cliques.

Run `python verify.py` with Python's standard library for the exact
order screen. It independently checks every stated vector and rejects
unlisted candidates within the finite positive-coefficient scope.
