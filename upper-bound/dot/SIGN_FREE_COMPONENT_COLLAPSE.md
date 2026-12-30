# Sign-free collapse of many active component factors through a low connector

30 Dec 2026, 03:07 UTC. Attacks all-order occurrence gap of [PRODUCT_REGION_TERMINALS.md](PRODUCT_REGION_TERMINALS.md): exterior may initially have arbitrarily many active components/factors, but one shared low connector can collapse arbitrary number to one nonzero quadratic invariant, independent of signs. Builds on [GENERAL_INVARIANT_DESCENT.md](GENERAL_INVARIANT_DESCENT.md); no finite enumeration/BK.

Let D_i pairwise anticomplete full-payment regions, choose nonzero affine linear lock forms F_i on H=G−union D_i, so P=product F_i nonzero actual invariant. Fix u∈H original d_G(u)=12+q (q≥−1), k total contacts to removed union; d_H(u)=12+q−k. Among factors p have nonzero coefficient a_i at X_u (p≤k). Normalize p touched factors as X_u+L_i (divide by a_i), others product R_0 independent u. Let ℓ_i homogeneous linear top of L_i, N=N_H(u). Define

    j0=d_H(u)−10+p=q+2−k+p.

Exact elimination T_0 gives degree bound deg R_0+j0, top descendant (up to nonzero scalar)

    R_0,top · [z^j0] product_i(1+z ℓ_i) product_(v∈N)(1−z X_v).

Indeed coeff of X_u^j normalized product e_(p−j)(L), convolve with top h_(d_H−10+j)=(-1)^s e_s(N) from GENERAL_INVARIANT_DESCENT. Lower terms exactly given by full h generating function. This collapses all touched factors at once.

**Ordinary low12 connector, one contact per active region:** q=0,p=k, hence j0=2. New factor top

    Q=e2(ℓ_i, -X_v:v∈N)
     = [(sum_i ℓ_i−sum_N X)^2−sum_i ℓ_i²−sum_N X_v²]/2.

If |N|≥2, Q is NEVER identically zero over reals. Otherwise square of linear form equals sum of squares of real linear forms; on kernel of former every latter vanishes, so all proportional to one linear form (or zero). But N has two independent coordinate forms. Contradiction.

Thus whenever k≤10 and u touches k distinct active affine components once each, deleting u produces genuine nonzero quadratic factor TIMES untouched linear factors, collapsing k source factors to degree2 (saving k−2 for k≥3). No sign assumptions, arbitrary graph/region sizes. If all selected components touch u once and 2≤k≤10, H−u itself carries nonzero quadratic invariant. If H−u low-only max12 10-colorable, no-quadratic theorem contradicts; or 11vertex-critical with >290 vertices, local-spare theorem contradicts. These are arbitrary-order sufficient criteria for actual hub collapse. Important: quadratic factor need not itself be invariant if other factors remain.

**General collisions.**
- j0<0: choose moment shift m=−j0; then top simply R_0,top (elementary coefficient0=1). All touched factors disappear; if no untouched factors, nonzero constant contradiction. Equivalent actual coloring: u more available colors than active linear constraints, choose one avoiding all.
- j0=0: m=0 likewise eliminates all touched factors.
- j0=1: top linear sum ℓ_i−sum_N X. Sum of coefficients 11(sum_i s_i/a_i−1) since sum boundary weights=11s_i and p+|N|=11. Nonzero if ratio sum≠1. If zero, check actual lower constant, do not assume.
- j0=2: same sum-of-squares rank proof when |N|≥2 for ANY degree, contact multiplicities, neutral contacts. In particular high q with k−p=q gives quadratic collapse. If |N|≤1 additional form structure needed.
- j0>2 unknown general nonvanishing.

Ordinary d12 p<k reduces j0, can give stronger savings except linear cancellation. Original d11 q=−1 one-contact active gives j0=1. This connects arbitrary root count/shared hub contacts DIRECTLY to low-degree terminal hierarchy. Many components can collapse by repeated shared-connector eliminations on disjoint subsets of still-linear factors. Next force unavoidable density or design noncancelling update with already-quadratic factors also sharing connectors. No universal proof.


## Repeated quadratic collapse: real-rooted factors at the connector

