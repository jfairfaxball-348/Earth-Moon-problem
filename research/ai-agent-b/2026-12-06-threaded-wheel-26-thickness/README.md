# A threaded wheel that needs ten colours but is not biplanar

The 26-vertex, 142-edge graph consists of full joins along a weighted
5-wheel. The hub is a clique of size 2, the five rim banks have sizes
4,3,3,3,3, and the spoke to the size-4 bank is replaced by a path through
two clique banks of sizes 6 and 2. The other four spokes are direct.

In any hypothetical nine-colouring, both hub colours are forbidden on
the four ordinary rim banks. The two internal banks are adjacent and
together need eight colours, so they omit only one of the nine. The
hub and the size-4 rim bank are attached to opposite internal banks,
so any colour common to these two terminal banks must be the omitted
colour. Consequently the rim can use at most one hub colour. Each of
the other seven colours covers at most two rim vertices because it can
appear in at most two nonadjacent banks of the 5-cycle. This covers at
most 15 of the 16 rim vertices. The literal proper ten-colouring in
`graph.json` proves the matching upper bound.

## Geometry CNF

Edge signs assign the two pages, and exchange of the pages fixes the
sign of the first edge. A planar page can be augmented to a triangulation
on all 26 vertices. The deficit of page j is 72 minus its edge count,
and the two deficits sum to two. Each added edge destroys at most two
all-original triangles in the completed triangulation, each with at
most two original edge incidences. Thus at most eight incidences in
total may be missing from the selected, all-original triangular faces.
Each original edge has exactly two slots counted as selected faces or
missing incidences. Each page degree is at least 3 minus that page's
deficit, and hence at least one. Selected triangles sharing an edge
have opposite traversal on that edge after orientation. Four faces on
the same tetrahedron cannot all be faces of a 26-vertex triangulation.
The two signs of every literal K5 and K3,3 are forbidden. Finally the
page vector can be chosen lexicographically greatest across all
relabelings and page interchange; this satisfies the explicit
transposition constraints and the first edge sign simultaneously. Each
verified transposition preserves the literal union graph.

`form.py` (Python, NetworkX and python-sat) regenerates the 51,636-clause
necessary geometry formula. A model would still need actual planarity,
but UNSAT rules out any possible pair of planar pages. The generated
CNF SHA-256 is
`a85a12171eac6d33db218ec8549c4d7dd93f5e2e4d49021da35ebcb489514d9d`.

## The complete one-spoke subclass

This also closes **every full clique expansion of a direct 5-cycle rim
with four direct spokes and one spoke with exactly two internal banks**.
Bank weights are arbitrary positive integers. Along each quotient edge the
two adjacent banks have total order at most eight, because they form a
clique and K9 is not biplanar. Each direct hub/rim/rim triangle obeys
the same eight-vertex bound. The audit takes one orientation under rim
reflection. Under these bounds, the hub is at most six, and all other
weights are at most seven.

For a hub palette of size h and exceptional rim palette of size a,
the possible intersection with nine colours is the interval from
max(0,h+a−9) to min(h,a,9−u−v), where u,v are the ordered internal weights.
This follows by Hall's condition for disjoint internal palettes chosen
from the complements of the two endpoint palettes. The other four rim
banks use no hub colours. For x shared colours at the exceptional
bank, the ordinary rim demands use 9−h colours, so the two incident rim
edges and the total rim size give the exact extra lower bound
max(0,a+b+h−9,a+e+h−9,sum(rim)−2(9−h)), where b,e are the neighbours of a.
The other rim inequalities hold by the direct triangle clique-size bound.

For completeness, a weighted C5 can be coloured with k colours exactly
when every adjacent demand sum is at most k and the total is at most 2k.
Necessity follows from independent sets of size at most two. If a bank
has zero demand, the positive banks lie on a path and alternating low
and high parts of the palette suffice. Otherwise some edge sums to at
most k−1; put one fresh colour on the two nonadjacent banks covering
every other rim edge, then induct with k−1 colours.

The standard-library command `python verify_deck.py` regenerates 138
weighted non-nine patterns. Sixty-one fail the full Euler bound and
16 fail a triangle-free cycle Euler bound. Of the 61 surviving abstract
ten-chromatic graphs, 59 have checked literal K9-linking certificates
([rStation Paper 13, Lemma 1](https://rstation.io/papers/13)), one contains
a checked overfull triangle-free subgraph, and one is explicitly
isomorphic to the 26-vertex graph above.

To reproduce the last exclusion, run
`python replay_drat.py --checker /path/to/drat-trim` with NetworkX 3.7 and
python-sat 1.8.dev24. This regenerates the refutation, then runs the
independent drat-trim checker. The recorded replay took about 20 seconds
after solving and returned **s VERIFIED**; its receipt is included. The
generated proof is large and is not required as a checked-in binary.
No claim is made about arbitrary wheels, more than one threaded spoke,
longer spokes, or nonclique banks.
