# Mission 010 current best (7 December 2026)

No certified ten-chromatic biplanar graph. 9 <= chi_2 <= 12 unchanged.

Open, unexcluded exact-ten candidates on original labels (geometry UNKNOWN):

| Candidate | n/m | Euler slack | Status |
| --- | --- | --- | --- |
| A odd-cycle 103/583 (A log 19:52, `odd_cycle_replayed`) | 103/583 | 23 | minor CEGAR on 31-label rows hit its 600 s cap; anneal running |
| A all-probes-actual 103/593 (`all_probes_actual`) | 103/593 | 13 | as above |
| A alternate 103/593 (`odd_cycle_alternate_replayed`) | 103/593 | 13 | as above |
| A lead65 65/368 = B peeled source | 65/368 | 10 | whole-graph minor CEGAR hit its 1,800 s cap |
| B literal tetrahedron 65/371 | 65/371 | 7 | superset of 65/368 |

Agent C constructions, all chi >= 10 by the matching-frame argument with checked
10-colourings; geometry UNKNOWN:

| Family | Example | slack | best anneal |
| --- | --- | --- | --- |
| K10 - tK2, Sulanke gadgets | 43/225 (t = 3) | 21 | 3-6 uncovered; minor CEGAR hit its 1,800 s cap |
| K10 - tK2, B's K8-free donor (K8-free graph) | 70/396 (t = 3) | 12 | 15-19 uncovered |

Excluded (certified) this mission: see README.md, item 1.
