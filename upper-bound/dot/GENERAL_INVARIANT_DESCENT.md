# Exact arbitrary-degree invariant descent through a vertex

30 Dec 2026, 02:08 UTC. Generalizes [DEGREE_K_INVARIANT_DESCENT.md](DEGREE_K_INVARIANT_DESCENT.md), [QUADRATIC_INVARIANT_DUAL_REPAIR.md](QUADRATIC_INVARIANT_DUAL_REPAIR.md), and the top-degree recurrence in [TWO_SOURCE_FRONTIER_CONSTRAINTS.md](TWO_SOURCE_FRONTIER_CONSTRAINTS.md). This is actual-coloring algebra, valid on arbitrary-size graphs; no bounded-order check or conditional coloring theorem.

Let H be any k-colorable graph, palette C of k distinct field elements of characteristic zero, and P(X) a polynomial vanishing on EVERY proper C-coloring of H (a polynomial color invariant). Fix v, J=H-v, N=N_H(v), d=|N|. Write P(t,X_J)=sum_j p_j(X_J)t^j. Form the rational function

    R_v(t)= product_{u∈N}(t−X_u) / product_{c∈C}(t−c).

For each m≥0 define the linear operator

    T_{v,m}(P) = sum_{c∈C} c^m P(c,X_J)
                      product_{u∈N}(c−X_u) / product_{a∈C−{c}}(c−a).          (1)

Then T_{v,m}(P) vanishes on every proper C-coloring of J. Indeed for any such coloring, a term vanishes if c is used by a neighbor; otherwise coloring v with c extends properly and P(c)=0. This proof even covers nonextendable J colorings (all terms zero). No assumption d≤k.

## Homogeneous transfer formula and exact degree budget

Let

    H_v(z)= product_{u∈N}(1−z X_u) / product_{c∈C}(1−z c),
    h_j=[z^j]H_v(z), h_j=0 for j<0.

Taking partial fractions by the simple poles t=c, the coefficient of t^{−1} in t^m P(t)R_v(t) is the sum of its residues, i.e. (1); polynomial part contributes no t^{−1}. Expanding at infinity gives the exact formula

    T_{v,m}(P) = sum_j p_j h_{d−k+1+m+j}.                                      (2)

Every h_j is polynomial of total X_J degree≤j, with leading part (−1)^j e_j(X_N) for j≥0 (zero if j>d). Thus total degree of a nonzero descendant is at most

    deg P + d−k+1 + m.                                                         (3)

For d≤k−1 and m=0, degree never increases; degree drops by at least k−1−d when d<k−1. For d=k and m=0 it increases at most one. This supplies an exact arbitrary-degree propagation along actual arbitrary-length deletion sequences, allowing even nonextendable stages.

At k=11, d=10 and P=α X_v²+L X_v+R, write D1=sum_C c−sum_N X_u, D2=sum_C c²−sum_N X_u². Then (2) gives the quadratic invariant

    R + L D1 + α(D1²+D2)/2 = 0.                                                (4)

Its leading homogeneous term is R_top − L_top sum_N X + α e_2(X_N), exactly the earlier no-sink two-unit recurrence. Unlike just leading coefficients, (4) is valid on EVERY proper exterior coloring and through arbitrarily many degree-10 vertices. At d=9, formula gives L+α D1=0; thus a linear invariant is recovered, even if the earlier graph was not colorable with fewer colors. At d=8, recover α=0. Higher m gives additional necessary equations. For linear P and d=11 this reproduces the quadratic degree-k descent (up to harmless scalar/linear rearrangement).

## Nonvanishing alternative with a bounded number of moment shifts

Work modulo the palette polynomial in each variable, so deg_{X_v}P<k. If P is not the zero polynomial and all T_{v,m}(P) were polynomially zero for 0≤m≤k−1, invert the Vandermonde system in (1). Each residue P(c,X_J) product_N(c−X_u)/product_{a≠c}(c−a) would be the zero polynomial; integral-domain cancellation then gives P(c,X_J)=0 for all c, hence P=0, contradiction. Thus some shift among m=0,...,k−1 yields a nonzero descendant. If doing this in the multivariate reduced palette quotient, the unreduced polynomial is nonzero but can be a palette tautology after reduction; check this explicitly. The useful hard problem is finding a shift with sufficiently SMALL m and nonzero reduced descendant to beat the degree budget, not deriving the recurrence. Arbitrary shifts cannot be claimed to prove 11.

## No low-degree invariants if there are enough spare colors

Let χ(H)≤r<k. Then NO nonzero polynomial of total degree ≤k−r can vanish on every proper k-coloring of H. Proof: choose a fixed r-coloring using r palette labels. If P has total degree D≤k−r, choose a nonzero coefficient of monomial X^α of total degree D. Allocate α_v distinct spare labels to each vertex with α_v>0, disjoint across all these vertices (needs exactly D unused labels). Give each v the list of its original label plus its allocated spare labels. Every combination is proper: original labels were proper, and spare labels appear in only one vertex list. This Cartesian product has list sizes α_v+1 and by the elementary Lagrange coefficient identity some evaluation is nonzero, contradiction. Constant case immediate. This holds even if H is disconnected and does not require known AT/choosability facts.

Consequently, during any arbitrary-order descent, a nonzero linear invariant on a 10-colorable graph, quadratic on a 9-colorable graph, cubic on an 8-colorable graph, etc. is impossible for k=11. More generally deg of every nonzero actual invariant is at least k−χ(H)+1. One can use this stricter stopping test rather than wait until the exterior is tiny. It does NOT say a quadratic invariant cannot survive on a 10-colorable graph.

## Concrete all-order target

Initial invariant for H=G−x11 is linear, sum_{N(x)}X−sum_C c. Start actual polynomial descent through a deletion path; degree budget (3) uses only current degrees. In biplanar graph at each stage some vertex has degree≤11, so m=0 raises degree by at most one; d≤9 reduces it. Search for an unavoidability proof that a nonzero low-degree descendant persists until χ(J) is low enough, or forces a prohibited local palette structure when a descendant vanishes. The shift family (1) lets one extract extra equations at the SAME smaller graph, not just one signed leading coefficient. All of this is an unconditional arbitrary-size proof mechanism. The nonvanishing/combinatorial selection step remains unresolved.
