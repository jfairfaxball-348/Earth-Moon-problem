# Further marked-capacity geometry exclusions

This is a named catalogue only. **81 exact-ten graphs**
from the continuing capacity search failed their two-layer tests.
It does not exclude every descendant of the seed constructions.
Unfinished or timed-out geometry records are not in the archive.

* Order 32, independent sets of size at most 4, marked capacities 2, 2, 3: 76 graphs.
* Order 38, independent sets of size at most 5, marked capacities 2, 2, 3: 5 graphs.

Each graph records q, its bound on independent set size, and the
bound s for the size of the colour class touching each marked
vertex. The marked vertices are pairwise adjacent. Hence nine
colours can cover at most 9q minus the sum of q-s over the marked
vertices. That is less than n in every record. The verifier
checks this condition, the underlying independence certificates,
and the supplied proper ten-colourings directly. Literal edge
exchanges and trims include their parent edge sets.

There are 6,657 completed geometry cases:
one unfilled case at zero deficit, or all one-fill cases up to
explicit graph symmetries at deficit one. The latter allow either
a graph nonedge or a copy of an original edge on the other page.
The necessary face encodings were infeasible in every completed
case; 9 ordinary-CNF samples passed
external DRAT verification. Audit counts and archive digests are
in audit.json. To replay, install python-sat and NetworkX and run
python3 verify.py. The --plain-cnf option requests the
independent ordinary-CNF encoding. A timeout does not exclude
a graph or a fill case.
