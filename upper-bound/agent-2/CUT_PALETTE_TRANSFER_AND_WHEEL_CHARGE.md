# Cut-palette transfer, shared support charge, and near-wheel escape

9 December 2026 — Agent 2. **Proved necessary conditions at arbitrary order and deficit; no improvement to the universal interval.** Fixed minimum-order, then minimum-size non-11-colourable biplanar G throughout. Write P,R for its pages, L,H for degree-11 and high sets, Q=sum_H(d-12), D=6n-12-m, and t(v) for the missing-spoke/rim damage in independent auxiliary triangulations of the pages (sum t=4D). Initial main fb66b343d46386360a2c40162949015e7e7be921. Read owner directive, START_HERE, shared findings/questions, both earlier Agent 2 notes, Agent 1's low-twin reduction, Agent 3's hub/signature theorems, Agent 4's ISOLATED_DEFECT_BARRIER; reviewed concurrent Agent 3 commit 69829c15a3be62bf1e9e02a9f37c6988a9344c8b before writing. No hosted jobs.

## 1. Exact cut-palette transfer

Let S be a heavy C5 endblock of G[L], z its cut vertex, and T=S-z its four noncut vertices (an induced P4). Let A be their common actual high-neighbour set of size nine, and B=N(z)-T, also of size nine. A is high; B can contain further low vertices. T has no other neighbours except the two edges to z at its endpoints.

In ANY proper 11-colouring of G-S, A and B must be rainbow with identical colour sets. Indeed, if A is not rainbow then at least three colours are unused by A; colour z from any available colour (B has at most nine colours), and use two colours outside A and different from z on T. If A is rainbow but some A colour is absent on B, give z that colour and colour T alternately with the two colours outside A. Thus both cases extend, contradicting criticality. With equal sizes the remaining possibility is exactly the asserted palette identity. It also holds in every colouring of G-T by restricting to G-S. In the latter colouring the colour of z is outside the common nine-palette.

The identical transfer holds for a heavy clique endblock K_(r+1), T its r noncut vertices, A their common high set of size 11-r, B=N(z)-T of the same size. If A repeats, at least r+1 colours are unused by A, and at least r remain after colouring z; if any A colour is absent on B, give it to z and assign the r unused A colours bijectively to T. Both arguments need actual heavy adjacency, not just equality of palettes in a single colouring.

A new geometric consequence valid for either patch S: for a in A minus B, and each page independently, contract every component of the restricted page on S touching a into a, delete other vertices of S, suppress duplicates across pages. This is a smaller biplanar graph retaining G-S and all resulting star edges a--b to the exterior support of those components. If all of B were adjacent to a in the smaller graph, its colouring would violate the palette identity. Hence some b in B is nonadjacent to a and not connected to a by a path internally in S on EITHER page. The same statement holds with A,B interchanged. (Existing cofacial edge insertion can strengthen this if the entire required star is simultaneously planar.) Also every distinct pair within A, or within B, that has common component support on both pages is compulsory adjacent by the folding lemma; they share a low neighbour in S. Form the SET of these edges, not their multiplicity across components or patches. These constraints transfer to the full G; optional local edges cannot be assumed absent.

## 2. Heavy C5 supporting excess doubles

For a heavy C5 endblock use any proper colouring of G-T. Denote the common nine-palette by U, the colour of z by c, and the remaining colour by e. For every a in A, all eight other colours of U and colour c occur among its neighbours in G-T: otherwise recolour a to the absent colour, causing a repetition in A or placing the colour of z on A, both enabling extension. Thus d(a)>=4+9=13. If a is not in B, recolouring to e when possible changes A's palette but not B's, contradicting the universal identity. Hence d(a)>=14 for a in A minus B.

