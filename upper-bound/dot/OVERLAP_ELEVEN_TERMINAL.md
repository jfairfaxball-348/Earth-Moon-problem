# Terminal overlap eleven excluded by maximal flags, Hall, and 22 DRATs

29 Dec 2026, 05:21 UTC. **Complete finite local theorem and complete independent replay.** Extends the all-order terminal hitting regime to max intersection eleven, subject to the H4 low-heavy K7 issue as in TERMINAL_CONSTELLATION. No universal proof.

## Monotonic maximal pair reduction (useful at every size)

For terminal pair S on n vertices, 5<=d_S<=8 and h_A+h_B<=d_S−5, where h are member degree-eight flags and d_S8 forces both high. Let P=degree5, X=degree6, Y=degree7 or8 in S. Any admissible pair of flags can be increased coordinatewise to a MAXIMAL pair
    H_A=Y union X1, H_B=Y union (X−X1)
for some subset X1 of X. This respects the union degree upper bound, and both induced low sets P∪X1 and P∪(X−X1) remain Gallai forests because induced subgraphs of Gallai forests are Gallai. Any K5 core of induced K7-e must be high in both flags, so if a core vertex lies in P or X reject the whole S. For testing this last condition, a core vertex has >=6 neighbours in S, so only degree-six vertices in X need be checked: its full six-neighbour set must induce K6-e if it is such a core vertex. The primary and alternate perform equivalent core checks.

Increasing flags only SHORTENS list lower bounds d_S−h; if a maximal pair has one member universally list-colourable, the corresponding original smaller flag is too (trim lists as necessary). Hence it suffices to check the above maximal splits, up to swapping A/B. No assumption of actual critical member at maximal flags.

## Exhaustive n11 check

D=complement S, min degree 2, max5. [terminal11max.cpp](terminal11max.cpp) uses exact Tarjan low-component Gallai checks and direct Hall capacity-slot DP as in terminal10 alt. For each compatible maximal pair, try either flag: weight f_v=7−d_S(v)+h_v∈{0,1,2}. Cover vertices by <=7 disjoint D-cliques, each group's sum weights fitting a distinct slot 0..6, using smallest sufficient slot and recursively selecting clique containing first uncovered vertex. This guarantees sorted common-list lower bounds satisfy Hall. If neither maximal flag quick-reducible, test K8/heavy-neighbour exclusion (no cases here) and emit remaining pairs for exact list test.

[terminal11alt.cpp](terminal11alt.cpp) and speed-identical-core variant [terminal11altfast.cpp](terminal11altfast.cpp) independently use recursive cut-vertex Gallai test, different equivalent forced-core test, and explicit clique-partition DFS with histogram Hall partial-pruning instead of memoized capacity slots. Both complete all128 shards of nauty2.8.9 geng -q -d2 -D5 11 i/128; per-shard counts and literal residual lines agree exactly:
    14,667,433 complement D graphs
    4,375 forced-core incompatible
    6,145,039 no compatible maximal pair (Gallai)
    8,517,999 graphs fully Hall-reduced
    41,760,885 compatible maximal flag pairs
    41,760,922 quick Hall tests
    20 graphs remaining, 22 maximal pairs
    K8/heavy rejection of residual:0.
Source, exact per-shard lines and residual graph/pair sets in terminal11_replay.txt and terminal11_remaining.txt.

[terminal11list.py](terminal11list.py) plus batch continuation terminal11list_rest.py perform exact arbitrary list CEGAR for all42 relevant individual flags of these 22 pairs. ALL42 REDUCIBLE. To independently prove elimination of every pair it suffices to certify ONE flag per pair. [terminal11verify_hall.py](terminal11verify_hall.py) selects a smallest proof-partition set per residual pair, total22 individual witnesses, 59 proper partitions. It independently validates each partition and reconstructs exact forbidden cardinality via elementary subset clauses, fixed-row palette symmetry, and exact Hall witnesses (chosen class subset and commonly forbidden colour subset count>=8). Pinned CaDiCaL/drat-trim all22 independently VERIFIED, exact coverage of every residual pair checked. All partition logs and proof hashes committed. Thus full terminal eleven exclusion independently certified. No lower-bound construction or unreviewed extrapolation.

Consequences: max original overlaps<=11 imply terminal pair intersections only K6/K7/8-shapes, same triple and hyperedge cover classification. Combined with TERMINAL_CONSTELLATION, H three-colourable entirely excluded in that regime with NO large-large K7 exception. For H4 only pair-only low-heavy K7 with fewer j-open candidates remains, mixed constellation budget unchanged; safe-only unique fully-j-closed prehit at T_j<=34 (two member union>=46−11=35). Larger overlaps>=12 remain. Same-residual F in maxdegree8 R can meet another member in <=11 vertices only a literal K7 all degree7 in both (and each member order>=30). New all-order local overlap threshold raised one more. Universal upper bound still12.
