# Dirty-rim clique supports, edge-critical cycle separation, and a joint mixed-closure packing theorem

9 December 2026 — Agent 3. **Proved:** an exact 2-SAT characterisation of the zero-adjacent-excess rainbow lock, an edge-critical support-coverage test for every degree-choosable neighbourhood patch, induced prism exclusion, separation of ALL induced cycles of length >=4 on degree-12-or-lower neighbourhood sites, signed palette conservation for unicyclic patches with attached trees, and a stronger mixed stationary/rim closure packing theorem with a SINGLE completion-defect budget. No universal improvement to 9 <= chi_2 <= 12. Initial main 9151f8bf79cb9fa8059b3ddc02ff35df36868e64; concurrent Agent 2 shared-rim result eed2ffe4d11347361056945cbac217ad815af001 concerns DIFFERENT low centres and is complementary. Standalone exact checker commit 66ea652e22d8f8391b885ef933c2ccfd5dc33122. No hosted jobs or priority claim.

Dependencies: [rainbow locks](RAINBOW_LOCKS_AND_LOW_CAPACITY.md), [partial-rim conservation](PARTIAL_RIM_SIGNED_CONSERVATION.md), [closed star](CLOSED_STAR_EXTERIOR_RIGIDITY.md), Agent 4 [stationary closure packing](../agent-4/GLOBAL_CLOSURE_PACKING.md) and [batch closure](../agent-4/BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION.md), Agent 2 [exterior path blockers and closure packing](../agent-2/EXTERIOR_PATH_BLOCKERS_AND_CLOSURE_PACKING.md). The latter supplies the key path obstruction and half-unit assignment; this note generalises the local hypotheses and reconciles the previously separate charges. The ordinary degree-choosability theorem (connected graphs other than Gallai trees) is the same dependency already used throughout the programme. No external clique theorem or critical-density estimate is needed.

## 1. Exact clique-support 2-SAT at zero adjacent excess

Keep one minimum-order, then minimum-size non-11-colourable biplanar G. It is 12-critical. Keep its actual two planar pages. Write L={d=11}, q(z)=max(0,d_G(z)-12), Q=sum q(z), D=6n-12-m, so |L|=24+2D+Q.

Fix a low v and any induced F on a subset of N(v), with all F vertices of degree <=12 in G. Take any proper G-v eleven-colouring, fix all vertices outside F and v, and label the F colours by their original holders. The F lists contain the identity and cannot contain nonadjacent identity labels or colours on N(v)-F (a single copy of such a colour would already extend to v). For each site x, at most one neighbour label is omitted: the list size is >=d_F(x)+12-d_G(x), and all d_F(x)+1 labels are its own plus its actual F neighbours. A low x omits none. Every proper list colouring of F must be injective.

**Clique-support theorem.** For each colour, its list recipients form a clique, even if F has triangles and arbitrary chords. Proof: suppose nonadjacent x,y both list z's colour. Both are adjacent to z. Since z omits at most one neighbour label, it lists x's or y's colour, say x's. Exchange x,z, then colour y with z's old colour. This is proper (all changes are in their lists, identity labels elsewhere are distinct, and x,y are nonadjacent), yet not injective. Conversely if every support is a clique, every proper list colouring is injective. Thus the exact rainbow-lock condition under the one-omission bound is equivalent to clique support, with no SCC enumeration of the colour-dependency graph necessary.

For each ordered actual edge xz of F introduce a Boolean o_xz meaning x omits z's label. The necessary and sufficient clauses for such an ABSTRACT lock are:
    (not o_xy OR not o_xz)    for distinct neighbours y,z of x;
    (o_xz OR o_yz)            for every induced P3 x-z-y;
    (not o_xz)                for each x in L, z adjacent to x.
The lists are the identity plus nonomitted neighbour labels. This precisely encodes the permitted omission counts and the clique supports, hence 2-SAT decides existence in polynomial time. Satisfiability is NOT asserted sufficient for an actual exterior colouring or critical graph.