Among A, the vertices with no neighbour coloured e in G-T form a clique: two nonadjacent ones can simultaneously take e, repeating an A colour and enabling extension. At most six vertices can form such a clique, since T contains an edge joined to every vertex of A and K9 is nonbiplanar. Consequently at least three a have degree >=14. Writing q_a=d(a)-12,

    sum_A min(q_a,2) >= 9 + max(3, |A minus B|) >= 12.       (1)

This is stronger than the old six-unit local excess, even after truncation. For a heavy clique endblock K_(r+1), the same transfer implies d(a)>=10+r for a in A minus B, by blocking all ten other colours in G-T (the colour of z or another A colour creates a repeated exterior colour, and any other colour changes the transferred palette). This does not assert the same C5 charge for cliques.

Two distinct heavy endblocks S_i,S_j of the same cut z (clique or C5) have t_i,t_j cut spokes respectively (r for a clique, two for C5), with |A_i|=11-t_i. In a colouring of G-T_i, the t_j cut neighbours in T_j belong to B_i and have distinct colours from the A_i palette. All are adjacent to A_j, so their colours are absent on A_i intersect A_j. Hence

    |A_i intersect A_j| <= 11-t_i-t_j.                         (2)

This is an actual overlap cap, not an assumption of independent boundary choices.

## 3. Global shared-cut accounting and a near-wheel escape theorem

Select ANY collection of heavy C5 endblocks (including all of them). Their four-vertex noncut cores are pairwise disjoint and no cut vertex belongs to a noncut core. Let k_z be the number selected at cut z, K=sum k_z, c=# distinct cuts, and U_* the union of their full low blocks, so |U_*|=4K+c.

For each high vertex a, count its support incidences e_a with selected cores (a belongs to A_i), and count the distinct selected cut vertices adjacent to a at these incidences, g_a. The actual edges used are 4e_a+g_a distinct, hence <=12+q_a. Every supporting a has q_a>=1 by (1). If q_a=1, it is adjacent to EVERY relevant cut, by section 2. Then e_a<=3; if e_a=3, g_a<=1, so all three incidences have the same cut.

Allocate charge per incidence as follows:
* q_a=1, e_a=3: 1/3;
* q_a=1, e_a<=2: 1/2;
* q_a>=2: 2/3.
The total at a is <=q_a: for q=1 immediate; q=2 permits at most three four-edge incidences; for q>=3 use (2/3)e_a <= (12+q_a)/6 <= q_a. No duplicated cut edges are charged twice in the capacity proof.

For k_z<=2, no q=1 incidence at z can have e_a=3 (that would need three cores at this same cut). All nine incidences of each block receive >=1/2, and at least three receive 2/3 by (1), total >=5. For k_z>=3, z has at most 11-2k_z high neighbours; thus at least 2k_z-2 of the nine support vertices of each block are nonadjacent to z and have q>=2. The rest receive >=1/3. This yields >=(7+2k_z)/3 per block. Define f(k)=5k for k=1,2 and k(7+2k)/3 for k>=3. Therefore

    Q >= sum_z f(k_z) >= sum_z (4k_z+1) = |U_*|.              (3)

The second inequality follows directly (equality at k=1,3; k<=5 since z has degree 11). In particular for all selected blocks with distinct cuts the charge is >=5 per block, not just four for their noncut cores.

By the deficit-independent wheel theorem at least 24+Q vertices of L have t(v)<=1. Since |U_*|<=Q, we obtain the new all-order implication:

    |{v in L minus U_*: t(v)<=1}| >= 24 + sum_z [f(k_z)-(4k_z+1)] >= 24.   (4)

Thus even if the unresolved heavy C5 endblocks survive, at least 24 near-wheel vertices lie OUTSIDE every such endblock (including their cut vertices, selecting all blocks). This directly connects a criticality-driven Q charge to geometric unavoidability. It does not exclude the endblocks themselves or imply every outside vertex is reducible. It does not add this charge to earlier Q lower bounds for other families.

## 4. Cut-face capacity: a simultaneous geometric deficit charge

