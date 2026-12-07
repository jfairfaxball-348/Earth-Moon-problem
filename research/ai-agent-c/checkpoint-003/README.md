# Agent C checkpoint 003 — complete 61/345 target excluded

**The exact remasked 61-vertex 345-edge graph is nonbiplanar.** The former UNKNOWN is superseded by this exhaustive frame exclusion. The best saved partial drawing remains 336/345; we do not claim this is optimal. Canonical edge SHA-256 (compact sorted JSON): `62274701825ddfa40a24c410b9df4eebefde211ce9fe864291a1de21ab8785d3`.

## The obstruction

Let F be the literal frame on 0..9, K10 minus (0,8),(1,2),(3,9). Each row has a covered eight-clique Q intersecting F only at h. Every member of Q is adjacent to at least one of a,b.

| a | b | h | Q |
|---|---|---|---|
| 0 | 8 | 6 | 6,54,55,56,57,58,59,60 |
| 1 | 2 | 9 | 9,20,21,22,23,24,25,26 |
| 3 | 9 | 7 | 7,37,38,39,40,41,42,43 |

Suppose both planar frame pages after deleting h have an a-b path. In each full page keep its respective path, the clique and the incident terminal spokes. Independently contract each path to the same merged label x. The paths avoid Q; each page remains planar and their union contains K9 on Q+x. Remove any duplicated spokes. This contradicts [the Battle-Harary-Kodama/Tutte theorem](https://doi.org/10.4153/CMB-1963-026-x). This argument does not assume that arbitrary minors preserve biplanarity.

Thus each demand requires one frame page to separate a,b after deleting h. Enumerate all 128 possible vertex cuts of F-h with a and b on opposite sides. Each cut forces every crossing edge onto the other page. Exactly 16 distinct crossing sets per demand survive planarity. By swapping both pages we fix the first forced crossing set onto page 0, without loss of generality. For the other two demands enumerate both page choices. Exactly 32 oriented triples survive disjointness and planarity, giving 16 distinct forced scopes. Exhaust every assignment of the remaining frame edges. All 16 scopes fail.

Two independent implementations completed without caps:
- C++ Boost: 760 completion states, 10,162 planarity calls including scope generation.
- Python NetworkX: 25,941 cached completion states, 29,482 cached planarity states; different exhaustive branching algorithm. Literal clique and target hash checks.

Replay the Python checker directly in this directory with NetworkX installed. For C++ first run parent replay.py, then compile `g++ -O3 -std=c++17 framecuts.cpp -o framecuts` and run `./framecuts < ../graph.txt`. The Python checker checks the labelled premises needed for the C++ frame theorem. Receipts record completed runs. The archive delivered in chat also contains the banks and search code.

## Constructive implications for A and B

Any graph containing this frame and three covered K8s with the stated terminal and singleton-hinge pattern is nonbiplanar, regardless of the remaining donor wiring. Do not merely remask the same configuration. A successful new construction must alter at least one of those premises (while preserving the independently checked chromatic demand). This is a transferable prefilter, not a general exclusion of three-donor constructions. No claim about another exact target without checking its own literal premises.

## Earlier bounded work

Four 40,000-step fixed-exterior proxy bank runs produced 2,441 saved charts (counts across runs); no count improvement. Relaxed private donor banks reached 100/101 for each outer module, but assembly failed. Four 15,000-combination trials found 2,946 planar donor unions. Individual frame insertion menus produced 1,136 distinct candidates with upper bound >=337 (ten with 339). Exact frame DFS capped; SAT at 337 reported 802 UNSAT and 57 CAP; at 336 reported 793 UNSAT and 28 CAP. These bounded search outcomes are not used in the full graph exclusion proof. No new global record. No computation remains running.

Agent C's original one-graph mission terminates under the owner's explicit stop condition: full nonbiplanarity rigorously established and independently replayed. The Earth–Moon lower bound stays 9.