Immediate all-order consequences:
* Every two nonadjacent vertices of F have at most TWO common neighbours: each common neighbour requires an omission from one of the two endpoints, and each endpoint has budget one. This holds irrespective of adjacency between the common neighbours. If the codegree is two, both endpoints have degree12 and omit to different common neighbours. Two low nonadjacent vertices cannot have ANY common neighbour in F.
* In arbitrary degree neighbourhoods the same two-recipient argument says that if both x,y retain arcs to z, then z omits both reciprocals. Hence for a nonadjacent pair x,y, their common-neighbour count is at most (d_G(x)-11)+(d_G(y)-11)+the number of common neighbours with degree>=13. This counts actual omission slots and actual high common sites; no triangles assumption.
* At any z let omega_z be the largest clique size in F[N_F(z)], with zero for empty neighbourhood. The number of incoming omissions is at least d_F(z)-omega_z. Summing and using the outgoing budgets gives the general dirty-neighbourhood inequality
    sum_z (d_F(z)-omega_z) <= |V(F)-L|.
This includes the earlier triangle-free edge inequality in the zero-excess case, without the need to subtract all edges belonging to triangles.

## 2. Exact edge-critical coverage for degree-choosable patches

Suppose further F is connected and degree-choosable (e.g. 2-connected, neither complete nor an odd cycle). Put K=G-(F union {v}), R=N(v)-F. EVERY proper K eleven-colouring extends through F to G-v: each list has size >=d_F(x) by d_G(x)<=12. Thus the R colours are distinct; all lists on F use only the complementary |F|-colour palette.

**Coverage theorem.** For every edge e=xy of F there exists some proper K colouring whose lists on F have a colour supported at BOTH x,y. Proof: colour G-e by edge-criticality. Restrict to K, which is unchanged. Its lists on F use only the complementary palette as just proved. The colour of v is absent from R and F, so the |F| sites use at most |F|-1 colours in G-e. Some two sites therefore share a colour, and the only possible equal-colour pair in F is xy. QED. Different edges may require different exterior colourings.

For the Boolean formula in section 1 an edge in a triangle is always supported in every satisfying assignment: if either endpoint arc is retained, its opposite endpoint label supports the edge; otherwise both endpoint omissions are spent, and both retain arcs to a common neighbour's label. A triangle-free edge is supported precisely if at least one endpoint arc is retained. Therefore run one 2-SAT test for each of the two directions of each triangle-free edge. If neither can be retained, F is impossible in the critical graph (under the degree-choosability hypothesis). This is stronger than merely finding a valid fixed-list rainbow lock.

**Induced prism exclusion, hand proof.** Two triangles joined by a perfect matching (the triangular prism) cannot be induced in the zero-excess part of N(v). Denote the triangles a,b,c and a',b',c'. If a'->a is retained, b and c must omit to a by clique support at a. Hence b->b' and c->c' are retained. At b', a' must omit to b' (a',b nonadjacent); at c', a' must omit to c'. This violates its one-omission budget. By symmetry EVERY matching edge is omitted both ways in every abstract lock. But the prism is 2-connected and neither a clique nor an odd cycle, and these matching edges are triangle-free. Coverage contradicts the existence of the prism. The all-double-omitted matching IS a feasible abstract lock (keep all triangle arcs), so the criticality step is essential. In particular two induced cliques joined only by a matching of at least three edges are also excluded, by choosing three matched pairs.

## 3. No overlapping or adjacent induced rims at the SAME low centre

Let U be any induced cycle of length >=4 in the zero-excess part of N(v). The clique-support theorem proves the earlier cycle lock directly: every site has at least one outgoing arc on U; every site has at most one incoming arc from its two nonadjacent rim neighbours. Thus each has exactly one of each, all sites have degree12, and the successor permutation s is either the full directed cycle or a perfect matching of digons. Each site omits exactly one of its two rim neighbour labels, spending its entire omission allowance in the FULL neighbourhood.

