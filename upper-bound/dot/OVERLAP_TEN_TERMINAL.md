# Terminal size-ten overlap impossible: direct Hall enumeration, two exact methods

29 Dec 2026, 05:08 UTC. **Complete finite local theorem with independent full replay, no SAT solver required.** Extends terminal overlap-ten reduction. Context as OVERLAP_NINE_TERMINAL and TERMINAL_CONSTELLATION.

For terminal S=A intersect B of size10, union degree<=9 (all three non-j colours seen outside), so d_S>=5, and maxdegree8 gives d_S<=8. Thus complement D has min degree1, maxdegree4. Flags h_A,h_B satisfy h_A+h_B<=d_S−5, with d_S8 forcing both high. Reject K8 in S; reject K7 with two exterior heavy neighbours as in OVERLAP_EIGHT_TERMINAL; force K5 cores of induced K7-minus-edge high; enforce Gallai low subgraph in each flag. These are necessary and independent of any realization.

Each single-member flag H has exterior forbidden-colour upper bound f_v=7−d_S(v)+h_v=d_D(v)−2+h_v∈{0,1,2}. For any partition of S into AT MOST seven independent classes P (cliques in D), each group's common list has length at least max(0,7−sum_{v∈P}f_v). If ascending sorted lower bounds satisfy l_i>=i for all i=1..k (#classes), Hall guarantees extension for ALL arbitrary exterior lists. The key improvement over terminal9 code is allow fewer than seven classes. Preliminary exact sampling of terminal10 cases with only 7-class partitions found most residual flags already witnessed by a single four-, five-, or six-class colouring partition. Thus no SAT needed with the correct general Hall test.

[terminal10full.cpp](terminal10full.cpp) enumerates all g6 D from geng -q -d1 -D4 10, all labelled degree flags and compatible pairs, recursively checks Gallai forest and K7-e cores. Enumerate EVERY independent-class partition into <=7 classes (class size <=5 by D maxdegree4) and sorted common-list Hall test. All relevant flags reduced. [terminal10alt.cpp](terminal10alt.cpp) independently uses Tarjan Gallai blocks, common-neighbour clique test for K7-e cores, and a **capacity-slot recursion**, not partition enumeration: seven Hall slots with integer capacities 0..6, assign a D-clique of sum f to any available slot with capacity at least that sum. Always choosing the smallest adequate unused slot is without loss: if this slot was destined for a later class, exchange it with the larger slot intended for current class. Recursively choose clique containing least uncovered vertex, memoize failures (remaining vertex mask, unused slots). Cover all vertices by <=7 disjoint D-cliques. Such assignment equivalent to sorted Hall lower bounds; slots can remain unused.

Both independently run geng -q -d1 -D4 10 i/8 for i0..7, exact matching per-shard counts [terminal10_replay.txt](terminal10_replay.txt):
    92,905 D graphs
    K8 rejected1, heavy-neighbour rejected10, no compatible pairs49,715
    remaining pre-list graphs43,179
    relevant labelled individual flags1,141,361
    compatible labelled flag pairs7,008,609
    all1,141,361 flags Hall-reducible; zero remaining graph, flag or pair.
No need to trust a SAT solver or external graph data. Reproduce g++ -O3 -std=c++17 and nauty2.8.9 geng commands above. The proof is complete independently within the specified local shape constraints.

Consequences: all original pair intersections<=10 imply terminal pair shape K6/K7/K8 only; nine and ten impossible. The terminal triple classification and mixed constellation argument remain valid. **H3 fully excluded in max-overlap<=10 regime without low-heavy K7 exception**, conditional on the existing low-member exclusions. For H4 the K7 low-heavy pair exception remains unless all A candidate classes have >=4 j-open and T_j<=16 (TERMINAL_CONSTELLATION). Earlier safe-only T_j<=35 argument still holds when no bad K7 pair because two original members' union size>=2*23−10=36>35, so unique all-j-closed prehit possible. At most six pair overlap dangerous-family bound T48 separate.

In a SAME residual R with maxdegree8, two distinct members intersecting size<=10 now can only overlap in literal K7 all degree7 in both (RESIDUAL_FIRST_RETURN_CUT). Both order>=30. This result may help exchange/sink method but does not prove all-order overlap bound.

No universal upper bound 11, no lower-bound search.
