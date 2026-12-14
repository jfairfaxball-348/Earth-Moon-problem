# Operation Vertex Squeeze II — simultaneous critical-core packing

14 December 2026. Owner-invoked independent upper-bound research. **New necessary conditions, not a proof of 11-colourability.** In particular the first two admissible orders have not been excluded in full. No new hosted jobs or literature novelty claim.

## 0. Reconciliation and dependencies

Requested checkpoint 35a42249101d49d9cef07b8cf6265c3f69a585e0 was present in the recent main history. Latest commit returned on initial inspection: 157e9c01566582f956c49ace825c4a2ded19ad13 (lower-bound work). Consulted AGENTS, START_HERE, original Vertex Squeeze README, S003, S006, shared findings/questions, Agent 1 light-star critical compression and audited density note, Agent 2 deficit/folding and all-parity wheel-contact forest, Agent 3 general signed batch transfer, Agent 4 separator reduction, exact-value PROVED_RESULTS. Examined relevant open PRs #723 (block switches), #724 (shared tree contacts), #725 (joint high-hub debt). These are not assumed merged; the clique-contact inequality used below is proved independently. This was targeted inspection, not exhaustive replay of all source documents or external literature.

Let G be minimum-order then minimum-size non-11-colourable biplanar, hence 12-critical, with fixed disjoint planar pages. Write n,m,D=6n-12-m, L={d=11}, H=V-L, Q=sum_H(d-12), delta(u)=d(u)-11, s=n-89-11D. Use K9 exclusion, Gallai low-forest theorem, and audited non-Ore Kostochka–Yancey bound 22e(F)>=130|F|-86 for 12-critical K10-free F. Degree sum gives |L|=24+2D+Q. Euler and density give s>=0. No bounded biplanar target theorem is assumed: the known unbounded-target result does not address critical-only reductions.

## 1. Canonical shared pair families, forced omission closure and exact common intersection

For ANY nonedge ab, let J_ab=G/ab (simple quotient). It is non-11-colourable since a colouring would pull back to G. Let K_ab be its unique maximum induced minimum-degree-11 subgraph (the 11-core obtained by repeatedly deleting vertices of degree <=10). Every 12-critical subgraph F of J_ab lies in K_ab. Such F exists and contains the merged vertex x: otherwise it is a proper subgraph of G, contradiction. It is K10-free because any K10 containing x leaves a K9 in G.

For a rooted pair ab at a low common neighbour v, v has degree 10 in J_ab and cannot appear in any F or K_ab. Indeed this holds simultaneously for EVERY low common neighbour. Consequently the family of all 12-critical subgraphs of J_ab is EXACTLY the family obtained from J_ab-v, independently of which low common neighbour is the root. This permits genuine reuse of one family across roots: it does not imply that distinct pairs have independent cores.

For any such F define W as the preimage of V(F), including both terminals, and P=V(G)-W. Every nonterminal retained low vertex w must retain all its original neighbours, cannot be a common neighbour of a,b, and must retain all its incident quotient edges: its degree cannot drop below 11. In particular every component of G[L-{a,b}] is retained in full or omitted in full. Every component containing a low common neighbour is omitted. The same statements hold for K_ab. This is stronger than rooting peeling at just v.

For a fixed low root v write B=N(v). For every missing pair in B choose ANY critical F_ab and ANY lift (each merged-edge duplicate gets exactly one preimage). The union of lifts, actual edges of G[B], and v's spokes equals G: it forces a rainbow B in every 11-colouring, so is non-11-colourable and criticality gives equality. In particular an edge outside these protected edges must occur with a UNIQUE preimage in at least one chosen F_ab: otherwise for each pair choose a lift omitting that edge (either absent already or use the other preimage), contradict the union theorem. The family of unique-preimage edges in maximal cores K_ab must therefore also cover every unprotected edge.

**Exact intersection theorem.** For every independent choice of F_ab at root v,
    
    intersection_{ab nonedge in B} P_ab = {w : N_G[w] = N_G[v]}.

