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
