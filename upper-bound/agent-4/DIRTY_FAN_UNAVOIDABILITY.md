# Single-edge dirty fans, linear obstruction accounting, and the compulsory K8

9 December 2026 — Agent 4. **All-order one-edge dirty-fan reductions, a new global restricted 11-colour theorem, and quantitative face-cover restrictions. The unrestricted interval remains 9 <= chi_2 <= 12.** No priority claim. Main inspected at 3cd8fa16d7da1e18b70addf24689409316a153a1; read the owner/workstream briefs, shared indexes, inherited fan and quotient arguments, Agent 2's completion-incidence charging, and Agent 3's signed hub and multi-hub reductions. The general critical-density bound is not needed below. The exact checker is [check_dirty_fans.py](check_dirty_fans.py), committed at 2f428401a4fc46c16a0be418580b6e000b86095f. Short local computation only, no hosted jobs.

## 1. Audit and polynomial subdivision identity

Use the same hypothetical minimum-order, edge-minimal biplanar 12-critical G. The reductions here use only ordinary vertex criticality unless expressly stated. In a proper induced region R all exterior lists have size >= d_R(v)+11-d_G(v). For d_G<=12 the exponent caps are d_R(v)-2, with one additional unit for every degree-11 vertex.

The nine inherited signed base coefficients were independently replayed by recursively extracting one vertex variable, enumerating every subset of its incident factors. They agree exactly with CLEAN_MIXED_DEGREE_FANS.md. The parity recurrence is valid: extracting u from (a-u)(h-u)(u-w) gives ah+(a+h)w. Extracting w after multiplication by (h-w)(w-b) gives h^2(a-b).

More usefully, if a path edge ab of a fan route is replaced by a-u-w-b, with new spokes hu,hw, then

    [u w] (a-u)(h-u)(u-w)(h-w)(w-b) = h^2(a-b).

All five factors may have a different sign convention without affecting nonvanishing. Hence **every** certified monomial on the old graph transfers to the expanded graph, adding 2 to the hub exponent and 1 to each new vertex exponent. The hub degree rises by 2, old endpoint degrees are unchanged, and the new vertices have degree 3. This works even when other edges touch a or b or h. New vertices must be private (no additional edges incident to them). It also works with a prescribed exterior savings vector or high-vertex degree penalty on retained vertices, provided the new vertices have total degree <=12.

This local identity strengthens the original recurrence: it does not require an exponent of 1 at any already existing private vertex.

## 2. Theorem: one arbitrary dirty edge

Let a clean triple fan be augmented by exactly one additional simple edge joining previously nonadjacent vertices; the resulting graph is the entire induced region. If the three original hub degrees are even and >=4, this region is colourable from arbitrary lists of size >= its internal degree minus one. All original and additional edges are included in the degrees. Similarly a clean double fan with even original hub degrees >=4 and one low hub is colourable after any single additional edge, with that hub's list degree-sized and others degree-minus-one.

Proof (finite base plus exact all-order transfer). Mark any private endpoint(s) of the dirty edge. On each route, consider the gaps of unmarked private vertices between consecutive marked vertices or boundary endpoints. Reduce each gap length modulo 2 to 0 or 1. If a positive even gap has the dirty edge as its two endpoints, retain length 2 so the dirty edge does not become a duplicate route edge. At most one gap requires this protection in a triple fan. In an even double fan both original private path lengths are odd, so neither route can collapse to a zero-length path; if the dirty edge is the boundary pair, both routes have odd lengths and neither collapses. Compression cannot otherwise produce a duplicate dirty edge: hub-private spokes and hub/boundary adjacencies are unchanged, and every new private-path adjacency is between consecutive retained route vertices. All marked vertices survive and all removed unmarked vertices have no dirty edge. Hub parity is unchanged. A triple fan may legitimately have zero-length private interiors; a double fan retains nonempty interiors in the parity regime under consideration.

The checker exhausts all distributions of 0,1,2 marked private vertices, all gap lengths in {0,1,2} with at most one protected 2, and every nonedge among hubs, boundaries and marked vertices that uses every mark. If there is a protected gap, its endpoint pair must be the dirty edge. These are generated labelled cases (not isomorphism counts). The even triple-fan reduced bases number 60; all have a nonzero coefficient within the new caps. The even double-fan bases with low hub 0 number 25; all have a nonzero coefficient. Every original graph is recovered by inserting pairs into route edges without changing the dirty edge. Apply section 1 repeatedly and then the combinatorial Nullstellensatz. This is an all-order proof, not merely a bounded search.