Proof: any w omitted from every core must have all incident edges protected. If w is outside N[v] this is impossible by min degree. If w is in B and has no outside neighbour, d(w)>=11 forces it adjacent to all 11 other sites of N[v], so it is a low true twin. Conversely every such twin other than v is adjacent to all of B-{w}; it is never a terminal, and must be omitted because it loses its neighbour v. The root is omitted by construction. At least one pair exists (B cannot be a clique). By Agent 1's independently proved low true-twin exclusion, this intersection has size at most four. The same equality holds for the canonical K_ab complements: all F are contained in them, and the converse twin argument still applies. In particular NO high vertex can serve as a universally omitted hub for all families at one root. This is an intersection over ALL pairs, not a pairwise disjointness claim.

A low neighbour w of v which is not a twin has an exterior edge, so it is retained in some core and necessarily appears as one of that family's terminals. More generally, covering a low-low edge in the root's low component requires the terminals to separate its retained nonterminal endpoints from the root in G[L-{a,b}]. If v has >=3 low neighbours, or a nontrivial true-twin class, no family at v has p=1.

## 2. Exact loss, overlap and reuse budgets

Write p=|P|, c=number of retained common neighbours of a,b, r=number of edges of J_ab[V(F)] absent from F. Then f=|F|=n-p-1, and exactly

    e(F)=m-11p-delta(P)+e(G[P])-c-r.
    C(P):=56p+11delta(P)-11e(G[P]).
    C(P)+11(c+r)<=65+s.                              (II.1)

This is the original VS1 with the actual unused-edge cost retained. Equivalently set D_W=6|W|-12-e(G[W]):

    C(P)=p+11(D_W-D),
    p+11(D_W+c+r)<=65+s+11D,
    f>=23+11(D_W+c+r).                               (II.2)

The first identity holds for every P with complement order >=3, and yields C(P)>=p-11D. For p=1 at a low root, C(P)=56. Hence for s<=1, c=r=0; the quotient is the FULL critical graph F=G-v/ab, with no unused quotient edges.

For any two omissions P,R, no disjointness assumed,

    C(P)+C(R)=C(P union R)+C(P intersection R)
                 +11 e(P-R,R-P).                      (II.3)

This follows by the exact induced-edge inclusion/exclusion identity; the cardinality and degree excess terms are modular. With two pair families and their losses c_i+r_i, if the complements of the union and intersection have order >=3, combine (II.1)-(II.3) to obtain

    11 e(P-R,R-P) <= 130+2s-C(P intersection R)
                       -|P union R|+11D
                       -11 sum_i(c_i+r_i).

Example: D=0, s<=1, two large omitted sets at the same root whose intersection is exactly {v} and with complement of their union >=3. Section 3 gives p>=14 in each, so |union|>=27 and C({v})=56. There are at most FOUR edges between the two exclusive parts, fewer if losses are positive. This is a conditional sparsity theorem, not an assertion that such small pairwise intersections are unavoidable. For a sunflower of k omissions with common intersection I, the exact generalization is sum_i C(P_i)=C(union)+(k-1)C(I)+11 times the edges between distinct exclusive parts.

For arbitrary indexed families i (count each distinct pair once when measuring resource demand), define I(u)={i:u in P_i}, mu(u)=|I(u)|. The degree sum inside P gives

    2C(P)=-9p+11delta(P)+11|boundary(P)|.
    2 sum_i C(P_i)
      = sum_u (-9+11delta(u))*mu(u)
           +11 sum_{uw in E}|I(u) symmetric_difference I(w)|.

Combining this with (II.1) is an all-order overlap-aware packing inequality. Shared edge charges are computed by membership symmetric differences, not assumed independent.

There is a vertex-specific simultaneous receiver constraint. For each u, write t(u)=number of families where u is a terminal; omission and terminal indices are disjoint. For each family i where u is retained and nonterminal, let c_i(u)=1 when u is common to both terminals and 0 otherwise; let r_i(u) count omitted incident quotient edges. Since F has minimum degree 11,

    |N(u) intersect P_i|+c_i(u)+r_i(u)<=delta(u).

