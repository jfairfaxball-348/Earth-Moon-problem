# Checkpoint 002 — isolated donor face reconstruction

**Full graph remains 336/345.** Two verified improvements on induced 21-vertex, 106-edge modules, not on the full 61-vertex graph.

| Private labels | Original placed | New placed | Old omissions restored | New omissions |
|---|---:|---:|---|---|
| 10..26 | 103 | 104 | (8,19), (11,20), (21,26) | (8,12), (22,24) |
| 44..60 | 102 | 105 | (0,50), (0,60), (44,49), (54,58) | (57,60) |

All original labels retained. Both pages independently checked in NetworkX; no shared edge. Run parent replay.py then local_charts.py to recover explicit labelled edges and rotations. Compile stars.cpp with g++ -O3 -std=c++17 and reproduce with ./stars 53 40000 3 < module-10.txt and ./stars 54 40000 3 < module-44.txt. These are improved local restrictions only, not a biplanar chromatic witness.

The two contacts (0,50),(0,60) are individually insertible in Earth on the incumbent donor-only restriction, but not globally. Six other donor omissions are obstructed even without any exterior frame. All eight page-flip masks of the original donor assignments plus free frame and these contacts reported solver UNSAT for 337 (no independently checked proof trace). New local chart combinations with one or both substitutions: eight fixed donor unions nonplanar, four remaining orientations reported solver UNSAT for 337 with free frame and individually insertible contacts. In all eight combined raw 340-edge assignments with original frame, deletion-only branching exhausted the radius of four deletions, without even a 336-edge chart. This excludes only these fixed raw assignments under deletion-only repairs.

Fresh runs used weighted lazy obstruction search (interrupted with >=112,000 checked relaxation models and >=642,540 distinct learned page clauses counted across four separate runs), randomized donor destruction, geometric vertex-star face reconstruction, scoped star SAT, frame assembly, and port-star rebuilding while holding all exterior edges fixed. See receipts.json. More than 3.6 million actual planarity calls in the completed rebuild/star/port runs alone. No global improvement. The isolated successes show that seven original omissions can be replaced by three new ones locally; the assembly obstruction is real and requires coordinated changes to boundary interfaces, not just increased local edge density.

Next constructive direction: generate banks of high-count local charts, indexed by terminal cofaciality and the induced exterior separation relations on the four shared frame ports; seek jointly compatible charts before attempting a frame completion. Keep exact target and original labels fixed. No background computation left running.

The key positive certificates, generator and receipt are committed here. Full local execution sources and logs were separately delivered as a reproducibility archive in the chat; not all secondary solver scripts are copied into this directory.