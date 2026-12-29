# Order 21: every K7-containing critical graph is impossible

29 December 2026, 02:04 UTC. **Derived hand theorem, unreviewed externally.** Extends the Hall–matching argument of ORDER20_K7_HALL_MATCHING to order 21, without new graph enumeration. Uses previous complete finite results through order20 only through the disjoint/at-most-one-low K7 lemmas. K7-free cases at order21 are not excluded by this note. No universal upper-bound proof.

Assume F is vertex-8-critical, order21, max degree≤8, and contains K7. Take edge-minimal spanning graph if necessary; non-Ore density gives 80≤e=e(F)≤84. There are 2e−147 degree-eight vertices. By DISJOINT_K7_SMALL_F and K7_AT_MOST_ONE_LOW, all K7s are disjoint and each contains at least six degree-eight vertices. We first show there are never two.

## 1. Two K7s: seven-colour extension using at most one risky exterior colour

Let P,Q be disjoint K7s and R the remaining seven vertices. If R is K7, we can colour three cliques in order P,Q,R: at each stage each row forbids at most two colours from the earlier cliques, and each colour is forbidden on at most four rows (one same-colour vertex in each earlier clique, each with at most two exterior neighbours). Hall extends. Thus suppose R is not K7.

Write r=e(P,Q); h_R number of degree-eight vertices in R; ε_x=degree_F(x)−7 for x∈R. Each K7 sends 13 or 14 exterior incidences. Their degree-eight counts sum to 12..14, so h_R≥max(0,2e−161). Each x∈R has d_P(x),d_Q(x)≤5, otherwise it extends an overlapping K7. Count edges:

    e(R)=91−e+h_R+r ≥11+r,    r≤e−70−h_R≤10.

The first inequality uses e=80..84 and h_R≥max(0,2e−161) (also h_R≥0).

Give the seven vertices of R distinct colours. As in the order20 two-K7 proof, for p∈P put b(p)=d_Q(p)≤2. Forbid R-neighbour colours and additionally forbid the colour of x∈R at p whenever b(p)+d_Q(x)≥6. For at most ONE exceptional x (chosen below), relax this extra rule: prohibit only if b(p)+d_Q(x)≥7. Then if P can be coloured, every colour is seen by ≤5 Q rows except possibly that one exceptional colour, seen by ≤6.

Call x risky if the number of forbidden P rows under the strict rule can exceed five. If d_Q(x)≤3, not risky (no extra forbids, d_P≤5). If d_Q(x)=4 its upper bound is d_P(x)+floor(r/2). If d_Q(x)=5 its upper bound is d_P(x)+r.

If r≤2 these bounds are ≤5: d_P=7+ε_x−d_R−d_Q gives d_P≤4 at d_Q4 and ≤3 at d_Q5. If r=3, risky only if d_Q5 and d_P≥3, so d_R=0 and ε=1. If r=4, risky vertices have d_Q4,d_P≥4 or d_Q5,d_P≥2, hence d_R≤1. If r=5, risky vertices have d_Q4,d_P≥4 or d_Q5,d_P≥1, hence d_R≤2. In each of r=3,4,5 there is at most one risky vertex: for two such vertices with R-degrees at most 0,1,2 respectively, e(R)≤10+0,10+2,10+4 by deleting the two vertices, whereas e(R)≥11+r=14,15,16. Relax that vertex if present. If d_Q4 relaxation adds no forbidden P rows; if d_Q5 relaxation adds at most floor(r/2)≤2, so total≤5.

If r=6 then sum d_Q(x) over R≤14−6=8. At most one vertex has d_Q5, and if so none has d_Q4. Otherwise at most two have d_Q4; for two d_Q4 vertices to be risky would require d_P≥3 each, hence d_R≤1 each and e(R)≤12 contrary to e(R)≥17. So at most one risky x. If relaxed x has d_Q5 then d_R≥e(R)−15≥2 (delete x from R), hence d_P≤1 and total P forbidden rows after relaxation≤1+3≤5. If d_Q4 no extra relaxed forbids.

If r≥7, ∑_R d_Q≤7, so at most one x even has d_Q≥4. Relax that vertex. At d_Q5, d_R≥e(R)−15≥3, hence d_P=0 (or the lower bound would make its degree exceed 8), and floor(r/2)≤5 added forbids. At d_Q4, no extra relaxed forbids. Thus for every r, every colour is forbidden on at most five P rows under the chosen rule.

