# Clean mixed-degree fans: a quotient-free criticality obstruction

9 December 2026, Agent 4. **Proved all-order list-extension theorems and a criticality-specific obstruction that the entire isolated-defect construction violates. No change to 9 <= chi_2 <= 12.** No external priority claim. Latest main inspected: 40aa4cc798f7d91123c9ae6f90dae6cb088bdf29 (Agent 1 four-twin profiles). Read the owner directive, orientation, shared findings, previous Agent 4 files, Agent 2 folding and Agent 3 multi-hub rigidity. Agent 1's four-twin work and Agent 3's colour-class solver address complementary configurations; neither is needed in the proof below. No hosted jobs.

## 1. Fixed setting and exact lists

Keep the same hypothetical 12-critical biplanar G throughout. For any proper induced patch R, colour G-R with eleven colours (ordinary criticality suffices; no quotient and no global minimum-order assumption required). Each v in R has an exterior list of size at least d_R(v)+11-d_G(v). Thus degree-12 vertices have lists of size at least d_R(v)-1, and degree-11 vertices have lists of size at least d_R(v). This is the identity quotient of the earlier framework. A nonzero graph-polynomial coefficient can certify extension even when the cut-deficit condition cannot.

For a graph R, write F_R=product over edges uv of (X_u-X_v), choosing an arbitrary orientation for signs. If a monomial of degree |E(R)| has nonzero coefficient and exponents t_v with t_v<|list(v)| at each vertex, the combinatorial Nullstellensatz gives a list colouring over the rationals (encode colours as distinct integers). One can prove this directly by multivariate Lagrange interpolation on subsets of size t_v+1: the coefficient equals the sum of F_R evaluated at all list choices divided by the products of the corresponding univariate interpolation denominators. A nonzero coefficient forces a choice making every edge factor nonzero. All degree bounds below are sufficient, not assumptions about actual list equality.

## 2. Clean double and triple fans (definitions)

Double fan: hubs x,y with edge xy; two distinct common boundary vertices a,b adjacent to both hubs; two paths from a to b with disjoint nonempty interiors, one for each hub. Every interior vertex is adjacent to its own hub. There are no further edges. If the hub degrees are p,q >=4, the paths have p-3,q-3 interior vertices. This graph has m=2n-1, interior path vertices degree 3, a,b degree 4.

Triple fan: three hubs x,y,z forming a triangle, and three distinct boundary vertices a,b,c, attached respectively to xy,yz,zx. Join the two boundary neighbours of each hub by a path with private interior; join all its private vertices to that hub. No other edges. For hub degrees p,q,r >=4, the three interior lengths are p-4,q-4,r-4 (zero permitted, giving a direct edge). Here m=2n, all private vertices degree 3, and a,b,c degree 4.

"Clean" means the whole induced union graph G[R] is exactly the described fan, not merely that one page contains these edges. Extra edges are not silently ignored. In a triangulation a patch of joined stars may have this form, but it must be checked.

## 3. Parity transfer, all path lengths

For a fan route with hub h, endpoints a,b and private vertices u_1,...,u_l, define

    F_l=(a-u_1)(h-u_1)(u_1-u_2)...(h-u_l)(u_l-b)

with the indicated path edges and one spoke per private vertex (F_0=a-b). Let C_l be its coefficient of the product u_1...u_l, a polynomial in a,b,h. The exact formula is

    C_(2s)=h^(2s)(a-b)
    C_(2s+1)=h^(2s)(ab+h(a+b)).

Proof: for l>=2 extract u_1 from (a-u_1)(h-u_1)(u_1-u_2), giving ah+(a+h)u_2. Multiplying by (h-u_2)(u_2-u_3) and extracting u_2 gives h^2(a-u_3), using u_3=b if l=2. The remaining factors are the shorter route. The cases l=0,1 follow by expansion. Thus increasing either path length by two increases the corresponding hub exponent by two while leaving boundary exponents and coefficient unchanged. The private exponent is always 1. This is an exact all-order reduction to finitely many parity bases, not bounded empirical extrapolation.

## 4. Double-fan theorem

**Every clean double fan whose hub degrees p,q are even is colourable for arbitrary lists of size at least d_R(v)-1, except that one hub needs size at least d_R(h).** By symmetry take the low hub to be x.

At p=q=4, after extracting private exponents, the residual polynomial with a convenient edge-sign convention is

    (x-y)(x-a)(x-b)(y-a)(y-b)
        *(ab+x(a+b))*(ab+y(a+b)).

