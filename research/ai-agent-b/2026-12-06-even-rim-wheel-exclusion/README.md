# Even-rim threaded wheels cannot give a ten-colour witness

**Theorem.** A biplanar full clique expansion of an even rim cycle with
a hub and any collection of internally disjoint hub-to-rim paths is
nine-colourable. Rim vertices may be omitted from the set of spoke
endpoints. The parity is that of the actual quotient rim cycle, so rim
subdivisions are allowed provided the resulting cycle is even. Bank
weights and spoke lengths are arbitrary positive integers.

Use a hub palette of size h, rim weights w_i, and variables x_i for the
number of hub colours on each rim bank. A spoke gives an integer
interval L_i ≤ x_i ≤ U_i by the
[series overlap rule](../2026-12-06-series-parallel-palette-paths/README.md).
A rim vertex without a spoke gets the free-palette interval. Every
interval is nonempty in a biplanar expansion: each individual spoke is
a series–parallel subgraph. Adjacent weights satisfy w_i+w_(i+1) ≤ 8
because their union is a clique. To colour the rim using the h inside
and 9−h outside colours, the two separate weighted even-cycle palettes
exist exactly when
```
B_i ≤ x_i + x_(i+1) ≤ h,
B_i = max(0, w_i + w_(i+1) − (9−h)).
```
Sufficiency follows by alternating prefixes and suffixes of the
corresponding palette. Once the rim palettes are chosen, each spoke
extends independently: terminal pairs of given sizes and intersection
are equivalent under a permutation of the nine colours.

Since the cycle is even, set y_i = (−1)^i x_i. The interval and edge
conditions are integer difference constraints, with one additional
anchor vertex representing zero. A negative simple directed cycle
cannot avoid the anchor. Away from it, a two-arc backtrack has weight
h−B_i ≥ 0; a full circuit in either direction has weight
(n/2)h minus the sum of B_i of one parity, also nonnegative.
A negative simple cycle through the anchor uses a proper rim path
(possibly with all vertices but at least one rim edge omitted). The
same arm intervals and path inequalities would already fail on that
path and its spokes. But deleting a rim edge makes the quotient a
subgraph of a fan with some subdivided edges, hence K4-minor-free.
Its biplanar expansion is nine-colourable by the linked
series–parallel theorem, so those path constraints actually have a
solution. This rules out all negative directed cycles. Integer shortest
path distances, translated to anchor zero, now provide the x_i.
The full rim and all spokes therefore extend with nine colours.

## An exact overlap interval algorithm, also for odd rims

For a fixed first overlap, the wrap condition just bounds the last
overlap. The remaining local constraints are signed differences on a
path plus one-coordinate intervals. The attainable total sum of
overlaps is an integer interval. To see this, compare two feasible
signed vectors y ≤ z. On coordinates needing an increase from y,
direct a dependency from v to w whenever the bound on y_v−y_w is
tight. This set is closed under dependencies by feasibility of z.
A sink strongly connected component can be raised by one without
violating any bound. It is a contiguous interval of the path; no
fixed coordinate can be in it. Its contribution to the unsigned
overlap sum changes by −1, zero or 1 because signs alternate.
Repeat to reach z. For incomparable vectors, their coordinatewise
minimum is feasible for difference constraints, so connect both to
it. A path between vectors attaining the extremal sums visits every
intermediate integer.

Consequently ordinary minimum/maximum sum dynamic programming, for
each first overlap, suffices without a knapsack state. For an odd rim
length 2r+1, intersect the attainable sum interval with
[sum(w_i)−r(9−h), rh], the additional two weighted-cycle total
constraints. The resulting palette test is O(n h³) time for rim
length n. The argument does not assert that odd wheels are biplanarly
nine-colourable.

The standard-library command `python verify.py` compares the interval
algorithm with exact attainable-sum bitsets and independently detects
negative cycles on even instances. The deterministic controls cover
17,610 fixed first overlaps, including 4,369 nonempty attainable
intervals and 3,065 localized even obstructions.
