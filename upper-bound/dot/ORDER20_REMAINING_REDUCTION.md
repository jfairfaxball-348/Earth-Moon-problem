# Order 20: no-K7 reduction for the remaining edge counts

29 December 2026, 01:57 UTC. **Derived restricted reduction.** Combined with ORDER20_K7_HALL_MATCHING, this rules out every irregular 8-critical graph on 20 vertices with max degree≤8, assuming the earlier finite results. It reduces the regular case to four prescribed complement type partitions. This is not yet an exclusion of those partitions or an all-order proof.

Let F have order20, degree bound 8, chromatic number 8 and be vertex-critical. Take edge-minimal spanning 8-critical subgraph (edge/vertex critical). Its edge count E is in 76..80. Assume no K7, since ORDER20_K7_HALL_MATCHING excluded all K7-containing cases. The non-Ore bound and degree-cap argument as before apply.

For E=76 use ORDER20_76_NO_K7. For E=77, choose an independent triple T with at least two degree-eight vertices: F has 14 degree-eight vertices and a degree-seven vertex misses ≥7 of them, so the missed set cannot be a clique. For E=78,79 choose T with all degree-eight vertices: each degree-eight induced subgraph has at least16 vertices, so if its independence number≤2, its complement would be triangle-free with maxdegree≤6 (neighbourhoods are cliques in F; no K7), but it has min degree≥7. Contradiction. If E=80 every vertex is degree8, and any independent triple works. Such a triple exists because deleting a vertex allows seven colours on 19 vertices.

Let J be an edge- and vertex-7-critical subgraph of F−T, |J|≤17. For E=77..79 min degree sum of T is respectively 23,24,24. KY minima for J of orders17,16,15,14 are 56,52,49,46. These orders are not 1 mod 6 so the non-Ore bound applies.
- J17: requires E≥79,80,80 respectively, each impossible.
- J16 exterior four incl T, at most3 internal edges, degree sum≥d(T)+7, so E≥79.
- J15 exterior five incl T, at most7 internal edges, degree sum≥d(T)+14, so E≥79 (E77),80 (E78/79).
- J14 exterior six incl T, at most12 internal edges. For E77,78 cost gives E≥78,79 respectively. For E79 cross≥24+21−24=21>112−2*46=20, impossible.
For E80, J15/16 are even more expensive since all exterior vertices degree8, and J14 cross≥48−24=24>20. J17 can occur only with e(J)=56, J spanning and induced in F−T by equality (24 independent T edges).

If |J|≤12 the join argument of ORDER20_76_NO_K7 applies unchanged, including the case of two disjoint K4∨C5s leaving two vertices. It gives a 7-colouring.

## J order13 for E=77..80

The seven exterior vertices include independent T, so they induce K4∨I3 minus r edges, r≥0. Write U for the four other vertices, j=e(J), and z=e(F[J])−j≥0. Number of exterior degree-eight vertices is

    d8_ext=E−j−31−r−z,

and exterior cross edges are E−j−z−18+r ≤104−2j−2z, giving

    j+r+z≤122−E.

The selected T has at least g degree-eight vertices, g=2,3,3,3 for E=77,78,79,80, respectively. Thus j+r+z≤E−31−g as well. For E77/78 combine to obtain j≤44 and r+z≤44−j. For E79 the slack bound gives j+r+z≤43; for E80 it gives j+r+z≤42. KY gives j≥41.

For j=41 the balanced 7-Ore argument from ORDER20_76_NO_K7 applies for all these cases: r+z≤3, the saturated endpoints share colour p, up to three extra J edges can be avoided in colouring its two other cliques, T gets p, U has lists of six non-p colours of size≥4−m(u) with at most three missing exterior edges. Independently checked list extension colours U.

For j=43 or 44 use arbitrary seven-colouring of F[J]. For E77/78 the bounds give r≤1 or r=0 respectively; U contains at most 44−j−r degree-eight vertices because T already uses g. For E79 only j43,r=z=0 possible, U has at most two degree-eight vertices. These conditions give exactly the same Hall test on U as ORDER20_76_NO_K7 (U has at most two high vertices when r=0 and at most one when r=1). Each vertex of T has at least three available colours, except possibly one missing T-U edge vertex may have two; the three lengths sum≥8. Thus choose at most three colours covering T and containing the one required colour to avoid U's Hall obstruction. The other four colours properly colour U as proved before.