The coefficient of x^3 y^2 a^2 b^2 is 3. Its exponent vector is precisely d_R-2+1_x, including the two private vertices. For arbitrary even p,q>=4 the parity transfer preserves that coefficient up to orientation sign; the increased hub caps match the increased exponents. Hence Nullstellensatz applies. In a 12-critical graph, this induced patch is forbidden if all its vertices have total degree <=12 and one hub has total degree <=11. No cofacial identification or colour saving is needed.

## 5. Triple-fan theorem

**Every clean triple fan with all three hub degrees even is colourable from arbitrary lists of size at least d_R(v)-1 at every vertex. More generally, for arbitrary hub degrees >=4, it suffices that one hub has a list of size at least its internal degree and every other vertex has size at least its internal degree minus one.**

Use the finite parity bases with p,q,r in {4,5}. Label hubs 0,1,2, taking the hub with the larger list to be 0 when present. The graph-polynomial coefficient target is

    t_v=d_R(v)-2+1_(v=0)-1_(v=j).

The following exact base coefficients use factors X_a-X_b for a<b, with a,b,c labelled 3,4,5 and private vertices numbered route by route (routes 3->5, 4->3, 5->4). All exponents nonnegative; their sum is m.

| p,q,r | j | coefficient |
|---|---:|---:|
| 4,4,4 | 0 | -6 |
| 4,4,5 | 1 | 1 |
| 4,5,4 | 1 | 1 |
| 4,5,5 | 1 | 1 |
| 5,4,4 | 1 | 1 |
| 5,4,5 | 2 | 1 |
| 5,5,4 | 1 | 1 |
| 5,5,5 | 1 | -2 |

See [check_clean_fans.py](check_clean_fans.py) for a standalone exact-integer multiplication of the literal edge factors; it truncates only monomials already exceeding the target. The recurrence in section 3 proves coverage at all larger lengths. In the all-even case j=0 cancels the extra unit, proving the stronger result without any low hub. In the remaining cases j is a hub other than 0; subtracting one from its exponent is legitimate. The proof is independent of planarity, colouring of the exterior, and existence of a quotient.

**Criticality-specific consequences.** In any hypothetical 12-critical graph:
* A clean triple fan with all hub degrees even must contain a vertex of total degree >=13.
* A clean triple fan with a degree-11 hub must contain a vertex of total degree >=13, without a parity restriction.
* A clean even double fan with a degree-11 hub must contain a vertex of total degree >=13.

The hub degrees in the fan are INTERNAL degrees, not total degrees. These are exact forbidden induced configurations and apply at arbitrary n. They exclude graphs that satisfy the earlier low-star quotient locks. They do not claim arbitrary extra chords preserve the theorem. For example, exhaustive small coefficient experiments with the (4,4) double fan found that adding two extra edges can destroy this particular polynomial certificate. This is failure of a certificate, not a proof of non-list-colourability.

## 6. Why the isolated-defect family cannot satisfy actual criticality

The previous construction has both triangulations of maximum page degree 6 with exactly 12 degree-5 vertices in each. Each page has all triangles facial and no induced 4-cycle; the two page cubes have disjoint edge sets.

Take a facial triangle in P all of whose vertices have page degree 6. Such a face exists for n>32: there are 2n-4 faces and at most 60 faces touching a degree-5 vertex. Let R be its three hubs and the union of their P-neighbourhoods.

The three opposite facial vertices of the hub edges are distinct (otherwise K4 with all triangles facial, impossible for a triangulation with more than four vertices). Each pair of hubs has exactly two common neighbours, the third hub and its opposite facial vertex. Consequently the remaining neighbours are private to one hub. The induced link of each hub is a cycle, so the private neighbours form its path between the appropriate boundary vertices. Any edge between private neighbours of different hubs creates an induced 4-cycle through the two hubs. Any edge from a private neighbour to the opposite boundary vertex not adjacent to its hub likewise creates an induced 4-cycle via one of the other hubs. Edges between two boundary vertices are prohibited by the induced hub link, since there is a nonempty private path between them. Thus P[R] is the clean (6,6,6) triple fan. Every pair of vertices of R is at P-distance <=3 (via the hubs), so no Q edge lies in R, by the disjoint-cubes property. Every vertex of R has total degree <=12. Section 5 contradicts 12-criticality.