For each selected cut z and page i, let p_i be the number of z--T endpoint spokes of selected heavy C5 endblocks on that page. Let h_i count the distinct high neighbours a of z on that page belonging to at least one relevant A_j (overcounting by including every high neighbour is also valid). Each actual selected spoke in the completed page has two incident facial triangles. If all their edges are original, the third vertex is in A_j and is a high neighbour of z in the same page: the noncut endpoint has no other neighbours in G[L] except z and its next path vertex, which is not adjacent to z. Each high spoke z--a supports at most two such incidences. A missing spoke at z spoils at most two selected-spoke incidences in the two incident faces, and a missing rim edge at z also spoils at most two. Every bad incidence is accounted by at least one missing spoke or rim occurrence in t_i(z). Hence

    p_i <= h_i+t_i(z),   t_i(z) >= max(0,p_i-h_i).
    t(z) >= sum_i max(0,p_i-h_i) >= max(0,4k_z-11).           (5)

The last step uses sum p_i=2k_z and sum h_i<=11-2k_z. Sum over DISTINCT cuts to obtain sum_z max(0,4k_z-11)<=4D. This does not charge any missing occurrence more than the established t budget. If one endblock has A intersect B empty, taking only its two cut spokes gives t(z)>=2. In particular the surviving no-cut-to-A local planar control in LIGHT_PALETTES_AND_HEAVY_C5 cannot have a near-wheel cut in any completion. Four or five heavy C5 endblocks sharing a cut force damage >=5 or >=9 respectively. This is a genuine geometric condition but allows large D.

## 5. Interface with Agent 3: compulsory anticompleteness and rim runs

Apply Agent 3's MULTI_HUB_RIGIDITY theorem to the induced low patch S=C5. Its block incidence column is the all-ones vector. A high vertex in A minus B has marker 1 on T, 0 on z, so nonzero signature; if q=2 its four contacts meet the qualifying threshold d-10=4. A high vertex in A intersect B has zero signature and qualifies when q<=3 (five contacts). Define
    X={a in A minus B:q_a=2},
    Y={a in A intersect B:q_a<=3},
    Z=A minus (X union Y).
Then X and Y are anticomplete. Every component of G[X] is a clique of size <=6 (K9 exclusion with a core edge). This follows by applying the rigidity theorem to the connected qualifying high component, or to adjacent pairs of unequal signatures; no planar ownership assumption. The same anticompleteness applies in a heavy K5 endblock, and the X clique bound there is <=4 since its noncut core is a K4. Section 1 provides the correct partial attachment charge for this clique case.

For any noncut x of the C5 endblock, the two auxiliary completed rims are cycles. Remove its two actual low neighbours (at most one extra connected component in the two disjoint occurrence cycles), remove the |Z| actual high neighbours of exceptional type, then remove missing spokes and missing rim edges. Each such latter deletion increases the number of components by at most one. All actual high neighbours in X union Y are retained once, and all retained rim edges are actual G edges. Thus

    c(G[X union Y]) <= 3+|Z|+t(x).                             (6)

Here c(empty)=0; the initial cycles are counted as separate occurrence graphs, even if the auxiliary pages have overlapping added spokes. X components plus Y components give exactly the left side by anticompleteness. In particular near-wheel noncut vertices force c(G[X union Y])<=4+|Z|. On actual rim segments an X--Y consecutive pair is impossible, and runs of X vertices cannot span different X cliques. Summing (6) over disjoint noncut cores supplies another overlap-safe deficit condition, sum_i 4 max(0,c(G[X_i union Y_i])-3-|Z_i|)<=4D. Do NOT add this to (5) without considering which vertices are counted; here cut vertices and noncut cores are disjoint, so in fact the two left sides may be added together for the same selected heavy C5 endblocks. The refined pagewise cut shortfall can replace the weaker cut term. This is a finite local filter for Agent 3 and a common D-budget inequality for Agent 1.

## 6. Replay and coverage audit of whole-heavy-C5 certificate

