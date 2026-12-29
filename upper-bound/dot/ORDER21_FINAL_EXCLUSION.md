# Order21: final K7-free, alpha>=4, e80/81 exclusion

29 December 2026, 02:21 UTC. **Finite theorem, derived hand proof plus independently replayed list certificates, externally unreviewed.** Combined with ORDER21_K7_EXCLUSION, ORDER21_ALPHA_HIGH_EDGES and ORDER21_ALPHA3_CERTIFICATE, this completes the exclusion of order21. Thus every vertex-8-critical graph with maximum degree8 on at most21 vertices is K8 or Catlin C5[K3]. As previously, applying this to residual members of the biplanar problem is conditional on the repository's no-low-K8 and no-low-Catlin results. It is not a universal upper-bound proof.

## 1. Maximize high vertices in independent four-set

Suppose F is order21, edge count E in {80,81}, K7-free, max degree8, vertex-8-critical; the edge-minimal spanning critical subgraph obeys the non-Ore density lower bound E>=80. Select an independent four-set T with maximum number g of degree-eight vertices (call these high only in this note, not the biplanar high graph). If g<=3, any high vertex outside T which misses all g high vertices in T must have at least two neighbours in the low vertices of T: otherwise it can replace a low vertex of T to construct an independent four-set with g+1 highs. In particular, if g=0 every high vertex has at least two neighbours in T. For E80 there are13 highs, so at most two of the 28 degree incidences of T can go to low vertices; for E81 there are15 highs, so g=0 is impossible.

Let J be an edge/vertex-7-critical subgraph of F−T. The order<=12 alternatives are excluded by the two-join extension of ORDER21_ALPHA_HIGH_EDGES. Orders17,16,15 require E>=84,83,82 respectively by the same exterior degree/edge bound (all exterior vertices have degree>=7, exterior includes independent four-set).

For J14, e(J)>=46, exterior seven vertices have at most15 edges. At E80, equality forces all seven exterior vertices low and exterior K3 join I4. Thus g=0, but T has twelve edges to the three low clique vertices, contradicting the at-most-two low incidences. At E81, there are only six lows in F, so equality forces exactly one high in the exterior, again full K3 join I4. Since g>=1, T consists of one high t and three lows, and exterior U clique all low. The high t has at most five high neighbours (three neighbours in U low); at least nine of the other fourteen highs miss t and each needs at least two neighbours among the three T lows. Those lows have only 4*3=12 incidences beyond U, less than18. Contradiction.

Thus |J|=13, e(J)=j>=41. The exterior is K4 join I4 minus r edges, U=outside T and J of order4; z=e(F[J])−j>=0, and
    h_ext=E−34−j−r−z.
Let h_v flag degree8 and m_v count missing exterior edges incident to v. The crucial g0 restriction: if E80,g0 then the number of low U vertices is at least j+r+z−42, and their T incidences are at least four times this number minus r. This cannot exceed two. Consequently g0 is impossible for j>=43, and for j42,g0 forces r=z=0. For E81 g>=1 always.

## 2. j41 balanced Ore

Here r+z<=5 for E80 or E81 (for latter subtract g>=1). The standard two saturated split endpoints can share p; at most five extra edges between K5 and K6 sides are harmless (Hall for K5 from six colours fails only with at least six forbidden cells). Colour every T vertex p. U's non-p lists have size>=6−h_u−m_u. Hall could fail on a subset of k U vertices only if each h_u+m_u>=7−k.
- k1: r<=5, and if r=5 then all U low (h_ext<=g), so h_u+m_u<=5.
- k2: sum of m on the two vertices is <=r+1, counting their mutual edge at most twice; plus h<=2, total<=8<10.
- k3: sum m<=r+3, plus h_U<=6−r−g, total<=9<12.
- k4: sum m<=2r, plus h_U<=6−r−g (E81) or 5−r−g (E80), total<=10<12.
Thus distinct colours for U, contradiction.

## 3. j42 classified two-outer-K4 graph

As classified in ORDER19_NO_K7_REDUCTION, J has saturated apex w, outer K4s A,B and middle K4 P union R with two associated middle pairs P,R; A joined to P, B to R, w to both outer cliques. Here r+z<=4 (E80 or E81 with g>=1). If E80,g0 we already know r=z=0. We need a seven-colouring of F[J] with w and one middle vertex m sharing p, middle clique otherwise distinct, no other J vertex coloured p.

Any such chosen m is feasible even with up to four extra edges: the outer clique whose associated pair does NOT contain m has a four-colour base palette (avoid p and its two associated middle colours); colour it first. The only possible additional middle forbiddance in this palette is the non-p member of the opposite middle pair, and that vertex has degree7 in J so can add at most one extra incidence. This cannot obstruct Hall. The other outer clique has a five-colour base palette (p belongs to its associated middle pair). Colour it second; at most four extra forbidden cells from earlier choices cannot obstruct Hall on four rows from five colours (minimum five cells to obstruct). All extra edges are between outer cliques or an outer clique and the opposite middle pair; none at the saturated apex.

All T vertices except possibly one t* adjacent to m receive p. Their U neighbours use non-p colours. U lists have length>=6−h_u−m_u and t* (if present) list length>=4−h_t*−m_t*, since p already forbidden at t*. We first ensure t* list is nonempty, choosing the J colouring if needed.