This is an all-order violation of a genuinely criticality-specific local restriction by the entire isolated-defect family, not a new proof of its already established 10-colourability. It explains exactly why mixed-degree patches can succeed where all neighbourhood-confined quotients fail. A negative control being reducible is not an unavoidability theorem for arbitrary critical graphs.

## 7. Ownership propagation with nonzero deficit

Audit: the earlier T(G)<=4D(G) proof is valid for n>=4, as are its quotient form and cut-deficit proof; the latter works after lifting the quotient, not by assuming the smaller core quotient exists. The global and local saturation arguments correctly require minimum order in the whole biplanar class. The construction's same-star multi-class Euler argument and opposite-rim triangle argument survive independent inspection. The independent-set note has the already identified wording issue: rainbow means degree exactly k, not arbitrary degree.

Here is a strengthening of triangle ownership using the same face-incidence budget. Call a union edge tight if it belongs to exactly two distinct union triangles. Complete the two planar pages, independently, to triangulations. For each original edge, count its incident completed facial triangles containing at least one newly added edge. Total such incidences <=4D by the previous counting proof. If a tight edge has a union triangle that is not monochromatic in the original partition, that triangle cannot be one of its original facial triangles on its owning page. Because the edge has exactly two union triangles, each such mixed triangle forces a distinct missing-original-face incidence. Thus, if M is the number of mixed union triangles all three of whose edges are tight,

    3M <= 4D.

More generally count incidences of mixed union triangles with tight edges, obtaining <=4D. The number of tight edges incident to any mixed triangle is <=4D as well. This is valid even when the completion edge sets overlap; face incidences are counted within their owning pages.

When D=0, every triangle incident with a tight edge is monochromatic. If every edge is tight, form the graph on E(G) joining edges that belong to a common triangle. Its connected components are each monochromatic in every planar partition. In fact there are exactly two such components: in each saturated page the face-dual is connected, so its edges are connected by triangle adjacency; no cross-page triangle exists. Thus the edge partition is unique up to swapping pages. This proves ownership rigidity, but without control of near-face chords it does not force clean fans in every critical graph. In this exact case K4 is also excluded: its four triangles exhaust the two union triangles at each edge, force a monochromatic K4, and make all four triangles facial in that page, impossible for n>4. Accordingly this extreme class is already ten-colourable when maximum total degree <=12 by the earlier Brooks partition theorem.

## 8. Independent finite replay

Reconstructed the repository's frozen_defects.py locally with the same seed 20261209 and NetworkX 3.6.1. Checked each planar page, all degree counts, union edge triangle counts, separated closed stars, and the explicit nine-colouring. Obtained 10242 vertices, 61440 edges, 24 low vertices, 10218 high vertices, 1320 low-neighbour pairs including 1056 nonedges, 792 zero-common and 264 one-common pairs after deletion, global nonedge common-neighbour maximum 2, 643 swaps, and the exact same permutation SHA256:

    147fd13e94027bb9aeb49cc933a778486346c06202e01ac437836bc752dd7fd0

For every one-common pair independently computed its quotient's opposite-rim neighbourhoods and verified an edge with fewer than two triangles; the other 792 fail the Euler cap. No claim that the nine-colouring is optimal.

## 9. Limits and next mathematical obligation

This gives genuine mixed-degree list reductions without any quotient, and an all-order criticality obstruction missing from the earlier negative control. It does not prove that clean double/triple fans are unavoidable in arbitrary biplanar graphs with maximum degree 12. In particular, a page can have high-degree hubs even when total degree is bounded; extra same-page or opposite-page edges can spoil the induced fan, and the number of mixed triangles is not controlled by the tight-edge inequality when edges have surplus triangles. The complete maximum-degree-twelve theorem and global 11-colour theorem remain open in this investigation.

The precise next target is a charge theorem for dirty triangular patches: cover each candidate face by a high-degree-excess vertex, an odd page-degree hub, an extra induced edge, a missing face, or a shared-neighbour collision. Use the parity-free low-hub certificate and the parity-even high-only certificate together, and measure the actual costs of the extra edges rather than assuming they are absent. The all-even reduction needs no low vertex, unlike the previous cut-deficit strategy. Investigate chord-tolerant polynomial or list certificates before claiming a complete cover. Do not equate arbitrary colourability with arbitrary-list colourability.

A limited literature search was attempted on the maximum-degree-twelve Borodin-Kostochka regime and clique transversals; no literature priority claim or source-dependent improvement is made here. No general high-degree elimination, nonlocal quotient existence theorem, or all-order contradiction established.
