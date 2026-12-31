# Global ordinary colour-gradient currents across different low components

31 Dec 2026, ~19:44 UK. Continuation of GLOBAL_EDGE_TRANSFER_COLOUR_RING.md and GLOBAL_SINGLETON_COMPONENT_WRAP_CAPACITY.md. Arbitrary minimum-order edge-maximal biplanar non-eleven-colourable G, arbitrary H. No BK. **No 11-colour proof.**

## Direct all-order bridge attacked

The previous edge transfers identify deletion polynomials only within a connected original degree11 component. Can the whole graph, including isolated low roots, be coupled using ONE common polynomial coefficient flow, rather than charging unrelated vacancy states? We obtain an exact global identity and a real original-vertex reachability alternative via coefficient currents. This is not an actual simultaneous recoloring; that distinction remains important.

## 1. One common derivative/edge-current identity

Fix vertex order, P=P_G=product_{u<v,uv in E}(x_u-x_v), m=e(G), k=11, and reduce ordinary color ring mod x_i^k-1, writing R(f) for canonical representative. Since G is uncolorable on the k-color grid, R(P)=0. Define

    D_v = (1/k) R(x_v partial_v P).
    J_{uv}=(1/k) R(x_u P_{G-uv}) for u<v.

These are canonical polynomials with rational real coefficients. The edge current is unchanged if x_u is replaced by x_v: R((x_u-x_v)P_{G-uv})=R(P)=0. Thus, with signs + at the first endpoint and - at the second, the derivative identity is EXACT:

    D_v = sum_{w>v,vw in E} J_{vw} - sum_{w<v,vw in E} J_{wv}.     (A)

This couples ALL original vertices, not only adjacent low pairs. At any assignment with a single conflict uv, only D_u,D_v can be nonzero, and their labels agree, so every j>=0 also satisfies sum_v R(x_v^j D_v)=0. Alternatively multiply (A) by each endpoint variable's jth power and use equality of endpoint-variable actions on each current.

There is a multivariate deformation interpretation independent of graph orientations. Write P uniquely as sum_{a in [0,k-1]^V} x^a C_a(z) with z_v=x_v^k. Since C_a(1)=0 for all a, the coefficient of x^a in D_v is exactly partial_{z_v} C_a(1). This is the actual first-order coefficient of P modulo x_v^k=1+t_v for all vertices, not an approximation to coloring counts.

## 2. Degree filtration and exact conservation on the original graph

Use M_v and M_e as in the previous note. On any proper G-v coloring, regard the omitted star as polynomial in t=x_v. Its neighbor labels are the entire palette plus delta_v=d(v)-k extras. Let E_v(t) be the monic product over these extra labels, of degree delta_v. Then the product over all neighbors is (t^k-1)E_v(t). Evaluate the derivative on the color grid. With the same sign normalization Q_v as before,

    D_v = R(Q_v E_v(x_v)),

where coefficients of the extra polynomial on proper G-v states are represented by explicit polynomials obtained by dividing the omitted star product by t^k-1 (and the product is zero on improper G-v states). These coefficients have degree no more than their corresponding elementary-symmetric order: long division uses e_j(N(v)) and lower e_{j-k},e_{j-2k},..., so the full expression has degree <=delta_v in all the star variables. In particular
    deg D_v <= m-k-k M_v.                                       (B)
If delta_v<k equality holds: its x_v^delta_v coefficient is exactly Q_v, and all other terms have smaller x_v exponent, with no x_v wrap. In particular D_v=Q_v at original degree11. Higher degrees require only the inequality.

For essential edges, deg J_e<=1+deg F_e=m-k M_e. Nonessential currents vanish. Fix ANY integer r>=0 and ANY monomial x^a of total degree m-kr in the canonical range. Form the real signed numerical flow on the ENTIRE original graph by taking the x^a coefficient of every J_e, oriented from its smaller to larger endpoint. Then:

* Its support uses only edges with M_e<=r.
* At every vertex with M_v>=r its divergence is zero, by (A)-(B).
* Sources and sinks, if any, lie among vertices of strictly smaller original wrap level M_v<r.

This is a genuine common coefficient flow regardless of how many different low components and high vertices there are, and regardless of the relative numbers of actual deletion colorings. Every such finite real flow decomposes into directed cycles and directed paths from positive-divergence to negative-divergence vertices: reverse edges of negative flow and apply elementary path/cycle subtraction.

Let r0=min M_e among essential edges. At r=r0 all supported edges are exactly of that level, and every monomial in their degree-(m-kr0) currents satisfies a_u+a_v>=k on each supported edge uv. Indeed F_e has the exact diagonal kernel from the preceding transfer theorem; multiplying it by x_u gives leading kernel terms of simultaneous endpoint degree k, and any wrapping drops total degree k, so cannot contribute at this maximal degree. In the special case r0=min_v M_v the top flow has no sources at all. Thus its active edges have a genuine cycle support in the original graph at common level r0. For higher levels we must not impose the endpoint degree inequality on contributions from lower-level edges after further wraps.

