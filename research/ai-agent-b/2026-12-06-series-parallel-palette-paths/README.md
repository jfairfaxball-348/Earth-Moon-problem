# Full clique expansions of series–parallel quotients cannot witness ten

**Any biplanar full clique expansion of a K₄-minor-free
quotient is nine-colourable**, for arbitrary positive bank
sizes. This extends the cycle and parallel-path exclusions
to nested series and parallel compositions. A full clique
expansion of a quotient replaces each vertex by a clique
and every quotient edge by all edges between its banks.

The following weighted-colouring criterion is useful in
its own right. On a two-terminal series–parallel network,
a bank multicolouring with k colours exists if each
individual edge and each simple cycle is multicolourable
with k colours. We use only ordinary palettes, not a
fractional relaxation. See [Zhou and Nishizeki's weighted
series–parallel colouring algorithm](https://www.ecei.tohoku.ac.jp/alg/nishizeki/sub/j/DVD/PDF_P/P071.pdf)
for related terminal-overlap recurrences.

## Series composition

Fix terminal bank sizes a and b and middle bank size c.
Let I=[L₁,U₁] be the left feasible overlap with the middle
palette, and J=[L₂,U₂] the corresponding right interval.
Ignore empty input intervals for the moment. For given
overlaps p∈I and q∈J, fix the middle palette C. The left
and right palettes have p and q colours inside C, and
a−p and b−q outside. Each region independently permits
all overlaps from its pigeonhole lower bound through its
smaller subset size. Hence the terminal overlap runs
through the interval with endpoints

    max(0,p+q-c) + max(0,a+b-p-q-k+c),
    min(p,q) + min(a-p,b-q).

Every p,q in this rectangle is individually realizable:
pick the two terminal palettes independently relative to C,
and align the left and right network colourings to those
palettes by permutations. Changing p or q by one changes
each displayed endpoint by at most one. The integer
rectangle is connected, so the union is also an integer
interval. Minimizing the lower endpoint over p+q and
maximizing the upper endpoint over p−q gives

    L = max(0, a+b-k, L₁+L₂-c, a+b+c-k-U₁-U₂),
    U = min(a, b, a-L₁+U₂, b+U₁-L₂).

In particular this operation commutes with taking arbitrary
nonempty intersections of overlap intervals on both sides:
each attained extremum in the formula is a maximum lower
bound or a minimum upper bound from one incoming family.

## Why simple cycles suffice

Assume every edge and simple cycle in the network can be
multicoloured with k colours. Induct on the series–parallel
construction. The induction statement includes that the
terminal overlap interval is nonempty and equals the
intersection of the intervals of **all simple terminal
paths**.

An edge is the base case. In series, paths concatenate
independently at their only common vertex, and the series
formula commutes with their intersections as above.
The resulting interval is nonempty because the two network
colourings can always agree on their single shared bank.
In parallel, take the intersection of the two intervals.
Any two paths from one branch have compatible overlaps by
induction. Any path from one branch and one from the other
form a simple cycle and hence have compatible overlaps.
If both are copies of the same terminal edge they just
impose identical constraints. Pairwise intersecting integer
intervals have common intersection. A common overlap lets
us align both terminal palettes simultaneously, proving
the induction statement.

## Geometric consequence

Each literal edge and cycle expansion is a subgraph of
the full expansion, even when the quotient cycle has
chords. If the latter is biplanar, the expanded edges are
cliques of size at most eight and the
[expanded cycles are nine-colourable](../2026-12-06-cycle-clique-expansions-closed/README.md).
The argument above therefore gives k=9 on every
series–parallel block. By the standard
[series–parallel decomposition of K₄-minor-free blocks](https://drops.dagstuhl.de/storage/00lipics/lipics-vol083-mfcs2017/LIPIcs.MFCS.2017.76/LIPIcs.MFCS.2017.76.pdf),
blocks glue along single banks, which are cliques, so
their palettes can agree by permuting colours. This
excludes only full clique expansions; missing or additional
interbank edges and nonclique banks are not covered.

Run `python3 verify.py` for exact finite controls of the
series interval formula, the intersection identity and
nested terminal networks.