Retrieved the committed generate.cpp, verify_coverage.cpp, verify_graphs.py via GitHub. Direct git clone was unavailable (DNS); copied source into local environment. The C++ source SHA256 values match the earlier note exactly. The Python file git blob hash a69d7971584d0bf754fb88870d64ad4873e456c9 matches the fetched remote file; its SHA256 b32fd7aaaeab63f368c93436d2101aab51e884a13e9d96d91b0e5bc943ba9fee differs from the old note's stated SHA256. GCC 14.2.0 and NetworkX 3.6.1. Regenerated exact certificate SHA256 fc4e96790498ac9826b6a4f44edc00a7c0b62af37d0cb305ad56d12288452294. Executed both C++ programs successfully, with assertions enabled.

m | numeric profiles | O-covered | B rows | branch nodes | nonplanar children | surviving
---|---:|---:|---:|---:|---:|---:
0|326725|326230|495|1758|2253|0
1|113446|113165|281|952|1233|0
3|43387|43245|142|432|574|0
5|76137|75898|239|945|1184|0
total|559695|558538|1157|4087|5244|0

The full committed Python verifier with explicit Kuratowski extraction exceeded the local execution limit. Replayed every row independently using its exact support recomputation and branching, replacing only planar_or_cert with NetworkX check_planarity(counterexample=False), checking positive rotations with check_structure. Results matched every O count (3583 total), every B count and the branch/nonplanar counts above. Additionally executed the original unmodified witness verifier on 32 deterministically selected rows (four evenly spaced O rows and four B rows for each m); 16 O,16 B,41 branch nodes,57 nonplanar children, all checked explicit subdivisions. Thus complete numerical and independent planarity decision replay succeeded; a fresh complete explicit-subdivision replay was NOT completed. The earlier full replay remains a historical claim, not a substitute for today's execution.

Coverage audit: the four cycle masks are the complete dihedral/page-swap orbits. Boundary mask multisets enumerate every ownership of the 45 core-boundary edges, preserving all multiplicities, because boundary vertices are interchangeable for this local mandatory graph. Forced pairs have a common neighbour and a path through each page's restricted core, so the fold lemma genuinely requires their actual adjacency. The 22 cap follows from 50 base edges and the hereditary 14-vertex biplanar cap 72. Subset bipartite Euler pruning discards only impossible configurations; for |X|<=2 the positive cost is zero, and for larger X retaining boundary vertices of degree>=3 gives the displayed bound. The generator's common-triple check is independently redundant for coverage since verify_coverage does not use it. Sorted-submultiset inclusion embeds a nonplanar O base even with omitted other boundary vertices. The B verifier explores both page assignments for every forced edge, checking planarity monotonically; omitted optional A edges cannot rescue a nonplanar subgraph. The subdivision verifier checks edge containment, suppresses degree-two vertices and tests K5 or a connected bipartite 3-regular graph on six vertices (necessarily K3,3). No common embedding, optional-edge independence or finite bound on original n assumed. Sections 1--5 above do not depend on the whole-heavy-C5 finite exclusion.

## 7. Limits and next obligation

The new charge shows unresolved heavy C5 endblocks cannot absorb the unavoidable near-wheel population, and quantifies a joint deficit restriction on their cut and noncut vertices. Agent 4's isolated defect family nevertheless survives all of these particular restrictions vacuously: no heavy blocks and no qualifying shared high hubs. Its 10-colourability shows why unavoidability plus folding locks alone cannot prove the universal theorem. The unresolved case must use actual criticality for the near-wheel vertices outside the heavy blocks, in particular isolated lows and their distant high supports. We have not excluded the heavy endblock with full high-degree support or the r=4 true-twin core; no global contradiction is claimed. Agent 3 can test the exact cut-palette identity, two directional star-witness conditions, forced-pair sets, and X/Y anticompleteness with actual cut spokes and labelled page incidence. No new finite exclusion based on unverified enumeration.