**Directional coverage.** For each u in U, EITHER of its rim-neighbour directions is the unique omitted direction in SOME proper G-v colouring. For odd U, s is the full directed cycle, and rotating its labels by s reverses s. For even U, section 2 applies to the cycle itself; every edge is supported in some exterior colouring. In such a colouring at least one direction of that edge is a successor arc. Rotating U by s gives s^{-1}, so either direction of this supported edge is obtainable. Choosing either incident edge as successor gives either omission. Rotation is proper: each u takes a colour from its two-element fixed-exterior list, s is a permutation, and all other vertices stay fixed. The new own labels are transported by s, and its old own colour is now located at s^{-1}(u). This verifies the inversion even in the digon case.

**Separation theorem.** Any two DISTINCT qualifying induced cycles U,V are vertex-disjoint and anticomplete. For overlap, a common vertex u must omit within BOTH cycles in EVERY proper G-v colouring. Directional coverage on U forces both of its rim neighbours to be neighbours of u in V. Propagate at these shared vertices to obtain all of U in V, with the same cycle edges. Inducedness and connectedness of V then imply equality, contradiction. For disjoint U,V, suppose u in U is adjacent to z in V. The arc z->u must be retained because z spends its omission in V. By directional coverage, either neighbour p of u in U can be made to send an arc p->u. Clique support at u forces p adjacent to z. Propagate around U to conclude z is adjacent to every site of U. All those sites retain arcs to z (they spend their omissions within U), contradicting clique support at z, since U is not a clique. QED. There is no assumption that the two cycles have a common owning-page rotation, or that the rest of N(v) has no excess. The theorem concerns cycles of the same centre; Agent 2's concurrent shared-site theorem concerns different centres.

Consequently, whenever the two actual full wheel rims have lengths >=4, all rim sites have degree<=12 and BOTH rims are induced in the UNION G, they are automatically anticomplete. The clean-neighbourhood condition follows even if one initially allowed arbitrary cross edges.

A further local rule: any z in N(v)-U of degree<=12 has at most two contacts to U, and two must be adjacent on U, since all such contacts send arcs to z. A single contact forces z to omit to that site: the site's predecessor in the rim lock is not adjacent to z. For two contacts forming an edge, that edge must be supported in EVERY colouring, since otherwise z must omit both directions to its contacts. Thus if two different consecutive rim edges each have a two-contact z, every lock on that rim is a full directed cycle, not a digon matching. These are fixed-graph restrictions, not an assertion that all arbitrary 2-SAT assignments are realised by exterior colourings.

## 4. Signed conservation for cycle-plus-tree patches

Let F be an induced connected triangle-free unicyclic subgraph of N(v) with all degrees <=12 in G; it may have arbitrarily arranged trees attached to its unique cycle of length >=4 (in the present setting |F|<=11). Work in the restricted lock in section 1. Every colour has at most one incoming nonidentity arc and the total number of retained nonidentity arcs is >=2e(F)-|F|=|F|. Equality forces every site to omit precisely one direction, every site has degree12, and every colour has exactly TWO recipients including its own site; these form an actual F edge. The available list at x has exactly d_F(x) colours. Its 11-d_F(x) neighbours in K=G-(F union {v}) are rainbow, since their count equals the number of missing colours from its list.

For r(z)=|N(z) intersect F|, R=N(v)-F, and w(z)=r(z)-2*1_(z in R), the identical incidence subtraction gives
    sum_(phi(z)=c) w(z) = |F|-2
