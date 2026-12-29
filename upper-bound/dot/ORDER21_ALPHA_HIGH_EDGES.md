# Independence restriction for order-21 K7-free critical graphs

29 Dec 2026, 02:14 UTC. **Hand result, unreviewed externally.** If F is vertex-8-critical of order 21, max degree eight, K7-free, with e(F)>=82, then alpha(F)=3. This is a restriction, not exclusion. We can assume F edge-minimal spanning critical where applicable; the proof itself only uses vertex criticality of F, and a chosen edge/vertex-7-critical J.

## 1. Two-join extension through order21

As in ORDER20_76_NO_K7, any 7-critical J with order<=12 and maxdegree<=8, no K7, is K4 join C5 by Gallai's join theorem; its apex clique is saturated. If the exterior of this join is 6-colourable, use the previous unused-seventh-colour extension (the cycle vertices have at most two exterior neighbours). Otherwise when |F|<=21 the exterior contains another 7-critical J' of order<=12, hence a second disjoint K4 join C5. There are at most three vertices R outside the two induced joins, none adjacent to any saturated apex.

Colour the two cycles with two disjoint triples of the seven colours, each apex clique with its four complementary colours. For zero or one remaining vertex, the unused seventh cycle colour suffices. For two, if adjacent, one gets the seventh colour and one gets a singleton class on a cycle it does not meet fully (it cannot meet all ten cycle vertices). For three, select distinct x,y in R such that x misses at least one vertex of the first cycle and y misses at least one of the second. Such a selection exists: at most two vertices can meet either cycle fully (each cycle vertex has at most two exterior neighbours), so both candidate sets are nonempty. If no distinct choice were possible they would both be the same singleton, so the other two R vertices would meet both cycles fully, forbidden by degree eight. Make a missed cycle vertex the singleton colour class in each cycle (C5 minus it is bipartite), give x and y those different colours, and the third R vertex the unused colour. In all cases a proper seven-colouring of F results. Thus any 7-critical subgraph of F of order<=12 is impossible.

## 2. Assume an independent four-set T

Let E=e(F) in {82,83,84}, T independent order four, and J an edge/vertex-7-critical subgraph of F−T. Since F has respectively 4,2,0 vertices of degree seven (the others degree eight), any exterior of size k has degree sum >=8k−2(84−E), and >=7k. Its induced edge count <=binom(k,2)−6, because T is independent. The lower bound E>=e(J)+degree sum exterior−exterior edges then excludes

* order J17 (k4; e(J)>=56): even the weakest E82 exterior sum gives E>=84, and for E83/84 the bound increases;
* J16 (k5; e(J)>=52): E>=84 at E82, increasing with E;
* J15 (k6; e(J)>=49): E>=84 at E82, increasing with E;
* J14 (k7; e(J)>=46): E>=83 at E82, increasing by two per increment of E.

These lower bounds use the non-Ore KY inequality. The <=12 case was just excluded. Thus |J|=13, e(J)=j>=41.

Write U=V(F)−(V(J)∪T), of size four. The exterior is K4 join I4 minus r edges, 0<=r, and let z=e(F[J])−j>=0. Degree-eight count in exterior is

    h_ext = (22−r)+(E−j−z)−56 = E−34−j−r−z.

Since h_ext>=8−2(84−E), we have r+z<=126−E−j, in particular r+z<=44−j. Let m_v count missing exterior edges incident to v and h_v=1 for degree eight, 0 otherwise.

### j=41 (balanced Ore)

Use the standard balanced Ore colouring from ORDER20_76_NO_K7, with its saturated endpoints sharing p. At most three extra J edges can be avoided in its K5/K6 palettes. All T can take p. Every U vertex has a list of at least 5−m_u non-p colours (actually 6−h_u−m_u), since its exterior neighbours number 7−m_u. The total deficits from list size five are at most 2r<=6, and each m_u<=3. Hall yields distinct colours for U: sizes k=1,2,3,4 could fail only if the corresponding deficits sum to at least k(6−k), respectively 5,8,9,8; k1 also impossible by individual bound. Thus F seven-colourable.