We also have each P row list length≥4, and at most four lists have length four. Indeed b=0 forbids≤2; b=1 forbids ≤1+floor((14−r)/5)≤3; b=2 forbids≤floor((14−r)/4)≤3. If r≤2 at most two rows can be shortened to four; if r≥3 then floor((14−r)/4)≤2, so b=2 rows have list≥5. If additionally r≥5 then b=1 rows also have list≥5; for r=3,4 there are at most four b>0 rows.

Hall for P: ≤4 rows have lists≥4, a subset of five rows contains one list≥5, and any six or seven rows have all seven colours in the union because every colour forbidden on at most five. Thus colour P. For Q, each list length≥5 (at most two exterior neighbours); all colours appear in at most five forbidden Q rows except one possible exceptional colour seen by≤6. For a subset of six Q rows the union of lists excludes at most one colour (so ≥6); seven rows' lists have all colours because none forbidden on all seven. Hall colours Q as well. Contradiction.

## 2. Exactly one K7 is impossible

Fix the unique C=K7; S=F−C, order14, Q=complement F[S]. Each vertex has c_i≤5 C-neighbours; total Csum=13 or14 (at most one degree-seven clique vertex). d_Q(i)≥5+c_i since d_{F[S]}(i)≤8−c_i. Q has no independent seven-set, since any such set gives another K7.

Give C distinct colours; let L_i be the available lists on S (length 7−c_i≥2). Form the compatible graph R of those Q edges with L_u∩L_v≠∅. Every removed Q edge requires c_u+c_v≥7. Using Csum≤14 and c≤5 as in the order20 proof, minimum R degree is ≥5:
- c0/1 has no bad edge, c2 bad neighbours at most2, c3 at most2, c4 at most3, c5 at most4. Subtract these from 5+c.

### Claim: unless F is already 7-colourable, R has a perfect matching

Otherwise Tutte's formula gives U with o(R−U)≥|U|+2. Min degree five leaves only |U|=0,5,6. In fact for |U|=1,2,3,4 the minimum odd-component sizes are respectively 5,5,3,3 (component size≥6−|U|), and counts≥3,4,5,6 exceed the available vertices. |U|≥7 yields too few vertices.

If |U|=6 there are eight singleton components outside U. Any Q edges among them are bad. Exactly the same degree argument as order20's barrier size five applies with all degrees and separator size increased by one: two disjoint bad edges would consume all fourteen cross incidences, only four endpoints have positive capacities, each needs Q-degree≥5+c and has at most six neighbours in U plus three others, so c≤4. Only capacity pattern 4,4,3,3 can form two disjoint bad edges (4,4,4,2 cannot). Each weight-four endpoint then needs all three other endpoints as bad neighbours, incompatible with its size-three list and both weight-three size-four lists. Thus the bad graph has matching number≤1. A triangle of pairwise incompatible lists requires c-sum≥14, so weights 5,5,4; each weight-five vertex needs Q-degree≥10, impossible with six U neighbours and two bad triangle neighbours. Therefore a star plus isolates (or empty) gives independent seven-set of Q. Contradiction.

If |U|=5 there are at least six singleton components in the nine vertices outside. A singleton has R-degree exactly five (all to U), so by the above bounds it has c=0 or c=2. For c=2 exactly two bad neighbours each c=5 are required (and original Q degree exactly seven). Any two singleton vertices are nonadjacent in Q because c-sum≤4. If at least seven singletons, contradiction. Otherwise six singletons and the remaining triple component. At most two of the six have c=2, since each requires the same two c5 vertices (budget14). All singleton Q-neighbours outside U are thus confined to at most those two c5 vertices of the triple. Choose the third vertex of that triple (or any triple vertex not amongst those two) to complete independent seven-set of Q. Contradiction.