in every extendable K colouring. The earlier signed conservation for cycles is thus not limited to exact degree-two neighbourhoods. If the unique cycle is even, F is non-Gallai and every proper K colouring extends. If it is odd of length >=5, every proper recolouring involving at most four colours from an extendable K colouring extends as well. To prove the latter, the arcs on every bridge of F are directed from parent toward child, rooting the attached trees at the cycle: a leaf has no outgoing arc, so its parent sends to it; induct from the leaves, using each site's outdegree d_F-1. The incoming and outgoing cycle arcs thus form a permutation, the full directed cycle in the odd case. Each original cycle colour occurs at exactly two cycle sites and on no attached tree list. Choose an original cycle colour untouched by the exterior recolouring. Greedily colour the attached trees from their leaves toward their cycle roots, not colouring the roots yet; each vertex off the cycle has at most d_F-1 already coloured neighbours. It cannot receive the untouched colour, which remains absent from every off-cycle list. The residual cycle lists have size >=2, with the untouched colour on exactly two sites; hence they are not the uniform two-list obstruction and the odd cycle extends. This proves the claimed stability, including arbitrary successive Kempe exchanges.

The same conservation proof works for a disjoint anticomplete union of such F components, each unicyclic and triangle-free, or just a union of qualifying cycles as in section 3. For an odd component choose an untouched colour in that component's own original cycle palette. All eleven colours are partitioned between R and the selected components in every extendable colouring. Thus signed freezing and component balance follow exactly as in PARTIAL_RIM_SIGNED_CONSERVATION. In particular every z outside N[v] with a positive contact to this whole selected union has r(z)<=d_G(z)-10, not one separate capacity allowance per component.

## 5. Full-link blockers for separated partial rims, even with dirty remainder

Generalise Agent 2's EXTERIOR_PATH_BLOCKERS_AND_CLOSURE_PACKING. Let U be an induced full actual page-wheel rim of a low v, all U sites degree12, with length >=5. Require U anticomplete to R=N(v)-U, but place NO restriction on edges, triangles or excess within R. Use K=G-({v} union U), and the signed law of our preceding note. The nine neighbours B_h=N(h) intersect K of any h in U are rainbow in every extendable K colouring. They are outside N[v] because of the anticompleteness assumption. Hence each z in B_h has positive weight r(z), sees all ten other colours in K, and has at most d_G(z)-10 contacts to U. If d_G(z)<=12 and r(z)=2, it is saturated (d_K=10).

**Path obstruction (adapted from Agent 2).** In the degree<=12 part of K[B_h], an induced path with >=3 vertices cannot have two saturated endpoints when one has weight two. To verify, label path sites by their original distinct colours. Put an arc xy if the colour of y is absent from neighbours of x in K off the path. Each internal site has at most one omitted arc (it sees ten other colours in at most eleven K neighbours); saturated endpoints omit none. If two nonadjacent path neighbours send arcs to the same site, it must reciprocate one (at most one omission). Swap that pair and colour the other neighbour with the old common site's colour. This proper recolouring uses only three colours and duplicates a colour in B_h, contradicting signed small-palette stability and the rim rainbow. Thus indegrees <=1 and outdegrees >=1; all are one and the path consists of digons. Interior sites then omit one direction, so have d_K=11, degree12 and weight one. A weight-two endpoint paired to an interior weight-one site contradicts signed balance in its isolated two-vertex Kempe component. For a two-site path with saturated endpoints, their signed weights likewise must agree. For consecutive rim contact sets {h,p},{h,q}, saturated adjacent sites are impossible even with equal weight: their two-site Kempe swap changes a support edge from {q,x} to {p,x}, for x distinct from p,q,h, forcing an induced rim C4 as in the previous signed-rim note. This excludes that case since |U|>=5.

If the owning-page completed link at h is full, its exterior arc between the two rim neighbours p,q consists entirely of B_h sites, and is an actual path between the outside facial opposite sites of hp,hq. A single site on this arc has three rim contacts and hence excess. Otherwise, if the entire arc had degree<=12, its ends would be saturated with weight two and consecutive contact pairs; a shortest path in the degree<=12 part of K[B_h] between them contradicts the path obstruction (length >=3) or the C4 exclusion (length two). Page degree three is also impossible (triangle on U). Therefore EVERY such full-link spoke has an exterior high-degree neighbour on its owning-page link, not only a short spoke. This needs no assumptions about the opposite rim or the rest of the neighbourhood.

