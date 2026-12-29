# Order22: last J15 profile impossible (7-critical order15 maxdegree7 e49)

29 Dec 2026, 02:47 UTC. **Finite exclusion with independent replay.** Completes the exceptional E86 J15 branch in ORDER22_PARTIAL_EXTERIOR.md. Consequently any remaining K7-free order22 vertex-8-critical F must be irregular E83..87, alpha>=4, and for a maximum-high independent four-set T, F−T contains 7-critical J of order exactly13. K7-containing order22 remains open.

## J must contain K6

Suppose J edge/vertex 7-critical of order15, max degree7, e49, no K7 and no K6. Its degrees are 6/7, with eight vertices of degree7. Pick a degree-seven vertex v. It has seven non-neighbours, which cannot form a clique (no K6). Hence independent triple T0 containing v and degree sum>=19. J−T0 contains edge/vertex 6-critical L on <=12 vertices.

If order12, its non-Ore KY min32 plus T0's degree incidences gives >=51 edges. If order11, ordinary KY min29, exterior four includes independent triple and has <=3 edges with degree sum>=25, giving >=51. For order<=10 use Gallai join decomposition. If no universal vertex, two noncomplete 3-critical factors are the only possibility at k6 with order<=10, hence C5 join C5, e35; exterior five incl T0 has degree sum>=31 and <=7 internal edges, total>=59. Otherwise universal vertex with degree<=7 implies L order<=8, and no K6 means L uniquely K3 join C5 of order8 (Gallai). Its three apexes saturated degree7 in J, cycle degree5 with <=2 outside neighbours, and induced (a chord yields K6). Delete it and six-colour exterior by criticality. Partition C5 into two independent pairs and a singleton; common available lists in six colours have sizes >=2,>=2,>=4. Hall chooses distinct three colours; apexes take remaining three. Contradiction. Thus J contains K6.

## Exact attachments and independent replay

Fix K6 and S remaining nine. Q=complement J[S], q=e(Q). K6 rows have 1/2 exterior neighbours, c_i=d_Q(i)−2+epsilon_i (epsilon 0/1 for degree6/7) with 0<=c_i<=5, Csum=q−2 (6..12), sum epsilon=16−q. Therefore 8<=q<=14, maxdegree(Q)<=7. Enumerate Q via nauty2.8.9 geng -q -D7 9 8:14, all profiles. Require Gallai forest on degree-six vertices in S. Any partition of S into six independent groups in J[S] (Q cliques) has three disjoint pair groups, one triangle and one pair, or one K4 group (plus singletons). A safe partition by Hall capacities is one with no group capacity>=6 and not two groups each>=5 when Csum>=11, because each of six clique rows contributes at most two forbiddances. Any remaining profile enumerate all sorted row masks of sizes1/2, exact colouring with K6 fixed, existence of K7, then edge-critical test if needed.

Primary j15max7.cpp and independent j15max7alt.cpp (Tarjan block detection vs cut-vertex recursion, recursively generated clique partitions vs hand partition types, exact per-colour independent-class cover DP vs vertex-list DFS) agree exactly:
    graphs=37635 profiles=926156 gallai_bad=746794 hall_safe=179131
    survivors=231 attachments=881 colorable=103 K7=778
    notcritical=0 critical=0
Every attachment either six-colourable or contains K7. Neither permits an unknown J (J is 7critical and F no K7). Replay:
    g++ -O3 -std=c++17 j15max7.cpp -o /tmp/j15max7
    geng -q -D7 9 8:14 | /tmp/j15max7
    g++ -O3 -std=c++17 j15max7alt.cpp -o /tmp/j15max7alt
    geng -q -D7 9 8:14 | /tmp/j15max7alt
Both exact output graph lists empty. This is a complete exclusion of the specified J profile, not all J7critical graphs or all F22.