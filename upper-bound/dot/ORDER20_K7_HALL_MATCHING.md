# Order 20: Hall–matching elimination of every K7-containing critical graph

29 December 2026, after the first six-hour report. **New derived finite-order theorem, hand reduction plus a tiny independently replayed seven-vertex check; not externally refereed.** Bypasses the remaining large order-20 generation. The universal Earth–Moon interval is still 9≤χ₂≤12.

Assume F is an unknown vertex-8-critical graph on 20 vertices, with maximum degree≤8. Choose edge-minimal spanning 8-chromatic subgraph F' as previously; the non-Ore KY bound gives e∈[76,80]. All arguments below work directly with a vertex-critical graph in this edge range, so rename F' as F. We use [DISJOINT_K7_SMALL_F.md](DISJOINT_K7_SMALL_F.md) and [K7_AT_MOST_ONE_LOW.md](K7_AT_MOST_ONE_LOW.md), which hold at order 20 by the completed finite classification through order 19. Thus K7s are disjoint and each has ≥6 degree-eight vertices.

## 1. Strengthening the two-K7 colouring argument to every edge count 76–80

Suppose there are two disjoint K7s P,Q. Put R=F−(P∪Q), six vertices. All vertex degrees are 7 or 8. Write e=e(F), h_R for number of degree-eight vertices in R, r=e(P,Q), and ε_x=degree_F(x)−7 ∈{0,1}. There are 2e−140 degree-eight vertices overall, 12..14 in P∪Q. Consequently

    e(R)=84−e+h_R+r,
    r≤e−74−h_R+d_R(x) for every x∈R  (delete x, at most 10 remaining R edges),
    r≤e−69−h_R≤8.

Also d_P(x),d_Q(x)≤5 for x∈R by disjointness of K7s. Give the six R vertices distinct colours from seven. For p∈P let b(p)=d_Q(p)≤2. Forbid colours of actual R-neighbours and additionally the colour of each x∈R with b(p)+d_Q(x)≥6. If P is coloured avoiding these forbids, each colour occurs on vertices adjacent to at most five vertices of Q.

Hall on P:
- Each b=0 row forbids ≤2 colours, b=1 row ≤1+floor((14−r)/5)≤3, b=2 row ≤floor((14−r)/4)≤3 because e(Q,R)≤14−r. Hence lists≥4.
- At most four rows have length four. If r≤4 then ≤4 rows have b>0; if r≥5 the b=1 rows forbid ≤2, and at most floor(r/2)≤4 rows have b=2.
- Each colour is forbidden by ≤5 P rows. The unused R colour is forbidden nowhere. If d_Q(x)≤3, no extra forbid and d_P(x)≤5. If d_Q(x)=4, at most floor(r/2) extra forbids, giving
  d_P(x)+floor(r/2)≤3+ε_x+(e−74−h_R−d_R(x))/2≤5.
  If d_Q(x)=5, at most r extra forbids, giving
  d_P(x)+r≤e−72+ε_x−h_R≤5.
  The last two inequalities follow for e=76,77 from ε_x≤h_R, and for e≥78 from h_R≥2e−154 (there are at most 14 high vertices in the cliques). Explicitly max r bounds for e=76..80 are 7,8,7,6,5.

Thus any at most four P vertices have adequate list union; any five include a list≥5; any six or seven have all seven colours in their union. Hall colours P. Every Q-vertex forbids ≤2 colours, so lists≥5, and every colour forbidden on at most five Q rows by construction. Hall colours Q as well. Contradiction. Hence F has at most one K7 for ALL e=76..80, generalizing [TWO_K7_ORDER20.md](TWO_K7_ORDER20.md).

## 2. Compatibility matching on the 13 exterior vertices

Suppose F contains its unique K7 C. Let S=V(F)−C, |S|=13, and Q=complement F[S]. Write c_i=|N_F(i)∩C|. Disjointness of K7s gives c_i≤5 (six such neighbours would form another overlapping K7); total Csum≤14. Also

    d_Q(i)=12−d_{F[S]}(i)≥4+c_i.

There is NO independent seven-set in Q, since that would be another K7 of F. Fix a palette of seven colours on C. Let L_i be the colours not seen at i on C, with |L_i|=7−c_i≥2.

Define R on S by keeping only Q edges ij with L_i∩L_j nonempty. Call such an edge compatible. A missing Q edge of R (bad edge) requires c_i+c_j≥7. The minimum degree of R is at least four: for c_i=0 or 1 no bad neighbours; for c_i=2 at most floor((14−2)/5)=2, for c_i=3 at most floor(11/4)=2, for c_i=4 at most floor(10/3)=3, for c_i=5 at most floor(9/2)=4. Subtract these from d_Q≥4+c_i.

**Claim:** R has a matching of six edges. Suppose otherwise. By the Tutte–Berge formula a set U yields at least |U|+3 odd components of R−U (13 vertices, matching size≤5). The degree-four lower bound implies |U|≥4: if |U|=0,1,2,3, every component has at least 5−|U| vertices, so each odd component has respectively at least 5,5,3,3 vertices, too many. Also |U|≤5 from component counts.