For a triple fan with low hub 0 and arbitrary parity there are 480 generated bases; 477 have a certificate and three do not:

    original hub degrees   added edge (checker labelling)
    (5,4,4)                (0,4)
    (4,5,5)                (6,7)
    (5,4,4)                (4,6)

All expansions of the other bases are certified; no claim about choosability or unchoosability of the three failed bases or their expansions. The cap-slack is 1 for an even triple with one dirty edge, 1 for a low-hub even double with one dirty edge, and 2 for a low-hub triple with one dirty edge. The checker exhausts every possible target within caps in each case by subtracting that slack, including repeated subtraction at one vertex for slack 2. Thus failures really are failures of these polynomial certificates.

## 3. Genuine barrier to unrestricted edge-addition monotonicity

The (4,4,4) triple fan is the octahedron K_{2,2,2}, with three missing edges forming a matching. It is d-1-choosable and remains so after one extra edge by section 2. Add TWO of the three missing edges. The resulting graph is K6 minus one edge; its chromatic number is 5, whereas every d-1 list has size at most 4. Choose all lists as subsets of a common four-colour palette, with exactly the required sizes. This is uncolourable. Thus degree-minus-one choosability is genuinely not monotone under edge addition, even beginning at a clean even fan. It is not just a cancellation phenomenon. No extension to unrestricted dirty fans follows from additional exponent budget alone. K6 minus an edge is a biplanar graph (K6 is biplanar); this is an abstract local list obstruction, not a 12-critical example.

## 4. A linear face-cover theorem for balanced layers, arbitrary deficit

Assume both original planar layers have maximum degree at most 6 and G has minimum degree >=11 (as in our fixed counterexample). Then every page degree is 5 or 6 and every union degree <=12. Fix one page P; independently complete it to a triangulation P*, write D_P=3n-6-e(P). For n>=4 let:

* S_P = number of nonfacial triangles of P* in its spherical embedding;
* I_P = number of induced four-cycles of P*;
* X(P,Q) = number of Q edges whose endpoints have P-distance at most 3 (distance in ORIGINAL P).

**Necessary condition for 12-criticality:**

    2n - 4 <= 60 + 36 D_P + 18 S_P + 8 I_P + 21 X(P,Q).

The same inequality holds with the pages exchanged, for every choice of completion. In particular for a saturated page D_P=0. This requires no common embedding and no cost for a separating triangle or an added opposite-page edge other than its explicit multiplicity.

Proof. There are exactly 12+2D_P original degree-five vertices. For each added edge ab with two opposite facial vertices x,y, charge one mark to each a,b,x,y; these are exactly the possible centers of missing spokes/rim edges in the completed link, as in Agent 2's DEFICIT_AND_SIMULTANEOUS_FOLDING.md. At most 4D_P vertices are marked. The sum of completed degrees at vertices either marked or originally degree five is at most

    5(12+2D_P) + 6(4D_P) + 2D_P = 60+36D_P.

So at most that many faces have a hub in this set. All remaining faces have original and completed hub degree 6, complete original link wheels, and original hub-hub edges. Exclude faces having a hub on a nonfacial triangle of P*: every such triangle excludes at most 3*6=18 eligible faces. For every still eligible face with hubs x,y,z the two common neighbours of each adjacent hub pair are exactly the two facial neighbours; the three opposite vertices are distinct. Otherwise there would be a nonfacial triangle through a hub (a K4 with all four facial triangles would be the whole triangulation, impossible at these degrees). Each hub link is induced, since any nonconsecutive chord creates a nonfacial triangle through that hub. Its two private vertices form the route between the corresponding opposite boundary vertices. The only possible extra edges of P* in this union of closed stars are between private vertices of different hubs or between a private vertex and its opposite boundary vertex. Such an edge creates an induced four-cycle containing an edge of the central hub triangle: for private a of x and private b of y use x-a-b-y-x; for a private to x joined to the opposite boundary b of yz use x-a-b-y-x. Missing diagonals follow from the common-neighbour classification. Thus exclude at most 4*2=8 faces per induced four-cycle of P* (each cycle has four edges and each edge at most two incident faces). Edges between boundary vertices are excluded by the induced hub links since the routes have nonempty interiors. Extra chords inside a route likewise violate its induced hub link.