For j=42 use the classified J shape from ORDER19_NO_K7_REDUCTION: two outer K4s A,B, middle K4 P∪R of two pairs, apex w universal to A∪B, join A−P/B−R. At most two extra edges for E77/78, at most one for E79 and zero for E80. Colour apex and a middle vertex m with p; colour other middle vertices distinctly and outer K4s as in ORDER20_76_NO_K7, avoiding at most two extra edges. All T can receive p except possibly t* adjacent to m. For E77/78, the induced graph on U+t* has at most 3−r degree-eight vertices because at least g−1 high vertices of T are outside this set. The independently checked list-extension cases from order20 therefore apply (r≤2 and at most 3−r high in these five vertices). For E79, r≤1 and at most 3−r high in U. At r=0, U lists≥4, one≥5 (some U low) and t*≥3, so Hall yields distinct colours. At r=1, at most two U are high; if an unaffected low exists it supplies list≥5, and lists of other U≥3 with at most one ≤3 when the missing edge is U-T, or at most two ≤3 for U-U. Hall for at most five is immediate (t*≥2 if U-T miss, ≥3 otherwise). If no unaffected low, the missing edge must be U-U, both unaffected high, and both affected low lists≥4; merge the nonadjacent endpoints on a common non-p colour (intersection≥2), other U lists≥4 and t*≥3, so Hall on four groups. If t* absent simply omit its class.

For E80 and j42, r=z=0, so exterior is full K4∨I3 and all vertices degree eight. If a middle vertex m has a U-neighbour, choose it as the one using p; all T can use p, and U has list lengths≥4 among six non-p colours, enough for its K4. Otherwise all four middle vertices have their one exterior neighbour in T; apex w has none. Choose any m to share p. Each U has exactly two J neighbours lying in A∪B, and t* (if present) has at least three non-p choices. For this unaugmented J, the seven-colouring of A and B may be independently permuted within each outer K4. We can ensure the four U lists of non-p colours are not all the same four-set. If they already differ or some has length≥5, done. Otherwise the two J neighbours of every U use the same two distinct non-p colours. No J outer vertex can have more than two U neighbours (it has degree six in J). Hence two U vertices have different unordered neighbour pairs. Take an outer vertex x in their symmetric difference. If all four distinct pair vertices lie in x's same outer K4, the pairs are disjoint and their two-colour sets cannot have been identical. Otherwise the union occupies at most three vertices of that outer K4, so swap x's colour with an unused-by-either-pair vertex of its outer K4. This changes the two-colour set for one U (possibly reducing it to a single colour) and leaves the other unchanged; all J edges remain properly coloured. Thus the union of U lists has at least five colours. With each U list≥4 and t* list≥3, Hall colours U plus t* as a clique of size at most five, using non-p colours. Contradiction.

Consequently the only possible case at order20 is regular E80, and deleting ANY independent triple gives an induced vertex-7-critical J of order17 and 56 edges. Every vertex then loses at most two neighbours, so F is claw-free.

## Independence number of regular F20

If an independent set of size four is deleted, choose a 7-critical J on ≤16 of the rest. For J16 all four exterior vertices independent, cross≥32>24 slack. For J15 exterior five includes independent four, at most4 internal edges, cross≥40−8=32>22. For J14 exterior six includes independent four, at most9 internal edges, cross≥48−18=30>20. For J13 exterior seven includes independent four, at most15 internal edges, cross≥56−30=26>22. J≤12 handled by the two-join extension above. Thus α(F)=3.

## Four regular complement partitions

Q=complement F is 11-regular on20, K4-free and co-claw-free, with no independent7. Fix triangle T. Each outside vertex sees precisely one or two T vertices. Total incidence to outside is 3*(11−2)=27 on17 vertices, so seven single-types A and ten double-types B. For opposite types A_i seeing just i, B_i seeing the opposite pair, the degree count gives |A_i|=|B_i|−1, write a_i=|A_i|, b_i=a_i+1. A_i−B_i complete in Q and B_i independent as in order19. Since B_i together with t_i is an independent set in Q, b_i≤5, so a_i≤4 and ∑a_i=7. Up to relabeling the four cases are (4,3,0), (4,2,1), (3,3,1), (3,2,2).

Every triangle T' of Q yields spanning critical F−T' with degree-six vertices precisely those seeing one vertex in Q's T', so its seven single-type vertices induce a Gallai forest in F. The same verified local-clause SAT method as order19 can attack these four partitions. Until a complete certified exclusion, the regular case remains open.