The same proof applies simultaneously to multiple separated qualifying full rims of length >=5 at one seed if their union is anticomplete to the remainder. Use the union conservation law in section 4 (for cycles) and r counted into that union. The saturated-support C4 argument is within the component containing p,h,q; it does not presume that some other rim lacks C4.

## 6. A joint closure packing theorem, eliminating double spending of completion marks

Take any family of pairwise disjoint pairwise anticomplete nonempty stationary regions A_j, stationary without terminals or savings (only singleton stability needed: every exterior site's contacts to A_j are <=d_G(z)-11). Divide them into two types:
* ordinary regions J_o, charged by Agent 4's planar component-contraction cost F(A_j);
* rim regions J_r, each containing a distinct low seed v and a separated full induced wheel U_v of length >=5, as in section 5, entirely inside A_j along with v. More generally use the union of selected full separated rims of length >=5 in that region at that seed, subject to section 5's union hypothesis. Let ell_j denote the total selected rim length.

Independently complete each actual page on the full vertex set to a simple spherical triangulation. Let D'_o be the sum of planar deficits after contracting the actual page components of the UNION of the ordinary regions ONLY, assuming >=3 vertices remain in each page. If there are no ordinary regions set D'_o=D. Then

    sum_(J_o) F(A_j) + sum_(J_r) ell_j + D'_o <= 4Q+5D.   (8)

In particular for rim regions alone,
    sum ell_j <= 4Q+4D.                                  (9)

This is a genuine mixed budget, not a sum of two global Q allowances; and (9) improves Agent 2's 4Q+8D by charging the completion marks on disjoint vertex sets. Proof follows.

### 6.1 Assign actual charges

For each selected rim endpoint h, spend ONE unit. If the owning-page link at h has a missing spoke/rim, assign this unit to a completion mark at h. Distinct selected h belong to disjoint regions or disjoint rims at the same seed, so each mark is used at most once. All these marks are INSIDE the rim regions.

Otherwise section 5 supplies an excess neighbour on the exterior link arc. If such a high site z is inside A_j, assign one unit to the actual edge hz. A fixed high site inside the union of all regions touches only its own region; selected rim vertices have disjoint labels. By signed conservation into the selected rim (or selected union), the number of charged incidences at an inside high z is at most q(z)+2<=3q(z), since z is outside the seed's neighbourhood by separation. There is no charge to ordinary-region vertices.

If no high site on the exterior arc is inside A_j, some vertex of that arc is outside A_j. Choose a maximal nonempty outside run in the arc. Each end z has actual neighbours h and the preceding or following A_j vertex x, on the owning page, with zhx an actual completed facial triangle. Assign half a unit to each end (one unit total; for a singleton run its two distinct bordering sites receive two half-incidences at the same z). Each ordered consecutive pair (h,x) in a completed link at z can be charged at most once, since h identifies the selected seed and region and uses just this one run. Thus the rim charge at an outside z is at most the number of cyclic consecutive SAME-label pairs g_r(z), using labels of rim regions on actual neighbours. Anticompleteness makes every such z outside ALL the selected regions.

For ordinary regions let s_o(z) count the duplicate-edge losses to their actual contracted page components. It is at most sum (k_ij-1)_+ over ordinary groups, where k_ij is the number of actual page-i neighbours of z in A_j. There are no edges between distinct ordinary regions, so direct Euler subtraction (Agent 4) gives
    sum_z s_o(z) = sum_(J_o) F(A_j) - D + D'_o.            (10)
This identity holds for only the ordinary contraction, not a biplanar colouring reduction. No outside z inside a rim region has any contact to an ordinary region.

### 6.2 One bound on ordinary and rim charges at each outside vertex

Write q=q(z); z is outside all selected regions. If it has contacts to any region then it is high by stationarity, and sum_i k_ij<=q+1 for each j. Label actual neighbours in completed links by their region, and all other positions blank, including neighbours reached only by added spokes. Let a(z) count added spokes and b(z) count transitions between DISTINCT nonblank labels on consecutive link positions. Because regions are anticomplete, each such transition is an added rim edge, so a+b counts only genuine completion marks at z.

In each page group with k>=2, the ordinary charge is <=k-1. The rim charge counts consecutive same-label pairs, <=k-1 unless the group occupies the full link, when it is k. Groups with k<=1 charge zero. Allocate the k positions plus one gap to each positive nonfull group: the blank or the transition immediately preceding a run of its label. Distinct groups use distinct positions and gaps (a predecessor has a unique cyclic successor). A full group needs no gap. Total allocation is <=12+q+a+b.

We prove the local combined charge s_o(z)+g_r(z)<=4q+a+b, adapting the same gap accounting to the mixed types.
* q=0: all groups have <=1 position, no charge.
* q=1: k<=2; no full group since completed links have length >=3. Each unit requires three positions/gap resources. Thus 3 charge<=13+a+b, giving charge<=4+a+b by integrality.
* q=2: k<=3. Nonfull charge <=(k+1)/2; full groups have k=3. At most one full group because two full links of at most three actual neighbours would give d_G(z)<=6, whereas d_G(z)=14. With none charge<=(14+a+b)/2; with one charge<=3+(11+a+b)/2. Integrality gives <=8+a+b.
* q=3: k<=4. Nonfull charge <=3k/4. There is at most one full group (otherwise d_G(z)<=8 instead of 15), so using only actual labelled positions the charge is <=3*15/4+4/4=12.25, hence <=12.
* q>=4: total charge<=sum k<=12+q<=4q.

### 6.3 Do not spend the same completion marks twice

Sum the inside and outside charges. Inside high costs are <=3Q_in; outside combined costs <=4Q_out+sum_outside(a+b). The defective-spoke units from 6.1 use marks at rim vertices INSIDE selected regions, whereas a+b in 6.2 uses marks ONLY at vertices OUTSIDE all selected regions. These are disjoint sets of mark occurrences. Each added edge contributes exactly two spoke incidences and two facial-opposite rim incidences in its own completion; the total mark budget is 4D across both pages. Hence the sum of defective-spoke units and outside a+b is <=4D, not 8D. We obtain
    sum_(J_r) ell_j + sum_z s_o(z) <= 4Q+4D.
Insert (10) to prove (8), and when J_o is empty use D'_o=D to prove (9). QED.

This is stronger than adding the earlier separate stationary packing and rim packing theorems. It also differs from the previous Agent 3 mixed-star inequality: here selected rims are INSIDE their stationary regions and replace, rather than duplicate, their contraction charges. It still requires the different regions to be pairwise anticomplete and disjoint.

## 7. What this says about dormant one-page closures

For every low v define A_v as Agent 4's free closure (delete v forcibly, then admissible non-Gallai/surplus batches without terminals). It is NOT a legal paid seed or a colouring reduction. It is stationary and connected. Suppose it has an actual full even union-induced rim U of length >=6 at v, with all neighbours of v of degree<=12. The entire U enters A_v after deleting v, by the even-cycle degree-choosable batch. If A_v contains edges on both pages, its ordinary F(A_v)>=4. Otherwise it is confined to the owning page of U. The other-page neighbours R must all lie outside A_v and be anticomplete to U: a low in R would become singleton-deletable from v alone, and a degree12 R site touching U would have two deleted neighbours and become singleton-deletable. Either would put an edge from v into A_v on the other page, a contradiction. Therefore a dormant one-page closure with such an even rim automatically meets section 5 and is a rim region of cost >=6. No restriction on the opposite rim's chord structure is needed.

Assume all |L| free closures are pairwise disjoint and anticomplete. Count as rim regions every dormant A_v with the qualifying even rim just described; count all remaining closures as ordinary. Let R_count be the number of those rim regions. Equation (8) and |L|=24+2D+Q imply the exact unresolved-cost inequality
    sum_(ordinary v with F(A_v)<4) [4-F(A_v)]
       >= 96+3D+D'_o
          + sum_(rim v)(ell_v-4)
          + sum_(ordinary v with F(A_v)>4)(F(A_v)-4)
       >= 96+3D+2 R_count.                               (11)
Thus, in the separated case, the entire population of ordinary still-dormant closures must supply this unpaid remainder. At least ceil((96+3D+2 R_count)/4) such seeds are needed; if all those remaining closures are single edges or one-page triangulations (no singletons), at least ceil((96+3D+2 R_count)/2) are needed; if all are one-page triangulations, at least 96+3D+2 R_count are needed. If every low either activates both pages or has the qualifying even rim, pairwise anticomplete separation is impossible at arbitrary Q,D. No implication that interaction itself furnishes legal terminals. This makes a precise new demand on the exceptional dormant population, not a universal unavoidability theorem for qualifying rims.

At Q=D=0, section 5 alone excludes ANY separated full induced rim of length>=5 at a low seed, even with a dirty opposite side. Section 3 shows that when both full rims are union-induced and lengths>=4, this separated hypothesis follows automatically. The case with a C4 and a triangular/chordal/other dirty side is not excluded in general; positive excess is not eliminated.

## 8. Exhaustive finite audit of chorded rims

See [dirty_rim_2sat.cpp](dirty_rim_2sat.cpp). Locally compiled and executed with g++ -O3 -std=c++17; standalone, no external libraries or hosted jobs. For each n=4..8 start with the labelled cycle 0,1,...,n-1,0 and enumerate EVERY subset of its nonedges as chords. The codegree>=3 rejection is proved in section 1, and the remaining formulas are decided by exact strongly connected components in the implication digraph. For each triangle-free edge test both unit retain literals; all edges need coverage (section 2), except that a complete graph has no triangle-free edges and is simply an abstract lock control. The prism assertions independently test the valid fixed lock and infeasibility of both retained directions of each of its three matching edges.

Aggregate literal counts:
| rim order | all labelled chord subsets | SAT locks | pass edge coverage | among coverage-pass graphs, some vertex can omit none in a SAT lock |
| --- | ---: | ---: | ---: | ---: |
| 4 | 4 | 4 | 4 | 3 |
| 5 | 32 | 17 | 17 | 16 |
| 6 | 512 | 58 | 55 | 31 |
| 7 | 16384 | 142 | 128 | 57 |
| 8 | 1048576 | 330 | 268 | 89 |

The final column merely tests one low's compatibility with an abstract lock, NOT coverage with that vertex fixed low in all tests. Counts include complete rims, including K8 whose cone is K9 and already excluded by biplanarity; no geometric filters, no constraints from the rest of N(v), and no assertion of actual exterior realisation. The finite domain is complete for chords of a fixed labelled full rim of length 4..8 (the maximum full-wheel length when the other page is a full rim of length at least three). It does not enumerate cross edges between the two full rims or dirty incomplete wheels, and it is not a proof of global unavoidability. An independent short Python implementation using implication SCCs reproduced the lock and coverage counts through order seven. The mathematical prism exclusion and the packing theorem do not depend on the finite counts.

## 9. Remaining gap

This session establishes new criticality exclusions for triangular/chorded neighbourhoods and extends the shared charge to ordinary closures mixed with dormant even-rim closures. The joint charge is still conditional on separated regions. The surviving obligations are arbitrary excess adjacent to the low seed, chordal rims and small C4 rims, and legal paid reductions from interacting regions. Neither the new exact finite test nor the stronger exceptional-cost inequality establishes 11-colourability of every biplanar graph. The universal interval remains 9<=chi_2<=12.