Also for every v with d(v)<=21 (delta_v<11), some adjacent edge satisfies M_e<=M_v+1. Otherwise all currents have degree <=m-k(M_v+2), which cannot supply the exact degree m-k-kM_v of D_v by (A). This bound is on edge levels, even if their endpoints are of very high original degree.

## 3. All original degree11 roots with NO high neighbor necessarily send nonzero top edge currents

Let u have degree11, H_u the highest homogeneous part of F_u (or its sign normalization). For each neighbor w, M_{uw}=M_u and the exact diagonal edge formula gives, up to fixed nonzero sign,

    J_{uw} = (1/k) R((sum_{i=0}^{10} x_u^{i+1} x_w^{10-i}) F_u).

Its top potential degree is m-k M_u. Because F_u has no u variable, different terms of the kernel before reduction, apart from the single term with u exponent11, have DIFFERENT u exponents i+1. In the highest degree the term i=9, for example, is x_u^10 x_w H_u in the truncated algebra, with no cancellation from other kernel terms. If H_u has even one monomial with w exponent <=9, this term survives. Conversely if every H_u monomial has exponent10 at w, all kernel terms i<=9 wrap at w and i=10 wraps at u, so no current at that potential degree survives. Thus all top incident currents vanish iff

    every monomial of H_u contains product_{w in N(u)} x_w^10.    (C)

Now assume no neighbor is high (all have degree11 or12). Let l=number of original degree11 neighbors. In G-u, the number of edges incident to N(u) is
    sum_{w in N(u)} (d(w)-1)-e(G[N(u)])
        = 121-l-e(G[N(u)]) <= 110-l.
The union of the two completed page-link cycles spans N(u) with minimum degree2, giving e(G[N(u)])>=11. Hence (C) is impossible when l>0. If l=0, equality would force e(G[N(u)])=11, so the link union is precisely 2-regular. Its two cycles are either identical or vertex-disjoint. Identical contradicts edge-maximality: flip a shared spoke in one page to the absent edge between its two consecutive link-neighbors, retaining the spoke in the other page. Disjoint cycles have total length11, hence at least one is odd.

If (C) holds in this equality case, the coefficient of the all-ten neighborhood profile in F_u is forced by the exact edge budget: all incident-to-N(u) edges contribute N(u), no wraps possible on those vertices since they have degree11 in G-u and target10. Each has nine external neighbors and two rim neighbors. Therefore the coefficient is +/- the product of the all-ones coefficients of the TWO cycles times F_{G-N[u]}. At least one odd cycle gives a zero factor (1+(-1)^length=0), contradicting the nonzero highest part. This is exact at arbitrary exterior order.

**Consequently every original degree11 vertex u without a high neighbor has at least one incident current with nonzero homogeneous degree m-kM_u; by divergence zero at u, some single monomial of that degree has TWO or more nonzero incident current edges, all at edge level M_u.**

More generally condition (C) at ANY original degree11 vertex requires
    Q_N >= l + e(G[N(u)]) - 11,
where Q_N=sum_{w in N(u)} max(d(w)-12,0). The no-high equality case is eliminated by the odd-cycle argument.

## 4. Actual all-order reachability consequence on the coefficient-flow graph

For every original degree11 root u with no high neighbor, put r=M_u and select the monomial from Section3. A circulation/path decomposition of its SINGLE global flow from Section2 contains a directed cycle or directed source-sink path through u. In the latter case both terminal vertices have original M<r, and u is an interior vertex. All edges in the component have M_e<=r (not necessarily equal), so all their endpoint levels are <=r. Thus such a u either lies on an actual original graph cycle supporting one common nonzero coefficient flow or is traversed by a path from lower-level vertices to lower-level vertices. In the global minimum level case only the cycle possibility remains. No size limit on the routes. The coefficients are coupled across different low11 components by (A), not via separately chosen colorings or priority orders.

This is evidence that flat-level regions cannot just be dismissed as algebraically decoupled. But a coefficient flow is not a valid sequence of vacancy moves: its paths/cycles need not be compatible in any actual proper coloring. A flat flow cycle could lie entirely among degree12 vertices apart from u; cycles through other low components are not ruled out by the old Gallai-tree restriction. Likewise high-root traffic can still pay for arbitrarily many high-touching roots, and the neighbor charge does not establish that a low-charge root has no high neighbors. Therefore the exact global coupling obtained here has NOT forced the needed repair or a universal contradiction. A valid next step must use the two-page geometry to show such global flows cannot accommodate all unavoidable original roots, or extract an actual coloring from this common coefficient object, or pivot away. Do not claim mere existence of the flow as an 11-color proof.