The remaining face patches are exact clean (6,6,6) triple fans in P*. All their spokes and path edges belong to original P, since no hub was marked. Hence the same exact graph occurs in P. Each Q edge inside one of these patches has original P-distance <=3 via the face hubs. A fixed Q edge can contaminate at most 42 eligible faces: take one endpoint u; a hub must belong to N_P[u], of size <=7, and each eligible hub has exactly six incident completed faces. Count edge-face incidences, not just the number of contaminated faces. If a remaining face has zero or one Q edge in its patch, section 2 (or the inherited clean theorem) extends any exterior 11-colouring. Thus every remaining face must have at least two contaminating Q edges, giving at most 21 X(P,Q) such faces. Adding all four exclusion counts proves the inequality.

This is an unavoidability theorem in the explicit regime where the right side is <2n-4: at least one reducible patch must exist, without requiring absence of all Q contamination. It is not claimed that every balanced biplanar graph meets that numerical condition, nor that this condition on a graph automatically persists in critical subgraphs. The inequality is a necessary condition on the actual hypothetical critical graph. At the isolated-defect control all S_P,I_P,X,D_P vanish; for n>32 it fails the necessary inequality, as expected. The old clean condition forbids even one dirty edge, and its corresponding incidence coefficient would be 42 instead of 21.

## 5. Compulsory K8 and an unconditional global 11-colour theorem

Important verified literature bridge: Cranston and Rabern, *Graphs with chi = Delta have big cliques*, SIAM J. Discrete Math. 29 (2015), 1792–1814, https://doi.org/10.1137/130929515, final preprint https://arxiv.org/pdf/1305.3526v3. Theorems 2 and 3 on page 1 state:
* if chi>=Delta, then omega>=Delta-3 for Delta congruent to 1 modulo 3, otherwise omega>=Delta-4;
* if chi>=Delta and omega<Delta, the induced degree-Delta subgraph has clique number >=Delta-5.

These are imported published results, not an independent reconstruction of their full proof. The first main theorem with threshold Delta>=13 must NOT be used at Delta=12. The two lower-threshold theorems do apply: any biplanar non-11-colourable graph of maximum degree <=12 has maximum degree 12 by Brooks (K12 is not biplanar), chromatic number 12 by Euler/greedy, and contains K8 and an all-degree-12 K7. Thus the earlier K6 threshold is considerably weaker than the available theorem.

**Global theorem.** Let G=P union Q be an edge-disjoint union of planar graphs with maximum total degree <=12. If both pages have no induced C4 and at least one page contains no K4, then G is 11-colourable. This includes arbitrary orders, arbitrary page-degree imbalance, arbitrary deficit, and arbitrary cross-page edges. It is a hereditary structural class, not a claim restricted to a particular critical embedding.