If h_t+m_t>=4 at a T vertex t, then at least three missing T-U edges touch it and r>=3. There is at most one such exceptional t. If some middle vertex misses that t, choose it as m, so t receives p. Otherwise all four middle vertices are adjacent to t: each uses its sole remaining exterior incidence on t, so no extra J edges at any middle vertex. At most z<=1 extra edge is now possible, between A and B. The exceptional t has at most four neighbours in A union B. Choose m so that the four-colour base outer clique has at most three t-neighbours (if four lie in one clique, choose m in its associated pair to give it the five-colour palette). Choose any q among the three non-middle colours. In the four-colour palette clique place q on a vertex missing t (possible, no extra middle edges). Colour the five-colour palette clique with its four colours other than q, respecting at most one extra cross-edge by Hall. Then no J neighbour of exceptional t uses q, giving a nonempty list. This colouring preserves the required p pattern.

Now Hall for U alone uses the same subset bounds as j41 (more slack). For a subset consisting of t* and k U vertices, failure needs each U h+m>=6−k, and t* h+m>=4−k if positive. The k0 case handled by nonempty list.
- k1: sum required>=8, but sum m<=r+1, plus at most two high flags gives <=7.
- k2: required>=10; sum m<=r+3 and h_ext<=5−r, gives <=8.
- k3: required>=10; sum m<=2r and h_ext<=5−r, gives <=9.
- k4: the four U vertices need sum h_u+m_u>=8. If E80,g0 then r=0. Otherwise h_U<=5−r−g (E81) or 4−r−g (E80), giving sum<=5+r−g<=8, with equality only E81,g1,r4,z0. In equality h_U=0, all four missing edges are U-U and each U has missing degree exactly two. The remaining U graph is two independent edges; merge any missing-edge pair (both lists>=4, common list>=2). The other two U lists>=4 and t* list>=3, so Hall on the four groups succeeds.
If t* absent omit its group. This colours F with seven.

## 4. j>=43: exact list extension, one impossible exception

Choose arbitrary proper seven-colouring of F[J], possible by vertex-criticality. Each U vertex forbids at most h_u+m_u colours, each T vertex forbids at most 3+h_t+m_t. From g>=1 and h_ext<=4−r, r<=3, pad the high flags to exactly 4−r while preserving at least one high T, and pad the forbidden lists to their maximum lengths. This strengthens the task. The proper-list-colouring check is only on 8 exterior vertices.

[q21listsat.py](q21listsat.py) enumerates all missing-edge sets among the 22 edges of K4 join I4 and high-flag sets of cardinality 4−r with >=1 high T. Take orbit representatives under S4 x S4; 106 representatives (r=0,1,2,3 respectively 4,16,43,43). The SAT variables mark forbidden colour incidences. Fix one row's forbidden colours to an initial interval without loss of generality via global colour permutations. For each proper colour-class partition found in a list-colourable tentative model, add for every injective palette assignment the clause saying at least one assigned colour must be forbidden (necessary if an uncolourable list assignment exists). Repeat. 105 cases UNSAT, each yielding a short list of proper partitions sufficient to force the contradiction; one case empty-list. Exact partition/witness file q21list_partitions.jsonl.

Independent [q21listver.py](q21listver.py) verifies the union of the 106 disjoint orbits equals **all 12,455 labelled cases**, validates every logged colour-class partition as a proper partition of exterior, independently regenerates all their permutation clauses and exact row cardinality via subset clauses (no PySAT). For each of 105 cases CaDiCaL 1.7.4 UNSAT DRAT verified by drat-trim. q21list_proofhashes.txt contains replay hashes. Commands:
    python q21listsat.py 0 106 > q21list_partitions.jsonl
    python q21listver.py q21list_partitions.jsonl 0 106
(Certificate dependencies as previous notes.)

The sole exceptional representative 99, r3, has all three missing T-U edges incident to the unique high T vertex t. Its exterior list could be empty. Since actual g>=1 and h_ext<=4−r=1, these padded flags are necessarily the actual flags. Moreover E81,j43,z0 (the only way h_ext=1). Then t has exactly one U neighbour (low), at most seven high neighbours. At least seven of the fourteen other high vertices miss t, requiring at least fourteen neighbours among the lows of T by maximal choice of g. But all three low T vertices are adjacent to all four U vertices (all low), so have only three J incidences each, total nine. Impossible. Thus all realizable list cases colourable, contradiction.

## 5. Consequences

The other two order21 branches were independently handled: K7-containing in ORDER21_K7_EXCLUSION, alpha=3 in ORDER21_ALPHA3_CERTIFICATE (using 473 type multisets / 459 independently checked DRATs / 14 direct degree contradictions), and E82..84 alpha>=4 in ORDER21_ALPHA_HIGH_EDGES. Thus all 8-critical maxdegree8 unknown residual members have order >=22. Non-Ore gives e(F)−2|F|>=39, q(B)>=51, q(T)>=29. The singleton-triple overlap theorem now works through q(H)<=88: witness coefficient 13*22−13−70=203, and if two type A witnesses the density requires q>=90−(P_A−r_A). All previous arguments continue unchanged. Fixed carrier order12's joint list now leaves only seven graphs with 12 profiles (n22/23). No change to universal interval 9<=chi2<=12. Large overlapping members, arbitrary H and original theorem review remain open.