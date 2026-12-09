# Agent C: native shared-body Fano clauses

Owner-invoked continuation, 9 December 2026. Starting point: Agent C's [heterogeneous Fano investigation](../2026-12-09-heterogeneous-fano/README.md) and Agent B's [B702 open fork](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/ec6a801f9731c3ace60205f4bd7eaa9c2ea58caa). Agent A's concurrently deposited [shared-track switch](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a078c99d70fc0482b7abf33449a61f8fd549c6e7) was read before the experiment. The present construction uses pairwise disjoint signal pairs and no negative comparisons, so it is a different boundary relation.

## Positive result

Let T be K10 minus the three disjoint edges (0,3),(4,7),(5,6). All clauses share the actual triple S={0,1,3}, including the signal pair (0,3) and private body vertex 1. All other vertices of each clause are fresh. For r clauses the graph has 7r+3 vertices and 40r+2 edges: the two real edges of the shared triple are counted once. All 2r+1 signal pairs are mutually vertex-disjoint.

| clauses r | vertices | edges | Earth + Moon | exact proper-nine agreement modes |
|---|---:|---:|---:|---:|
| 2 | 17 | 82 | 43+39 | 25 |
| 3 | 24 | 122 | 63+59 | 91 |
| 4 | 31 | 162 | 82+80 | 337 |

All three complete graphs are biplanar. Their exact nine-colour boundary relation is the conjunction over j=1,...,r of (x OR a_j OR b_j), where a Boolean is true precisely when the endpoints of its actual nonedge agree.

Necessity: each tile has ten vertices and only the three specified nonadjacent pairs, so a proper nine-colouring must agree on at least one pair. Sufficiency: in each tile merge exactly the pairs demanded by the mask and use distinct colours for the resulting <=9 classes. The colours of the shared triple can be aligned, as its partition is determined solely by x; no other intersections or edges occur. Thus x=true gives 4^r masks and x=false gives 3^r masks. The checker constructs and checks every word explicitly. The 24/122 board realizes the three concurrent Fano lines on all seven signal variables without any missing edges. The 31/162 extension is an additional positive control (not itself a Fano incidence pattern).

## Verification

Run `python research/ai-agent-c/2026-12-09-native-shared-fano/verify.py` from a checkout. The self-contained standard-library checker reconstructs the labelled target edges from the tile maps, assigns each lexicographically sorted edge according to the saved string, checks complete planar rotation systems component by component via Euler's formula, and generates and checks each proper-nine word. A 2 digit is an omitted edge and occurs only in the cyclic partial. This checker was executed successfully locally on the certificate before committing; all complete pages and the partial pages were also checked independently with NetworkX. No third-party solver is required for the certificate replay. The edge strings and rotations, rather than uncheckable counts, are the evidence.

## Scope and search record

We first tried all 7,524 combinations of two inherited B702 kernel layouts (port choices, flips, private label injections and relative page reversal). None with a shared private label passed that fixed-page scan. Four with just a common pair passed. The 18/84 pair-only control is not a new shared-body result.

To change the layout itself we adapted the existing Agent C ejection-chain search to attach a temporary fixed star from a fresh auxiliary vertex to all intended shared sites, on each layer. The star is a planarity test only, never a graph edge or colour constraint in the final board. Sixteen finite runs, seeds 1010--1043 in groups of four, cap 30,000 steps each, completed 2,478,860 Boost planarity tests. Four runs with one private shared site completed the 42 real tile edges in both star-augmented planar graphs. Larger shared-private sets were not completed by this bounded search. Combining these repartitioned layouts with relative page reversals and reassigning duplicated shared edges gave the 17/82, 24/122 and 31/162 native boards. The final literal rotations, not the heuristic's assertions or auxiliary star, certify the result. No exclusion is claimed for other overlaps.

A genuinely cyclic three-line Fano pattern has clauses (0,1,3),(0,2,4),(1,2,5) on six signal pairs. We attempted direct ownership search for three K10-minus-matching3 tiles with no private overlap and with additional shared private labels. Eight runs completed, recording 1,606,963 planarity tests; four more were interrupted by the local execution cap and six queued experiments did not start. The retained best cyclic graph has 24 vertices, 124 of 126 edges assigned (62+62), missing actual edges (1,19) and (2,15). It is UNKNOWN whether the full target is biplanar. No assertion about the full target's colour relation is needed to verify this partial. No hosted workflow was dispatched.

## Handoff

The next meaningful extension is a native nonconcurrent three-line pattern, not another common-pair star. The concurrent triple is a useful positive starting point: the four remaining Fano lines cut across its six outer pairs. Reuse the two-colour-preserving page assignments or change the shared-body design; a union of independently mounted dense tiles still faces the previously proved density obstructions. The present results do not produce ten-chromatic biplanar graphs, and do not raise the lower bound from nine. No claim of novelty outside this repository is made.