Proof. Suppose a K8 exists on W. The two restricted page graphs are complementary on W. Since both are induced-C4-free, P[W] has neither induced C4 nor induced 2K2 (the complement of C4). If it has no induced C5, it is a split graph by the classical Foldes–Hammer characterization (see https://isa-afp.org/entries/Foldes_Hammer.html). Partition W into a clique and an independent set in P. Their sizes are bounded by the clique numbers of P and Q, respectively. One is <=3 by the K4-free hypothesis and both are <=4 by planarity. Thus |W|<=7, impossible.

If P[W] contains an induced C5, each vertex outside it is either complete or anticomplete to the cycle: for a mixed adjacency with one or two neighbours on the cycle, a single neighbour or two consecutive neighbours give an induced 2K2, and two nonconsecutive neighbours give an induced C4 using their common cycle neighbour. For three or four neighbours apply the same argument in the complementary C5. Two complete vertices cannot be nonadjacent (they form C4 with two nonadjacent cycle vertices); if adjacent, they induce K2 joined to C5, with 16 edges on 7 vertices, violating planarity. So there is at most one complete vertex. In the complementary planar page the same argument allows at most one anticomplete vertex. Again |W|<=7. Hence G is K8-free, and the imported clique theorem excludes chi>=12. If Delta<=11, Brooks already suffices. QED.

In particular, for every two-triangulation representation with both pages induced-C4-free and at least one without nonfacial triangles, maximum total degree <=12 implies 11-colourability (n>4; smaller cases trivial). A K4 in a triangulation on >4 vertices necessarily has a nonfacial triangle.

A local ownership consequence without any global restrictions: **every union K8 must contain either an induced C4 in at least one restricted page or a K4 in each restricted page**. In the latter case with no induced C4, it actually splits into two disjoint page-cliques of size four by the above proof. This gives compulsory geometric defects concentrated on the mandatory K8, not merely a global count of bad cycles. Neither defect can be charged automatically to positive Euler deficit.

Negative control showing that the K4 condition cannot simply be dropped from the K8-free argument: on disjoint four-sets A={a_i},B={b_i}, indices modulo 4, give P all A-clique edges and cross edges b_i a_i,b_i a_(i+1). Give Q all B-clique edges and the remaining cross edges. Each is a split graph, hence induced-C4-free. Each is planar: independent vertices have two neighbours on an edge of the owning K4, and can be inserted in faces along those edges (successive triangular insertions preserve planarity). The union is K8. It is of course 8-colourable, not a counterexample to the global 11-colour conjecture.

## 6. Triangle surplus and clique intersection

Let A count, over original owning edges, incident completed faces that contain at least one added edge. The earlier incidence argument gives A<=4D. The total number of distinct original facial triangles is (2m-A)/3, since each such triangle is counted at all three edges on its own page; for n>=4 these triangles are distinct. If B counts union triangles not among these original faces (including every mixed-ownership triangle and every monochromatic nonfacial triangle), then exactly

    3B = U - T + A <= U + 4D.

At D=0, T=A=0, so U=3B. In particular every mixed or nonfacial triangle consumes three units of surplus at saturation, but induced four-cycles and opposite-page distance-three edges are NOT controlled by this identity. It does not justify charging all contamination to D or U.

Every K8 contains 28 edges each in at least six union triangles, so U>=112 in any maximum-degree-12 counterexample. Since U is nonincreasing under taking subgraphs, every biplanar graph of maximum degree <=12 and U<=111 is 11-colourable (also immediate from K8-freeness). These are global restrictions independent of clean fan geometry.

Additional sourced reduction for overlapping maximum cliques: Cranston–Rabern's Lemma 12 in the same final preprint (p.15) characterizes non-d1-choosable joins K_t vee B for t>=4: omega(B)>=|B|-1, or the explicit small exceptions t=4 with B=E3 or K1,3, or t=5 with B=E3. In a 12-critical graph with Delta=12, two distinct overlapping K8s have intersection size r>=3 by the maximum degree bound. For 4<=r<=6 their union has the form K_r vee B with |B|=16-2r and omega(B)<=8-r, so omega(B)<=|B|-2 and none of the small exceptions applies. This induced region is forbidden. Hence **distinct K8s are disjoint or intersect in exactly 3 or 7 vertices**. In the 3-intersection case the three shared vertices have total degree 12 and no neighbours outside the union. In the 7-intersection case the union is K9 minus an edge. A K8 cannot have two distinct 7-overlap partners: the union of three has at most ten vertices and common intersection at least six, and has at least ten vertices because K9 minus an edge contains exactly two K8s. The common clique gives a join to which Lemma 12 applies (omega of the residual is at most its order minus two); contradiction. This last argument does not rule out 3-overlap partners.

The existing external rStation discussion https://rstation.ai/r/earth_moon/posts/154 already identified the clique-theorem route via independent hitting sets. Exact conditional chain: a maximal independent set I1 hitting every K8 leaves an at-most-11-degree graph with chromatic number >=11 and no K8. Brooks and Theorem 3 force maximum degree 11 and a K7. A maximal independent set I2 hitting every K7 of that residual leaves maximum degree <=10 and chromatic number >=10 but no K7, impossible by Brooks and Theorem 3 at Delta=10. The existence of the two hitting sets in the biplanar setting is **not proved**. In particular the general hitting-set threshold omega>2(Delta+1)/3 does not apply to K8 at Delta=12 or K7 at Delta=11. The overlap restriction above and compulsory page defects provide concrete structure to use in this remaining problem.

## 7. What remains

The arbitrary single-edge theorem resolves one specific contamination regime, and the global clique/page theorem covers a hereditary class even with unlimited cross-page contamination. The face-cover inequality forces linear geometric contamination in balanced critical graphs whenever the other terms are sublinear. None is yet a contradiction for all degree-12 graphs: arbitrarily many separating triangles, induced C4s, distance-three opposite edges, and unbalanced page degrees are still possible. The full 11-colour theorem and elimination of the entire Delta<=12 regime remain open. No claim of novelty beyond this repository investigation. Next leverage should target the compulsory K8 structure and residual K7 hitting sets, or find an arbitrary-list reduction that absorbs the two-edge obstruction through actual exterior colour savings. Do not assume a failed polynomial coefficient is a failed list extension or that a local necessary condition implies global unavoidability.