* |U|=5: the remaining eight vertices are all singleton components. Every Q edge among them is bad. Their Q graph M cannot contain two disjoint edges unless their four endpoints use all fourteen cross incidences (each edge requires sum≥7). Then all other Q-exterior weights zero, those four endpoints have c≤4 because their Q degree is at most five into U plus three other weighted endpoints (zero-weight vertices cannot be bad neighbours). Two disjoint bad edges require the endpoint capacities be 3,3,4,4 (the other partition 2,4,4,4 cannot form a bad pair with the weight-two endpoint). Each weight-four vertex needs degree≥8, hence must meet all three others in M, including both weight-three vertices and the other weight-four vertex. The two weight-four lists have size three and are disjoint; a weight-three list of size four cannot be disjoint from both (only one colour outside their union), contradiction. Thus no two disjoint M edges. A triangle in M would require three pairwise disjoint lists, hence c-sum≥14, exactly14, forcing weights 4,5,5 and all other weights zero. Each weight-five vertex needs at least nine Q neighbours, at most five in U and two in the triangle; impossible, because an additional edge from the triangle creates two disjoint M edges. Every graph with no two disjoint edges and no triangle is a star plus isolates (or empty). Therefore M has an independent set of at least seven, contradiction.
* |U|=4: outside nine vertices with ≥7 odd components, so at least six singleton components. Each singleton has R-degree exactly four, all neighbours in U. By the degree calculation above the only possible capacities at such a vertex are c=0 or c=2 (other cases R-degree≥5; c=1 has no bad neighbours and d_Q≥5). A capacity-two singleton requires exactly two bad neighbours of capacity five, since its Q degree must be six. All singleton capacities are≤2, so there is no Q edge between any two singleton components (it would be compatible). If seven or more singleton components, independent seven-set contradiction. Otherwise precisely six singletons and one odd component of size three. If any singleton has capacity two, the two necessary capacity-five vertices use ten of total budget fourteen, so at most two capacity-two singletons, and every such singleton's two bad neighbours must be those SAME two capacity-five vertices. All capacity-zero singletons have no bad neighbours. Thus some vertex in the triple is nonadjacent in Q to every singleton (only the two capacity-five vertices could meet a singleton); together they form independent seven-set. Contradiction. This proves the claim.

## 3. Hall failure after a matching can always be repaired

Take a compatible matching of size six. Its six pairs and one singleton are seven independent sets of F[S]. Give each set the intersection of its members' lists. All such lists nonempty. Since each colour is forbidden on at most two S vertices (the corresponding C vertex has only one or two exterior neighbours), a Hall-failing subset of classes can have size only one or two: if ≥3, every colour appears in its union. A one-class failure is already impossible. Thus a failure consists of two pairs (not singletons, as every |L_i|≥2) both with the SAME singleton colour p. Call their four endpoints H (not the high graph H of the Earth–Moon proof; local notation only), and put Z=S−H, |Z|=9. Each failing pair has union of forbidden colours of size six, so total c over H≥12; total c over Z≤2.

Use the following observations:
- All edges within Q[Z] have at least two common available colours (in fact ≥5), and the four remaining original matching edges give a matching of size four in Q[Z].
- If Q[H] contains a triangle: all H vertices have common colour p. Give triangle p, fourth vertex a different available colour. Partition Z into its four pairs and singleton. With the other five colours these lists satisfy Hall: total forbidden incidences on Z≤2, at most two classes have any forbidden colour, every list has size≥3. This colours F.
- If Q[Z] partitions into at most four cliques: give one tight pair of H colour p; give the other pair two distinct non-p colours, possible since their lists intersect only in p and both lists have size≥2. The other four colours can be matched to the at most four Z classes: total forbidden incidences≤2, every list≥2, at least all but two classes have all four colours. This colours F.

Hence assume Q[H] triangle-free and Q[Z] has no cover by four cliques.

Let D be the set of vertices in Z that can be uncovered by some maximum matching of Q[Z] (size four). If some v in D has an edge of Q to h in H with at least TWO common available colours, choose the matching of Z leaving v uncovered, replace h's tight matching edge by vh, leaving its former partner the singleton. The new six pairs contain at most one tight pair, all other pairs have ≥2 common colours. Hall now succeeds. Therefore assume every Q edge from D to H has c_v+c_h≥6.

