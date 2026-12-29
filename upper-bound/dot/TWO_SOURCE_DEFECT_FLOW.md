# Arbitrary-order signed flow repair of the low-low defect

29 Dec 2026, 23:23 UTC. Direct partner to [WEIGHTED_DEFECT_DEGREE11.md](WEIGHTED_DEFECT_DEGREE11.md) and [SIGNED_PATH_AVALANCHE.md](SIGNED_PATH_AVALANCHE.md). The weighted proof forces an edge xy with d(x)=11 and d(y)≤12 in any minimum counterexample, independently of all high vertices. This note converts that edge to an exact **two-source** list-extension criterion whose search and coefficient evaluation have no graph-order bound.

## Theorem: signed unit-capacity DAG flow coefficient

Let an arbitrary finite graph G admit an ordering of a nonempty deleted set D=(v_0,...,v_m). Let O be the orientation on G[D] from earlier to later; write a(v)=outdeg_O(v). For k=11, given any proper coloring of G−D, the residual lists satisfy

    f(v) = k − d_G(v) + d_{G[D]}(v).
    f(v)−1−a(v) = k−1−d_G(v)+#earlier D-neighbors.

Choose nonnegative integer vectors b(v),s(v) with equal total r, where
 b(v)=max(0,a(v)−f(v)+1) at the initial forced deficient vertices, zero at others, and s(v)≤max(0,f(v)−1−a(v)) at slack vertices. Require a(v)−b(v)+s(v)≥0. If

    C(b,s)= sum_{F⊆E(O), out_F(v)−in_F(v)=b(v)−s(v) for every v} (−1)^|F|

is nonzero, then G[D] is f-choosable; hence the exterior coloring always extends.

Proof: take P=product_{u→v}(X_u−X_v). Selecting every first term gives exponent a. Selecting the second term for the exact edge subset F changes exponents by −out_F+in_F and gives sign (−1)^|F|. The coefficient with target a−b+s is exactly C(b,s), regardless of number of possible path decompositions. The target exponents are nonnegative, sum to the edge count, and strictly below f by the deficit/slack bounds. Combinatorial Nullstellensatz gives list extension. No planarity, no graph-order restriction, and no bounded length assumption in this argument.

For initial x11 and adjacent y12, force-delete x then y, then any greedily eligible vertex of current degree≤10. The only deficits are b(x)=b(y)=1. If y11, b(y)=0 and one source also works. In a minimum non-11-colorable graph, **every such ordering and every allowable pair of slack sinks must cancel exactly**, or the contradiction above applies. Two units may terminate at the same slack vertex if it has capacity≥2.

## Exact flow recurrence (arbitrary number of vertices, fixed source count)

Process vertices in topological order. Partial state is the multiset of pending destination vertices of already selected edges, and, when searching all sinks, the multiset of terminated demand units. At vertex v, remove its pending arrivals. If j arrive, introduce b(v) units. Choose to terminate s(v) units (fixed target or any allowed slack, respectively). Choose an unordered set of exactly j+b(v)−s(v) **distinct outgoing edges**; append each destination to the pending multiset, multiply the signed state count by (−1)^{number chosen}, aggregate identical states. A state with negative demand or infeasible outdegree contributes zero. Empty pending multiset at the end with the requested total terminated demand yields the coefficient.

Every edge subset with the required divergence determines exactly one transition sequence and is counted once. This is crucial: simply counting pairs of edge-disjoint paths may overcount at vertices where both paths meet or exchange destinations. Aggregating pending multiplicity does not lose constraints since outgoing edges from different vertices cannot be the same edge. At most r units are pending/terminated; fixed r gives polynomially many states in |D| (r=2 is the intended case). The method can search every possible sink pair for a fixed deletion order, not just a prescribed terminal path length. A nonzero coefficient is a rigorous certificate even if the order search itself is heuristic. A zero coefficient or missed order is UNKNOWN, not an absence theorem.

## Existing fixed 492-vertex barriers, direct list repair without identification

Both tbA and p78bar are published all-low stress controls, independent original degree-11 sets, 24 roots each, two verified triangulated layers. They previously defeated simultaneous local single-pair path identification or ordinary one-root propagation; the later Gallai bootstrap did succeed. Here use **no identifications, only original graph edges**, test every oriented low11→low12 edge (264 per control), with deterministic greedy orders or a few alternate eligible orders. Stop on first exact nonzero coefficient or after a prefix cap of 80. This is a targeted probe of the weighted defect repair theorem on fixed known obstacles, not a new graph-order frontier.

Results:
* tbA: 264/264 edges; 255 first deterministic order, 8 minimum current degree, 1 maximum earlier-neighbor order. Longest deletion prefix 68, largest forward nonzero state count 52.
* p78bar: 264/264; 257 first deterministic order, 7 minimum current degree. Longest prefix 77, largest state count 68.

All 528 integer coefficients independently checked by a separate **reverse-direction fixed-demand recurrence**: reverse the DAG, exchange source and sink divergence, enumerate distinct outgoing edge subsets with memoized pending multiset (no forward sink search). It checks every listed order, source degrees and adjacency, target exponent nonnegativity, sum and strict list bound, and coverage of all edges. 528/528 agreed exactly. Max memo size 5893 (tbA),4042 (p78bar). Input layers are in [gallai_bootstrap_controls.json](gallai_bootstrap_controls.json), provenance and true planarity established there. These are known colorable controls, and both have Δ12 which is separately settled conditionally using BK; not evidence that arbitrary-high critical instances must behave this way. The significant step is a direct unbounded-order exact criterion for the **unavoidable weighted defect**, without relying on planar identification.

Files:
* [two_source_flow.js](two_source_flow.js) forward search, exact BigInt;
* [two_source_flow_controls.json](two_source_flow_controls.json) all 528 exact witnesses;
* [verify_two_source_flow.js](verify_two_source_flow.js) independent reverse checker.

    node verify_two_source_flow.js gallai_bootstrap_controls.json two_source_flow_controls.json

## Actual all-order proof target

Prove that some greedily reachable order from the globally lightest edge xy (x11, y11/12) has a nonzero flow coefficient. At the very least, every min counterexample forces cancellation for all prefixes, all valid order choices, and all slack sink patterns. In that case try to derive structural constraints on the two-unit recurrence frontier (including triangles around xy, block structure, and high barriers; unlike a one-root seed, the forced xy edge immediately activates low common face apexes). Do not interpret control success as occurrence or extend generic finite graph order. Need arbitrary high-degree unavoidability or another all-order proof.