Summing over all such indices gives a total receiver budget delta(u)*(k-mu(u)-t(u)), where k is the number of families. This includes high reuse and duplicate losses exactly; it does NOT assert a single delta(u) budget shared by different hypothetical quotients. For low vertices the budget is zero in every retained nonterminal family.

## 3. Strengthened omission gap: 1 or at least 14

Here is a new independent clique-footprint lemma, consistent with Agent 1 PR #723.

Let T be any induced clique of b>=2 low vertices. In EVERY 11-colouring of G-T the available lists on T are identical, of size b-1. Indeed all lists have size >=b-1. If any has size >=b, colour that vertex last. Otherwise if two lists differ, colour one with a label absent from the other's list, colour the other b-2 vertices greedily, and colour the latter last. Either would extend the colouring, impossible. In particular each actual exterior neighbourhood is rainbow.

If a vertex a outside T has a nonempty proper footprint of size t in T, it cannot individually change its colour in ANY proper colouring of G-T. Such a change would swap two distinct labels in the lists of exactly its footprint (rainbowness before and after guarantees this), while the other lists stay fixed, violating equality. Thus d_{G-T}(a)>=10, or

    t <= d_G(a)-10.                                   (II.4)

For a high vertex with d=12+q, every partial contact to a low clique is therefore at most q+2. A full contact to K8 is impossible by K9 exclusion. More generally full-contact high vertices at a low K_b induce a K_(9-b)-free graph.

Apply (II.4) to all clique blocks of G[P intersect L], including proper subpatches of the original low components. Write l=|P intersect L|, h=|P intersect H|, q_j=d(high_j)-12>=0, q=sum q_j, delta(P)=h+q; let j be the total number of missing edges in G[P intersect H]. From (II.1) and planar capacity, for p>=3,

    0<=h+q<=floor((10p-67+s)/11),
    e(G[P])-h-q>=ceil((56p-65-s)/11).

The latter drops c+r>=0 only to relax the necessary condition. Given h,q_j,j, at most k high vertices can be complete to K_b, where k is the largest integer <=h for which the minimum number of missing edges in a K_(9-b)-free k-vertex graph is <=j (balanced Turan partition; b=8 allows k=0 only). For a chosen set of new vertices of that block, of size a=b or b-1, a partial high contact has cap min(a,b-1,q_j+2), while a full high contact has cap a. Sum the partial caps and add the k largest gains to get a rigorous upper bound M(b,a) on new cross edges. This allows incompatible full-contact choices in different blocks, hence is a relaxation, never an undercount.

Root each connected low component at one block and traverse its block tree. The root block of order b contributes its b vertices, internal edge count and M(b,b). Each subsequent block contributes b-1 previously uncounted vertices, its internal edge count, and M(b,b-1). Every low-high edge is assigned once by its low endpoint. Odd-cycle blocks of order b>=5 contribute b internal edges and the loose cross-edge bounds h*b or h*(b-1). Singleton components contribute h. Dynamic programming maximizes these upper bounds over all block orders and forest component sizes, then adds binom(h,2)-j high edges. Ignoring degree caps of low blocks, all further compatibility and geometry only enlarges the domain. The recurrence and complete integer enumeration of q_j (sorted), h and j are in check_packing.py. No SAT solver or unverified UNSAT is involved. K7+independent-triple exclusion is NOT needed for this result.

Exact arithmetic results (all p here are omissions, not G orders):

| s | p | required e(P)-delta(P) | upper cap | surviving relaxed parameter tuples |
|---|---:|---:|---:|---:|
| 0 or 1 | 12 | 56 | 50 | 0 |
| 0 or 1 | 13 | 61 | 59 | 0 |
| 0 or 1 | 14 | 66 | 67 | 17 |
| 2 | 12 | 55 | 52 | 0 |
| 2 | 13 | 61 | 59 | 0 |
| 3 | 13 | 60 | 60 | 5 |