If |U|=0, R has precisely two components of size seven (odd components min size seven). Each R component is K7 minus a matching because it has minimum degree five on seven vertices. One component L has total c-weight≤7. Partition L into a triangle plus two pairs, all of weight≤5. This is possible:
- If largest weight≥3, pair that vertex with an R-neighbour whose weight plus it is≤5 (there are at least two candidates by total≤7, c≤5, and at most one R-nonneighbour); the remaining five vertices have total weight≤4 and induce K5 minus a matching, admitting a triangle+pair partition.
- If all weights≤2, at least four vertices have weight≤1. Find a triangle on these if possible; otherwise any weight-two vertex has at least three such vertices as R neighbours, among which there is an edge (at most a matching deleted), yielding a triangle with weight≤4. If there is no weight-two vertex, any triangle works. Remaining four vertices admit a matching of two edges of weight≤4.

For the other component choose a largest-weight vertex as singleton, then pair the six remaining vertices with R-edges of weight≤6. If maximum weight≤3 then any perfect matching of remaining six has weights≤6 and total remaining ≤11 if max=3 (else no part at weight6). If max≥4, remaining total≤10. Pairs of weight≥7 form a graph with no disjoint two edges and no triangle (triangle requires total≥11); thus a star plus isolates. If nonempty, match its centre to a weight-compatible R-neighbour among the five others: for each centre weight between 1 and 5, total remaining≤10 implies at most two incompatible neighbours (need other weight≥7−center), and at most one R-nonneighbour. Remaining four admit any perfect matching of R since no more weight-incompatible edges remain. (If no bad-weight edges, any matching works.) Total≤10 gives at most one weight-six pair. Thus across L and the other component we have seven parts with every weight≤6 and at most one weight6. By the same Hall capacity criterion as before (each colour forbidden on at most two vertices), this is a 7-colouring of F. Contradiction. The claim follows.

### Repair two tight matching edges with the same unique colour

Take a perfect compatible matching on fourteen vertices. If Hall fails for its seven pairs, exactly two pairs have the same singleton available-colour intersection {p}, since a color can be forbidden at no more than two different vertices in S and each pair list is nonempty. Let H be their four endpoints, and Z=S−H ten vertices. Total c over H≥12, over Z≤2. Every h∈H has p available. The other five matching edges in Z have at least five common available colours (total weight on Z≤2).

If Q[H] contains a triangle, give it p and fourth H vertex another of its available colours; Z's five original pairs can be coloured with the other five colours by Hall (at most two incidences forbidden, at least three pairs have all five colours).

Otherwise Q[H] triangle-free. Take either tight pair a,b. Call a Q-edge from h∈H to z∈Z usable if its common list includes at least one colour different from p (not necessarily two colours). A vertex h with c_h≤3 loses no usable Q-edge to Z, since it has at least three non-p choices and total Z weight≤2. If c_h=4 it can lose at most one edge (must be blocked on both its non-p colours). If c_h=5 its sole non-p available colour d is forbidden to its matched tight partner (the pair's intersection is exactly p). Since colour d is forbidden at at most two vertices in S, this h loses at most one edge to Z. Thus each endpoint loses at most one, and only when c≥4.

The number of usable neighbours over a and b is therefore ≥

    10+c_a+c_b−d_Q[H](a)−d_Q[H](b)−lost(a)−lost(b).

Here d_Q[H](a)+d_Q[H](b)≤4 because they are adjacent in triangle-free graph on four vertices (each other vertex meets at most one), so lower bound is 6+c_a+c_b−lost(a)−lost(b)>10: csum≥6, if exactly six then at most one endpoint has c≥4, otherwise csum≥7 and at most two lost. (Check arithmetic: 6+6−1=11; 6+7−2=11.)

Z has exactly five matched edges; partner map is a bijection on its ten vertices. If usable neighbour sets of a and b have sum sizes >10, then some matched edge xy in Z has ax and by usable (intersection of a's neighbour set and partner-image of b's). Replace ab and xy in the matching by ax and by. The remaining original tight pair still has unique p; neither new pair can have unique p (usable gives a non-p choice). Both new pairs cannot be tight (of any same colour), because then together with the retained tight pair the total forbidden incidences on S would be≥18 (three disjoint pairs each require at least six). All other matching pairs within Z have≥5 choices. Thus Hall succeeds for the modified perfect matching. This colours F, contradiction.

Hence there is NO K7 in an unknown order-21 critical graph. This theorem leaves K7-free cases, and does not claim the order-21 classification complete.
