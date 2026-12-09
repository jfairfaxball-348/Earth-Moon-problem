# Global closure packing: an overlap-safe excess-degree charge and forced seed interaction

9 December 2026 — Agent 4. **Proved:** an exact planar contraction charge for stationary deletion regions; a global packing inequality F <= 4Q + 3D for pairwise anticomplete stationary regions, valid at arbitrary deficit and maximum degree; an unavoidable interaction-or-one-page-closure dichotomy with at least 24+ceil(5D/4) exceptional seeds in the separated case; geometric concentration of the opposite-page neighbours of one-page closures; a negative control showing why a charge proportional to the number of low vertices inside a stationary region is impossible. No new universal chromatic bound; no external priority or peer-review claim.

Continue BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION.md. Read the latest Agent 3 colour-class obstruction theorem and rainbow-lock implementation, Agent 2 CUT_PALETTE_TRANSFER_AND_WHEEL_CHARGE, and concurrent Agent 4 CLEAN_MIXED_DEGREE_FANS (81503ab8dc62c4de2fadb923f93e8d6567f8de86). The latter's quotient-free fan certificates are complementary; neither their clean inducedness nor their unavoidability is assumed here. No hosted jobs. The following arguments are hand proofs; the final negative control is an explicit all-order construction from the earlier proved family, not a fresh numerical run.

## 1. Setting, free seeds and the restoration quantifier

Fix one hypothetical globally minimum-order non-11-colourable biplanar G, choosing minimum size at that order if using proper-subgraph criticality. Keep the same two edge-disjoint planar pages P_1,P_2. Write L for degree-11 vertices, q(u)=d_G(u)-12 for vertices of degree >=12, Q=sum q(u), and D=6n-12-m. Thus |L|=24+2D+Q. The charge lemmas below need only minimum degree >=11 and the displayed stationary-set hypotheses, not actual criticality.

Use the canonical batch deletion rule of the preceding note: with deleted set A and fixed independent terminal classes, a nonterminal v has effective degree a_A(v)=d_G(v)-|N(v) intersect A|-sigma(v). An eligible connected batch has all a_A<=11 and either a strict vertex (a_A<=10) or is not a Gallai tree. Restore in reverse order from a colouring of the smaller terminal quotient. We use no degree-choosability statement with unverified hypotheses.

For a low v, define its **free closure** C(v) by forcibly deleting v alone, then taking canonical batch closure with NO terminals and NO savings. This is an exploration of a hypothetical paid-for seed, NOT a legal colouring reduction from the empty set. In particular, merely finding a large free closure, even the entire graph, does not prove 11-colourability.

Every C(v) is stationary: for u outside it, d_G(u)-|N(u) intersect C(v)|>=11, and the induced subgraph on the outside vertices attaining equality is a Gallai forest. In a critical G, C(v) is connected: after the forced seed, any admissible component not touching the current deleted set would consist entirely of original degree-11 vertices with no strict surplus. It would be an induced connected subgraph of the original Gallai forest, so not admissible. Thus each step attaches to what was already deleted. By monotonicity, if u is low and lies in C(v), then C(u) is contained in C(v). If they coincide, either low seed can be used for the same free closure.

**Paying for a free closure.** If x,y are a nonadjacent pair outside C(v), both adjacent to v, and the abstract quotient of G-C(v) identifying x,y is biplanar, the configuration is impossible in G. Indeed, with this fixed terminal pair, v can be deleted by its saving and every step of the original free-closure history remains valid (the terminals were never deleted, and extra savings only help). Colour the quotient by global minimality and restore in reverse. This applies also to any prefix of the free history whose exterior contains x,y. There is no assumption that arbitrary free closures can be simultaneously paid for.

## 2. Exact planar component contraction charge

Let A be any set of vertices. In page i, let its induced components be C, including singletons. Define

    F_i(A) = sum_C [3(|C|-1)-|E(P_i[C])|],
    F(A) = F_1(A)+F_2(A).

Each singleton contributes 0, each two-vertex component 2, and each component with >=3 vertices contributes at least 3 by planar Euler. In particular F>=4 whenever A contains an actual edge of EACH page (possibly different components).