### j=42 (classified two-outer-K4 shape)

Use the same colouring as before (saturated apex w and one middle vertex m sharing p, avoid at most two extra J edges). At most one T vertex t* is adjacent to m and cannot take p. Other T vertices get p. Every U list has length>=5−m_u, and t* if present has non-p list length>=3−m_t*, since p is already forbidden at t*. Here r<=2.
Each U list >=3, t* list>=1. For a subset of at most three groups, Hall is immediate. Four groups cannot have union <=3: at least three U lists would have to lose two each from five, beyond total deficit 2r<=4. Five groups could have union <=4 only if all four U vertices have a missing incident edge, hence r=2 and both missing edges are disjoint U−U pairs. In that case merge one nonadjacent pair, whose non-p lists each have >=4 and intersection>=2. The other two U lists are >=4 and t* list>=3, so Hall on four groups holds. If t* absent omit its group. Contradiction.

### j=43,44 (arbitrary seven-colouring of F[J])

By criticality choose a proper seven-colouring of F[J]. Now r<=1. Each U vertex forbids at most h_u+m_u colours (0 or 1, except at most two U vertices may forbid 2). We want a three-colour palette P to cover all four T lists, and assign its complementary four colours distinctly to U. Hall on U restricted to the complement fails only if a colour forbidden at all four U vertices lies outside P: every U list size>=2, and among any three U vertices at least one has list size>=3 (at most two U vertices forbid two colours). The common-forbidden set, if nonempty, is a singleton q because some U has at most one forbidden colour. Thus at most one required colour q in P.

Each T vertex has full list size>=4−h_t−m_t. If r=0 or the missing edge is U−U all four lists have size>=3. The same holds when the missing T−U edge has a low T endpoint. Four subsets of a seven-colour set with sizes >=3 always have a transversal of size <=2: form compatibility graph on the four lists (edge means nonempty intersection). If it has two disjoint edges choose one colour in each intersection. Otherwise its nonempty edges form a star or a triangle; a star (also empty graph) has three pairwise disjoint lists, impossible since sizes sum>=9. A triangle with an isolated fourth list has each of the three other lists in a universe of size at most four (outside isolated list), so they have common intersection, and one further colour from isolated list suffices. Therefore can select P covering T, also containing q if needed.

If the missing T−U edge has high T endpoint, that endpoint's list might be size two. If there is no common-forbidden q, three colours still suffice (the other three T lists have sizes >=3 so some pair intersects). If q exists, the three unaffected U vertices must each be high, since each forbids q yet has no missing edge. This exceptional case requires r=1,j=43,E=82 (because r+z<=126−E−j). Then h_ext=4, so exactly three unaffected U and the high T endpoint are high; the other three T lists have size>=4. The list sizes >=2,4,4,4 admit a two-colour transversal: again two disjoint compatible pairs suffice; no star possible; in the triangle-and-isolate case the isolated list must be the size-two list, and the three size-four lists in at most five colours share a colour (their complements have total <=3 in a 5-set). Choose P including q. In all cases pad P to three colours, Hall colours U from its complement, and T uses P. This colours F, contradiction.

Together these show there is no independent four-set at orders/edge counts in the statement. Since vertex-criticality gives a seven-colouring of F−v on twenty vertices, an independent triple always exists. Therefore alpha(F)=3.

### Consequence for the next SAT approach

For E82..84, Q=complement F is K4-free, has no independent seven-set, and degrees 12 or 13 with exactly 4/2/0 degree-13 vertices. At E84, relative to a triangle T in Q let outside zero/single/double adjacency types have respective totals z, s, b. The incidence count gives z+s+b=18 and s+2b=30, hence s=6−2z, b=12+z, 0<=z<=3. Each double type B_i independent (K4-free), size<=5 (B_i plus t_i independent, no independent7). The possible zero-types cannot be dismissed without further work: a claw-free proof needs exclusion of smaller 7-critical subgraphs after deleting an independent triple, not merely the alpha restriction. This is an explicit next finite target, not an all-order result.