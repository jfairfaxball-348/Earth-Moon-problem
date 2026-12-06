# Root 00 three-edge cone repairs: a monotone addition prefilter

This is not a closure of the three-edge repair family. It covers every
possible choice of three original nonedges to insert, before selecting
three deletions. Of 221,815 labelled addition triples, the prefilter rules
out 178,121 for every possible three-deletion choice. The other 43,694
addition triples are open under this filter.

## Separation test

If the final 22-vertex graph is biplanar, its 120 edges split into two
planar triangulations. Whenever a vertex set S disconnects the graph,
G[S] must contain two edge-disjoint simple cycles. In each page,
the boundary of the union of faces incident to one component of the page
minus S lies in the page induced by S. It separates that component from
another one. A forest cannot separate the sphere, so the induced page
contains a cycle, and the two pages supply edge-disjoint cycles.

The body of root 00 has no edges across the split after old labels 10
and 19 are removed. Take three candidate additions. A separator of the
final graph is obtained by removing old labels 10 and 19, the universal
apex, and one endpoint of each addition that crosses the old split. Each
old side is large enough to leave vertices. The checker tries every
endpoint assignment. If the induced separator graph even **before**
the three deletions lacks two edge-disjoint cycles, deleting old edges
cannot repair this defect. The first failed separator is recorded by
its size. For additions with fewer than two crossings a separator of
at most four vertices suffices automatically.

After this test, an added body edge also needs at least one common
neighbour in the body before deletion. Otherwise it has only the apex
as a common neighbour and therefore cannot be in both faces incident
to the edge in its page.

| Outcome | Addition triples |
| --- | ---: |
| Separator of size 3 | 1,330 |
| Separator of size 4 | 33,381 |
| Separator of size 5 | 89,475 |
| Separator of size 6 | 17,583 |
| Survives separator test, but an added edge is too thin | 36,352 |
| Retained | 43,694 |

Separately, the same checker verifies explicit cuts for 19 sampled
fully specified root 00 repairs, including several cuts not coming
from the original old split. These outcomes concern geometry only and
do not require a chromatic-number assertion.

## Standalone replay

Run `python3 verify.py`. It uses the standard library and verifies the
entire count plus each supplied labelled exclusion. The C++ prefilter
is provided as a faster starting point for the still-open deletion
search.