Replayed using exact Python integer recurrence. The surviving tuples are NOT graphs or criticality witnesses. Original p=2..10 bounds on n-11D are 125,159,182,194,195,185,164,143,111, respectively. At p=11 and s<=2, e(P)-delta(P)>=50 and Turan cap e(P)<=52 imply h<=2. Gallai S006 on the 11-h lows, plus all possible high contacts minus h, gives caps 39,44,48. This also excludes p=11. Thus:

    For 0<=s<=2, every rooted pair core has p=1 OR p>=14.
    For 0<=s<=1, every rooted pair with an additional common neighbour
    has p>=14 (at least one omitted high vertex, by S006).

This is an all-deficit conditional theorem, not a universal order lower bound beyond 89+11D. If a 12-critical F has a large omitted set, its maximal core can have a smaller complement; the critical-density bound is not automatic for K_ab. Accordingly **the numerical gap is asserted only for extracted critical F**, not K_ab. The forced low closure, exact root intersection and unique-edge cover hold for both.

At D=0 and n=89 or 90, a routed same-page pair has f>=56, so a large omission with additional common neighbour has 14<=p<=32 or 33. If the smaller terminal degree t in the other retained page is <=1, the existing f>=78 bound excludes it. If t=2, f>=67 and p<=21 or 22. Also (II.2) gives D_W+c+r<=4 for every such large omission. If p=14 at s<=1, the exact DP cap permits c+r<=1.

## 4. Singleton omission promotion and geometric compression after peeling

For s<=1 and p=1, c=r=0 and F is the entire quotient of G-v. Every nonterminal neighbour of v must be high, since it loses an edge. Every such neighbour originally of degree 12 becomes degree 11 in F. Every original low nonterminal not adjacent to v remains low. The merged terminal has degree >=20. Thus the induced graph on these promoted and surviving low vertices must itself be a Gallai forest. All its edges are original edges. This excludes p=1 whenever that set induces a forbidden Gallai configuration, e.g. an induced even rim of degree-12 vertices disjoint from the terminals. It directly connects the all-parity wheel machinery to the omission gap without claiming all near-wheels are clean.

**Order-decreasing reduction after high as well as low omissions.** For any nonedge ab and critical core F or maximal K_ab, let W be its original preimage and P the omitted vertices. Suppose on each page the terminals can be joined by a path whose interior lies entirely in P, or ab can be inserted in the induced page on W while preserving planarity. Retain only that page on W and its path (or add ab), contract to identify a,b, and suppress duplicate edges. This constructs a biplanar quotient on |W|-1<n vertices containing F, contradiction. The paths may use HIGH omitted vertices, not merely a connected low patch, and they need not agree across pages. The same reduction works if the full quotient on W can be certified biplanar by any means. It is critical-core noncolourability, not a claimed extension through arbitrary high vertices, that justifies the reduction. For a maximal core that is empty or excludes x, minimum counterexample criticality is already contradicted. This is a valid all-order filter; existence of suitable paths for some pair is unproved.

## 5. Simultaneous integer feasibility model and near-wheel population

For a fixed labelled candidate G with a checked page partition, first check n,D,L,Q, Gallai low blocks and complete auxiliary triangulation counts. Agent 2 gives >=24+Q near-wheel roots. Include every unordered nonedge ab in the neighbourhood of every low root; identify repeated unordered pairs as a SINGLE family. For all roots R in any near-wheel population the number of rooted incidences is at least 4|R| (the neighbourhood is K8-free on 11 sites, so Turan forces >=4 missing edges). In particular >=96+4Q incidences; this is NOT a count of distinct families or of distance-two pairs. If a pair is shared by two low roots it cannot have p=1. Every actual nonadjacent distance-two rim pair has an additional common neighbour and therefore costs p>=14 at s<=1. Some rims have all distance-two pairs adjacent, and contact-forest theorem hypotheses (induced degree-12 rims, disjoint separated centres) cannot be imposed on arbitrary near-wheels.

The following exact binary integer model describes a necessary relaxation for all critical pair families simultaneously (not an executed all-graph enumeration). For each family i form J_i with merged x_i, vertex indicators z_i(w), edge indicators y_i(e), and require

    z_i(x_i)=1;
    y_i(uw)<=z_i(u), z_i(w);
    sum_{e incident w} y_i(e)>=11 z_i(w);
    22 sum_e y_i(e)>=130 sum_w z_i(w)-86.