For any v∈D with c_v=0, no Q-neighbours in H; if c_v=1 only H vertices with c_h≥5 can be neighbours and there are at most two such vertices; if c_v=2 only H vertices with c_h≥4 can be neighbours and there are at most two (H's weight sum≤12 in this case, all four H weights positive). Using d_Q≥4+c, every v∈D has degree within Q[Z] at least three, and all but at most two D vertices have degree at least four (only weight-one vertices could have three, total Z weight≤2).

Apply the Gallai–Edmonds matching decomposition of Q[Z] (see e.g. [Kostochka matching notes](https://kostochk.web.illinois.edu/math581/581Lec6-F23.pdf), Theorem 1.13, and [Cheriyan's matching decomposition paper](https://web.eecs.umich.edu/~pettie/matching/Cheriyan-matrix-mult-algs-for-Edmonds-Galai-decomp.pdf)). Write A=N(D)−D within Z, B=Z−(D∪A). The connected components of Q[D] are factor-critical (odd), Q[B] has a perfect matching, no D–B edges, and since 9−2*4=1, if there are k components then |A|=k−1. Thus 1≤k≤5.

- k=2 or 3: a component containing a D vertex of degree≥4 in Z must have size at least respectively five or three (odd size, degree at most size−1+|A|). A component consisting solely of vertices of smaller degree is a singleton since at most two exist, impossible since |A|≤2 and minimum degree≥3. So k=2 needs ≥10+1 vertices, k=3 ≥9+2: impossible.
- k=4: components with a degree≥4 vertex have at least three vertices; at most two components can be all smaller-degree vertices, each at least one. Thus D has at least 8 vertices plus |A|=3: impossible.
- k=5: all D components singleton, |D|=5, |A|=4. Since Q[H] is triangle-free, it has at most four edges. The total Q degrees over H are at least 16+∑_H c≥28; within H their degree sum is≤8, and H–A edges≤16. So H–D needs ≥4 edges. Such edges require c_h+c_d≥6, total c_D≤2, and at most two H vertices have weight≥4 if c_D has a weight-two vertex, at most two have weight≥5 regardless. To get four edges, necessarily D has two weight-one vertices and H has two weight-five vertices, all four of the possible edges present. (If D has just one weight-two vertex, at most two edges; if one weight-one, at most two.) Each weight-five H vertex needs Q-degree≥9, sees at most four A and two D, and so must see all three other H vertices. Two universal vertices in the four-vertex Q[H] produce a triangle, contradiction.
- k=1: A empty and D is a single odd connected component of Q[Z], of size 5,7,9 (minimum degree three). If size nine, every H vertex would have at most two Q neighbours in Z (only positive-weight vertices can be nonstrong), plus at most three H neighbours, contradicting d_Q≥4+c for any H vertex with c≥2; such a vertex exists since total c_H≥12. If size five, its graph has min degree≥3, so complement maximum degree≤1, a matching plus isolates. It can partition into a triangle and an edge (select one endpoint of each missing edge plus filler vertices for the triangle; remaining two form an edge). The B-side has four vertices with a perfect matching, so Z covers by four cliques, contradiction. If size seven, its graph has minimum degree three and at most two degree-three vertices, and the small exact check below proves it contains a triangle with a disjoint two-edge matching covering its other four vertices. The B-side has two vertices forming an edge, giving four cliques covering Z, contradiction.

All cases fail. This completes the Hall–matching repair and colours F with seven colours, contradiction.

## Tiny exact seven-vertex lemma

Every simple graph on seven vertices with min degree≥3 and at most two vertices of degree 3 has a triangle whose remaining four vertices admit a perfect matching. [triangle7.cpp](triangle7.cpp) enumerates all 2^21 labelled edge masks, testing the degree condition and every triangle/possible matching. [triangle7_check.mjs](triangle7_check.mjs) independently precomputes all triangle+two-edge cover masks and tests containment for the same labelled graphs. Both report 120,236 graphs meeting condition, all passed, zero failures. No nauty, SAT, or isomorphism pruning in this tiny check.

## Consequences

1. Every unknown 8-critical max-degree-eight graph of order 20 is K7-free, not just at e76. The combination with [ORDER20_76_NO_K7.md](ORDER20_76_NO_K7.md) excludes **all** order-20 e76 graphs. This supersedes the remaining order-20 e76 strict generator range (no need to complete it). Other edge counts e77..80 for K7-free order 20 remain open.
2. In a non-Ore unknown F with n≥20, we now have e(F)−2n≥37 (n20 needs ≥77; n21 needs ≥80). So a fixed fully-supported obstruction has q(B)≥49 and q(T)≥29 for a three-class union.
3. [CARRIER11_AFTER_ORDER19.md](CARRIER11_AFTER_ORDER19.md)'s only surviving carrier-order-11 profile forced n=20,e=76, hence is impossible. All fixed-supported carriers of order≤11 are now excluded (previous ≤10).
4. The singleton-triple overlap theorem gains threshold **82→84**: the two-type-A witness requires q≥86−(P_A−r_A), and the same 177a+42b≤7(q−22) bound still forces a≤2 at q≤84; previous Hall contradiction arguments apply unchanged. Large intersections or triple intersection≥2 still remain, as do bigger carriers and high graphs requiring>4 colours. This is not the universal 11-colour theorem.

**Evidence status:** hand derivation requires internal/external review; the earlier finite classification and K7 lemmas remain dependencies. The seven-vertex sublemma has two exact checks. No claim of global novelty. The stopped long order-20 search serves as corroboration, not as a completed residual-range enumeration.