Independently in each page contract every component C to a single vertex, deleting loops and suppressing duplicates. Denote the resulting simple planar graph by P_i', with n_i' vertices and deficit D_i'=3n_i'-6-|E(P_i')|. We use this only when n_i'>=3. The two page quotients need not have the same vertex set; they are for counting ONLY, not a biplanar reduction. Write D_i=3n-6-|E(P_i)|. For each u outside A write k_{i,C}(u)=|N_{P_i}(u) intersect C| and define

    S_i(A)=sum_{u outside A} sum_C max(0,k_{i,C}(u)-1).

This counts exactly the duplicate edges lost to outside vertices. There are no edges between distinct components of P_i[A]. All internal edges of each C disappear and exactly |C|-1 vertices disappear. Consequently, directly subtracting the two planar Euler deficits,

    S_i(A) = F_i(A)-D_i+D_i'.
    S_1(A)+S_2(A) = F(A)-D+D',     D'=D_1'+D_2'>=0.       (1)

This identity is independent of rotation and does not require maximal planar original pages.

### Single stationary region: one charge per boundary vertex

Allow a fixed terminal partition T (T denotes the union of its nonsingleton classes); A is disjoint from T and stationary for this partition. For each u outside A having an actual neighbour in A, let k(u)=|N_G(u) intersect A| and r(u) count the distinct page components C incident to u, counting separately on the two pages. Then the total duplicate contribution of u to S is exactly k(u)-r(u). For nonterminal u, stationarity gives d_G(u)-sigma(u)-k(u)>=11. Such a vertex cannot be low, so

    q(u) = (k(u)-r(u)) + (r(u)-1) + sigma(u) + g(u),
    g(u)=d_G(u)-sigma(u)-k(u)-11>=0.

Sum over nonterminal boundary vertices. Write Q_partial for their actual total excess, S_T for the sum of k(u)-r(u) over boundary terminals, R_partial=sum(r(u)-1), Sigma_partial=sum sigma(u), and G_partial=sum g(u). Equation (1) gives the exact charge identity

    Q_partial + D + S_T
       = F(A)+D' + R_partial + Sigma_partial + G_partial.       (2)

The same high vertex is charged once, even when it touches many components on either page. Its repeated attachments consume excess via S; touching multiple distinct components/pages consumes the additional R_partial. The terminal term is essential: without it the statement is false for a fixed terminal pair. For terminal-free A we get F(A)+R_partial+D'<=Q_partial+D, with the stronger exact slack formula (2).

## 3. Packing theorem for separate stationary regions

Let A_1,...,A_b be nonempty pairwise disjoint, pairwise ANTICOMPLETE sets of G, each separately stationary for the no-savings, no-terminals rule. In fact only singleton stability is needed in this section. They need not be connected and their union A need not itself be stationary. Assume the simultaneous component contractions of section 2 leave at least three vertices on each page (automatic if b>=3). Write Q_partial for the excess of outside vertices touching A.

**Theorem.**

    sum_j F(A_j) + D' <= 4 Q_partial + 3D.                   (3)

The main point is to charge ALL regions simultaneously, not add (2) for each separately (which could multiply the available excess).

### 3.1 Local overlap bound

For a boundary vertex u outside A, let k_{ij} count its neighbours in A_j on page i. Separate stationarity implies sum_i k_{ij}<=d_G(u)-11=1+q(u), for every j. Boundary vertices cannot be low. Put q=q(u). The duplicate contribution s(u) across both pages is at most

    sbar(u)=sum_{i,j} max(0,k_{ij}-1),

because splitting a region into its page components only reduces the duplicate count. If q=0, sbar=0. If q>=3, each positive term has k_{ij}<=q+1 and (k_{ij}-1)/k_{ij}<=q/(q+1). Hence

    sbar <= q(12+q)/(q+1) <= 4q      (q>=3).

It is the small q=1,2 cases where a degree-only charge fails; planar link geometry saves the argument.

Complete the two pages independently to simple spherical triangulations on V(G). This is possible for n>=3, and we have n>=12. There are exactly D added edge occurrences. At u, let a(u) count its added spokes across the two completed links. In each cyclic link label every ACTUAL page-neighbour of u in A_j by j, and leave all other positions blank, including neighbours reached only by an added spoke. Let b(u) count cyclic adjacent pairs of positions carrying two different nonblank labels, across both links. Since the regions are anticomplete, the rim edge between such positions must be an added edge of the triangulation. Every added edge is incident to two facial triangles, hence is a rim edge at at most two opposite vertices. Therefore

    sum_V a(u)=2D,    sum_V b(u)<=2D.                       (4)

For each positive group (i,j), meaning k_{ij}>=2, allocate its k_{ij} labelled positions plus one gap, unless that label occupies the entire cyclic link. Choose the start of any run of that label. Its preceding position is blank, in which case allocate that blank, or carries another label, in which case allocate the corresponding counted transition. Distinct groups use disjoint labelled positions, distinct blanks and distinct transitions; a blank or transition has only one successor. A full-link group needs no allocated gap. If f is the number of full-link positive groups (<=2), then

    sum_{positive groups} (k_{ij}+1) <= d_G(u)+a(u)+b(u)+f.

For q=1, all positive groups have k=2, and f=0 because every completed link has length at least three. Write z=a+b. Then 3 sbar<=13+z. Since sbar,z are integers, this implies sbar<=4+z/2: if sbar>=5, then z>=3sbar-13>=2(sbar-4).

For q=2, every positive group has k=2 or 3, so k-1<=(k+1)/2. Therefore

    sbar <= (14+z+f)/2 <= 8+z/2.

Combining all q gives the uniform local bound s(u)<=4q(u)+(a(u)+b(u))/2. In the completed triangulation, added edges need not be disjoint across pages; (4) counts edge occurrences independently. No original cross-region edge is assumed missing unless anticompleteness actually holds.

### 3.2 Global sum

Sum over exterior boundary vertices, using (4), to obtain S(A)<=4Q_partial+2D. Because the A_j are anticomplete, the components of each induced page on A lie inside individual A_j and F(A)=sum_j F(A_j). Apply the single global contraction identity (1), obtaining (3). Q_partial can be replaced by Q, but not multiplied by the number of regions. This proves the all-order inequality even when a high vertex touches arbitrarily many of the separate regions.

## 4. Unavoidable interaction or one-page closure

In the fixed hypothetical minimum counterexample, suppose for contradiction to independence that ALL |L| free closures C(v), v in L, are pairwise disjoint and anticomplete. Their number is >=24, so the contraction-size hypothesis of (3) is automatic. Then

    sum_{v in L} F(C(v)) <= 4Q+3D
                         = 4|L|-96-5D.                  (5)

In particular at most Q+floor(3D/4) of the low seeds have F>=4. Thus at least

    |L| - Q - floor(3D/4) = 24+ceil(5D/4)

of them have F<=3. Each such free closure is connected in the union, by section 1. If it contains edges on both pages, each page contributes >=2, impossible. Hence ALL its internal edges lie on at most one page. More precisely:
* F=0: the closure is a singleton;
* F=2: the closure is one edge, on one page;
* F=3: the closure has at least three vertices and is a maximal planar induced subgraph on one page, with no edges on the other page (Euler equality).

The F=3 case includes a triangle on three vertices. These are the only possibilities at F<=3.

**Unconditional dichotomy for the hypothetical G:** either two distinct low seeds have overlapping or adjacent free closures, or there are at least 24+ceil(5D/4) low seeds of exactly the one-page/singleton types above. In particular, if all low seeds can activate at least one actual edge of each page, interaction is unavoidable. More generally (3) bounds any anticomplete packing of b>=3 active two-page regions by b<=Q+floor(3D/4), without requiring that they are the only closures.

This uses the exact Euler degree budget and handles arbitrarily many isolated low vertices; no assumption that L has large connected components. It is an unavoidability theorem for a structural alternative, not for a reducible configuration. Interaction of free seeds is NOT automatically a simultaneous colour-saving certificate.

## 5. Geometry of the dormant one-page alternative

Use global minimum order here. Let C=C(v) be a free closure of low v and suppose the second page Q_page[C] has no edges, so B=N_{Q_page}(v) lies entirely outside C. Partition B by the connected components of P[C complement], where P is the other page.

**Concentration theorem.** Every pair x,y in different parts must be adjacent on Q_page. Otherwise, in P-C they lie in different components and can be identified by a planar vertex-sum. In Q_page they have the path x-v-y with interior deleted in C. These independent contractions yield a biplanar quotient of G-C. The pair is nonadjacent in G (there is no P edge across those components), so the paid-free-closure argument of section 1 extends and contradicts G. Thus every cross-part pair has a Q_page edge.

If |B|>=5, there must be a part containing at least |B|-1 vertices. Indeed, if no part contains that many, a union of parts of size between 2 and |B|-3 inclusive exists: if some part has size 2..|B|-2, use it or its complement to get that range; otherwise all parts are singletons. Choose two vertices from that union and three from its complement. All six cross edges lie in Q_page, and v is Q_page-adjacent to the three. These vertices yield a K3,3 subgraph of Q_page, impossible. The same cross-part adjacency statement holds at smaller |B|, without the >=|B|-1 conclusion.

If C is the F=3 type, its P-induced subgraph is a triangulation on its vertices. In any embedding of P, each connected component of P-C lies in a single face of P[C]: a connected path avoiding C cannot cross its embedded edges or vertices. Thus if d_{Q_page}(v)>=5, all but at most one Q_page-neighbour of the seed must be situated inside a SINGLE TRIANGULAR FACE of P[C]. This is a strong cross-page funnel condition for the dormant alternative. It does not say that the opposite-page neighbours actually touch that face's boundary, nor that such concentration is impossible in a biplanar graph. Cases with small opposite-page degree remain.

This result is not merely a fixed-order pair test: C has been computed by maximal batch closure of a hypothetical paid seed, and any surviving pair across different P exterior components can pay for the entire C, irrespective of size.

## 6. Negative control: one bounded boundary can surround arbitrarily many low vertices

A linear lower bound on the excess of the exterior boundary in terms of the number of original low vertices INSIDE an arbitrary stationary region is false, even with both pages triangulated, min degree 11, K9 exclusion, and independent, separated low stars.

Take r disjoint copies of a sufficiently large isolated-defect control from ISOLATED_DEFECT_BARRIER. Each copy has two edge-disjoint spanning triangulations, 24 degree-11 vertices and all other vertices degree12, clique number <=3, and separated low closed stars. Each original page has max degree6. In each copy choose up to four facial triangles, two per page for its left/right connections, using pairwise disjoint vertex sets across both pages and avoiding all low closed stars. This is possible for sufficiently large copies: a bounded number of forbidden vertices is incident to at most six faces per vertex in either page, and the number of faces grows without bound.

Join consecutive copies in each page by a triangulated annulus between their chosen face boundaries, keeping the boundary edges and all original vertices and edges. Label the boundary triangles a_0,a_1,a_2 and b_0,b_1,b_2 in compatible cyclic order, and add the six edges a_i b_i, a_i b_(i+1 mod 3). This is the triangulated triangular-prism belt; remove the two open facial disks and join the two spheres by the belt, giving a sphere. Each joined pair of triangulations therefore becomes a triangulation on the union of its vertex sets. Distinct join triangles are disjoint, so iterate along the chain. The two pages' new cross edges are disjoint because their endpoints are disjoint.

Every chosen boundary vertex acquires exactly two new edges, on just one page, and rises from degree12 to14. Every other degree is unchanged. Thus D=0, |L|=24r, Q=24(r-1), satisfying the exact degree budget. Each page is 3-connected; hence so is the union. No new edges touch the low stars. A clique spanning copies lies in two consecutive copies, with cross adjacency a disjoint union of two six-cycles. Since this has no K2,2 and every cross degree is two, a spanning clique has size at most three. The clique number stays <=3.

Let A be the first j entire copies, 1<=j<r. Only six vertices outside A touch A (three in each page on the next copy), each with exactly two neighbours in A and total degree14. Their effective degree is 12. Other outside high vertices have effective degree >=12; all outside low vertices are independent and have effective degree11. Thus A is stationary even for the stronger batch rule without terminals. It has 24j low vertices, but Q_partial=12 independent of j. Both induced pages on A are triangulations, so F(A)=6. Their contracted quotients are triangulations too (the contracted vertex fills the next copy's triangular face), so D'=0; S=6, R_partial=0 and G_partial=6, exactly as (2) predicts.

This is not a counterexample to the packing theorem: the copies within A are not anticomplete, and their low seeds are not claimed to have A as their exact individual free closure. It is a precise obstruction to charging exterior excess once per contained low vertex using stationarity alone. These graphs are also not claimed to be critical (indeed no proof of any new chromatic lower bound is intended). The point is that even a very large stationary region can have constant boundary cost. Any global proof must account for interaction inside such regions or use actual criticality.

## 7. Remaining proof obligation

We now have a global theorem that converts the degree budget into either forced interaction among low-seed closures or a large exceptional population of rigorously classified one-page closures. The latter obey a cross-page concentration rule. This goes beyond an independent catalogue of sufficient reductions and uses all-order geometry, including shared boundary charges and arbitrary completion deficit.

The missing step is not resolved by (3): interaction of free closures does not imply that their seeds can be simultaneously paid for by independent classes whose actual quotient is biplanar. Nor have we proved that the one-page funnel condition conflicts with genuine criticality, particularly when the opposite-page degree is small. The joined-control construction shows why replacing these tasks with a simple per-low boundary charge cannot work. Future work should extract a valid paid terminal pair from interacting seed histories, or exploit the one-page face concentration together with Agent 2's cut palettes and Agent 3's rainbow locks. Agent 4's clean-fan reduction remains an additional independent way to consume some of the blockers. No claim of universal 11-colourability or priority.