The nonzero quadratic class is closed under a more general repeated elimination, under an explicit real-rootedness condition. Suppose top homogeneous touched factors P_i have total degree d_i, full degree d_i in the connector variable t=X_u, with constant leading coefficient a_i≠0, and for EVERY real assignment of other variables P_i(t) is real-rooted. (This is hyperbolicity with respect to e_u, after harmless scalar normalization.) Let p=sum d_i and keep untouched factors. Normalize P_i(t)=a_i(t^di+A_i t^(di−1)+B_i t^(di−2)+...), B_i=0 for degree1. In the top residue formula, if j0=d_H(u)−10+p=2, the replacement quadratic is

    2Q = (sum_i A_i − sum_N X)^2
          − sum_i (A_i²−2B_i) − sum_N X_v².

Indeed A_i,B_i first two elementary symmetric functions of negatives of the real roots for each real point. Each A_i²−2B_i is sum of real roots squared on every real assignment, hence a positive-semidefinite homogeneous quadratic (sum of real linear squares). Thus Q again is one linear square minus a sum of squares, and nonzero if |N|≥2 by the same rank-one argument. This extends indefinitely across shared connectors whenever the degree balance and real-rootedness in next connector hold. Any such Lorentzian quadratic factor Q with strictly POSITIVE coefficient on X_z² in its displayed orientation is hyperbolic in X_z: normalize monic, its Schur complement is negative semidefinite because at most one positive eigenvalue; discriminant≥0 for all real assignments. Negative or zero diagonal cases require more work; do not assume automatic closure at every connector.

For original independent low11 singleton roots and a first ordinary12 connector touching k roots once, the resulting Q top at another vertex z has diagonal coefficient

    [X_z²]Q = a_z(a_z−1−2 I_uz)/2

where a_z=number of those k roots adjacent to z, I_uz=1 if u,z adjacent (in H). In particular another connector nonadjacent to u, sharing at least TWO of the collapsed roots, is a positive full-degree hyperbolicity direction. If it shares exactly one, Q may be linear in z with nonconstant leading coefficient, outside the guaranteed criterion; if shares zero and nonadjacent, Q independent. This identifies explicit overlapping connector patterns enabling repeated all-order nonzero collapse rather than cancellation.

## Independent connector matching gives nonzero partial descents with arbitrary size

Let B be a set of designated connector vertices to delete, and R reserve connector vertices to RETAIN, with B∪R independent in exterior H. Assume all initial component forms can be scaled so their coefficients on B∪R are nonnegative. (Singleton roots and regions with rim-only negative-port contacts have this property.) For each u∈B let c_u=10−d_H(u)≥0. Apply T_0 successively at B; degrees d_H of other B unchanged by independence. Set every remaining variable outside R to zero in the TOP homogeneous part (palette constants ignored by taking top). Every N(u) coordinate then zero, so top h_j vanishes unless j=0. The resulting top polynomial in R is EXACTLY the coefficient of product_{u∈B} X_u^{c_u} in original product of leading linear forms restricted to B∪R. This follows successively because N(u) disjoint B∪R and no deleted B variable occurs in N of another B. Nonzero iff there is an allocation of one token per factor to a supported variable of B∪R, with exact c_u tokens at each B u and remaining tokens assigned in R (no cap on R). Nonnegative coefficients rule out cancellations. This is just capacitated bipartite matching with exact demand (force all B slots used, each factor one slot), and can be checked at arbitrary size.

If degree budget s=#factors−sum_B c_u≥0 and allocation exists, obtain an ACTUAL nonzero degree-s invariant on H−B. For s=0 immediate contradiction. For s=1,2,3 use global spare and unconditional low-terminal theorems respectively, or local critical-terminal theorem as applicable. Thus global degree-payment density may fall short by 1–3 units and still pay if the remaining graph satisfies a proved terminal criterion (not just empty). This is an explicit combinatorial occurrence reduction: find B/ reserve R with this matching, low terminal chromatic property, and arbitrary number of initial sources. No generic fixed-order expansion. The case s=0 overlaps prior sign-coherent full payment; new is retaining nonzero low-degree descendants when full payment fails. No universal occurrence proof yet.