Set the original omission indicator o_i(u)=1-z_i(image_i(u)); terminals have zero omission. Low closure, degree-loss inequalities (II.1)-(II.2), p gap and promotion tests can be added explicitly (or checked on returned solutions). For example p_i=sum o_i, delta(P_i)=sum delta(u)o_i(u), e(P_i)=sum_{uw in E} o_i(u)o_i(w); use standard binary product linearization. Similarly c_i=sum_{w common to terminals}(1-o_i(w)), and r_i counts unused induced quotient edges via products z_i(u)z_i(w)-y_i(uw). Shared omissions/intersections use these same variables and pairwise binary products, not independent counts.

For each root v and every unprotected original edge e, require sum of y_i(image_i(e)) >=1 over rooted pairs i for which e has a unique original preimage. The exact true-twin intersection and receiver budgets of sections 1-2 supply further constraints. For each pair of simple a-b paths, one on each page, add the inequality that at least one of their internal vertices has o_i=0 (can separate violations by reachability through P); otherwise the smaller critical core is biplanar. Precomputed cofacial insertions or verified additional geometry can strengthen this. Gallai block and near-wheel data refer to actual G, and the new block DP bounds may be used as cuts. This model preserves separate page ownership, including quotient duplicates across pages. A genuine minimum counterexample supplies a feasible assignment for every critical family simultaneously, so exact infeasibility with verified fixed-candidate data would exclude that candidate. Feasibility alone says nothing about 12-criticality, and no infeasibility certificate for all n=89 or 90 graphs was produced.

Agent 2 all-wheel contact forest and Agent 3 signed transfer can generate additional forced pairs or structural restrictions where their exact hypotheses apply. They do not currently give a common residual domain for arbitrary overlapping closures. PR #725 gives a promising independent high-hub budget across low components; it is not legitimate to equate that colour-list defect with the per-quotient degree-loss budget here. A proof that couples those two budgets is still needed.

## 6. Native negative control, independently replayed

Run node upper-bound/vertex-squeeze/check_packing_control.js. The saved control validation/degree11_witness.json has 42 vertices, 240 disjoint-page edges, 24 degree-11 roots, a proper seven-colouring, two connected rotations each with 80 faces and Euler characteristic 2. Independently verified all these counts and rotations. Across 899 rooted incidences there are 506 distinct unordered nonedge pairs and 853 incidences with another common neighbour. For each incidence recolouring the two terminals to a fresh hue in G-v gives a proper at-most-eight-colouring of the quotient. More strongly, for every one of the 506 distinct quotients G/ab, the entire graph peels to the empty 11-core. All 24 rooted unique-preimage cover tests fail. Thus min-degree-11 and even two full triangulations do not enforce critical-core packing. This is not an exact chromatic-number computation. No new native control was constructed in this session.

## 7. Remaining obligation

New results: exact root-independent family reuse, exact common omission intersection (a true-twin class of size <=4), unique-edge packing cover, overlap/cut and receiver inequalities, clique-contact strengthened 1-or-14 omission gap for s<=2, singleton Gallai promotion, high-inclusive two-page compression, and bounded integer and native control replays. The new gap concerns extracted critical cores only. The integer relaxation has surviving tuples already at p=14. The required all-order result remains open, as do the complete exclusions of n=89 and n=90. No upper bound n<=f(D) follows: arbitrary overlaps and large omitted sets still allow density budgets to be shared.

Next investigation: use the exact common-intersection/unique-preimage cover together with the all-order path obstruction, and add Agent 1's joint high-hub defect inequalities to the actual low-closure incidence model. Focus on near-frontier routed pairs with D_W+c+r in {3,4} and p in 14..33, and on singleton promotion obstructions in clean even rims. Seek a proof that the forced low closure either creates two-page routing through P, or forces a deficit above its budget. To close the universal upper bound, this must ultimately control arbitrary surplus and deficit; do not extrapolate the small-order arithmetic. No general bounded biplanar homomorphism target is available.

Replays: python upper-bound/vertex-squeeze/check_packing.py and node upper-bound/vertex-squeeze/check_packing_control.js.
