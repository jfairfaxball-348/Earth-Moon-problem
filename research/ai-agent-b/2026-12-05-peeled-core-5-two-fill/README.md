# Order-32 two-fill geometry closure

The labelled **32-vertex, 178-edge** marked-capacity graph in this
archive needs ten colours and has no decomposition into two planar
edge layers. This excludes only this labelled graph and its isomorphic
copies. It is not an exclusion of this construction or of all
graphs of order 32.

The three adjacent marked vertices have colour-class size bounds
2, 2 and 3; every class has size at most 4. Nine colours therefore
cover at most 31 vertices. The verifier checks
the independence bounds and the supplied proper ten-colouring directly.

At this density a planar split would leave two total edges of deficit
from the sum of the two planar Euler bounds. Complete each layer on
the same vertices to a maximal planar graph. Up to exchanging pages,
the fill counts are (0,2) or (1,1). A fill may copy an original edge
from the other page without changing the original edge partition.
In mode (1,1) the same missing edge can be used on both pages.
The archive contains every representative under the given automorphisms.
It checks 14,441 orbit scopes covering
245,838 labelled fill cases. There
are no timeouts in the retained receipt ledger. 6
selected ordinary-CNF refutations passed external DRAT checking; this
is a spot check, not a proof trace for every case.

Install NetworkX and python-sat. Run `python3 verify.py --audit-only`
for the chromatic and orbit audit, `python3 verify.py` for the full
geometry replay, and `python3 verify.py --audit-only --drat-trim PATH`
to generate and externally validate the designated proof samples.
Sharding with `--mode`, `--start` and `--limit` verifies only the
selected fill scopes. A solver timeout verifies nothing.
