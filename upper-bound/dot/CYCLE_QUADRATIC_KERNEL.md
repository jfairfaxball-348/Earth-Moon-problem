# Exact quadratic kernel of even-cycle residue transfer

30 Dec 2026. Builds on GENERAL_INVARIANT_DESCENT, SIGN_FREE_COMPONENT_COLLAPSE and WHEEL_AFFINE_INTERACTIONS. Unconditional arbitrary length. Negative finding: linear even-cycle transfer invertible but quadratic genuinely singular. Positive: exact kernel and narrow Lorentzian exception.

Let n≥4 even, cyclic indices. Switch alternate signs so cycle polynomial has positive factors P_C=product_i(X_i+X_(i+1)), divide by product X_i to get Laurent A. For homogeneous quadratic Q=sum a_i X_i²+sum_{i<j}b_ij X_iX_j, operator T(Q)=nonnegative-exponent part of A·Q, equivalently coefficients of P_C Q at targets 1+β for |β|=2. Symmetric M diag a_i, offdiag b_ij/2.

**Theorem:** T(Q)=0 iff M1=0 and M_(i+1,j+1)=−M_ij for all cyclic indices.

Proof: positive cycle expansion all-ones coeff2; one plus and minus coeff1; two distinct plus/minus coeff1 if alternating cyclically; double plus or minus impossible. For double target 2e_i equation 2a_i+sum_(j≠i)b_ij=0, hence M1=0. For distinct target i,j, open arcs I,J, equation
    2b_ij+a_i+a_j+sum_(k≠i,j)(b_ik+b_jk)+sum_(k∈I,l∈J)b_kl=0.
Rows simplify to sum_(I,J)b=a_i+a_j.
Write F([i,j])=1_[i,j]^T M 1_[i,j] for inclusive cyclic interval. Row zero gives sum_(I,J)b=−2F(I)−2sum_(w∈I)(M_wi+M_wj). Rearrangement yields F([i,j])+F([i+1,j−1])=2M_ij (empty interval F=0). But ordinary interval second difference yields 2M_ij=F([i,j])−F([i,j−1])−F([i+1,j])+F([i+1,j−1]). Thus all remaining equations equivalent to interval F values for equal-length proper intervals alternating sign under one cyclic shift. Recover M entries by second difference (lengths≤n−1, wrap uses symmetry), giving M_(i+1,j+1)=−M_ij. Converse: same negative-shift symmetry makes interval F alternate; row zero gives doubles. QED.

## Consequence for Lorentzian quadratics

Nonzero symmetric M negated by orthogonal cyclic shift has equal positive and negative inertia. Thus a kernel quadratic with at most one positive eigenvalue (as in SIGN_FREE_COMPONENT_COLLAPSE) must have rank2, signature (1,1). Range is 2D real invariant subspace of cyclic shift. Fourier decomposition allows constant and alternating one-dimensional pair, ruled out by M1=0, or a real rotation mode of angle 2πj/n. Conjugation of nonzero symmetric traceless 2×2 form rotates that form space by twice angle, negates only if angle=π/2 or3π/2. Thus rank-two kernel exists only for n divisible by4 and range precisely span of cos(πi/2),sin(πi/2); any traceless symmetric form there gives kernel. For n≡2 mod4 any nonzero kernel has ≥2 positive AND ≥2 negative eigenvalues.

Therefore a Lorentzian Q survives this projected transfer if n≡2 mod4 or rank≥3, except explicit rank-two 4-periodic mode. A collapse quadratic (A²−sum M_i²−sum_N X²)/2 has rank≥|N|−1 (provided those N coordinates in projected variables), so ≥4 independent N forms excludes rank2. The sign switch preserves inertia.

## Actual cycle-batch invariant transfer scope

If exterior H has polynomial invariant with homogeneous top quadratic Q supported ONLY on an induced even cycle of current degree11 vertices, batch residue at exponent10 has degree shift0 (internal n edges + 9n external contacts). If each cycle vertex has ≥2 PRIVATE external neighbors (unique to that cycle vertex), restrict top output to two such designated private variables per vertex, all other exterior coordinates zero. Every |β|=2 is attainable; coefficient of chosen private squarefree monomial is exactly projected T(Q) because each private edge selected uniquely and other cross factors supply X_v. Thus Q outside exact kernel gives nonzero degree2 invariant on H−C. Not guaranteed Earth–Moon has private neighbors or Q only cycle supported; shared boundaries/mixed supports can cancel. More general injectivity requires a separate proof.

Targeted modular ranks confirm quadratic singularity: n4 dim10 rank8, n6 dim21 rank19, n8 dim36 rank32, n10 dim55 rank51, n12 dim78 rank72. Degree1 full rank; degree3/4 also singular in examples. The exact theorem, not finite computations, governs arbitrary length. Next use profile polynomial topology/shared connector incidence to force nonzero descendants; no universal proof.


## Shared exterior incidence: a clean injectivity criterion for quadratic output

Keep Q top supported only on cycle C as above, but allow arbitrary shared external neighbors. Let T coefficients τ_vv (double exponent), τ_vw (one at each). Let B be 0/1 incidence matrix of C rows vs outside-neighbor columns, S_v=sum_{z∈N_ext(v)}X_z. Actual top batch output is

    sum_v τ_vv e_2(X_{N_ext(v)}) + sum_{v<w} τ_vw S_v S_w

(up to nonzero total sign; use ordinary signed P_C, so its T differs from positive convention only by alternate sign transforms in Q and outputs). This follows by choosing the two extra cross incidences; a doubled use at v requires two DISTINCT edges, hence e2. If M' symmetric has diag τ_vv/2, offdiag τ_vw/2, output matrix is

    B^T M' B − diag(B^T diag(M')).

In particular zero output forces b_y^T M' b_z=0 for all DISTINCT outside columns. If every column of B lies in span of its other columns (no coloop), then its self-pairing also vanishes by linear combination. If moreover B has full row rank, M'=0, so the ONLY possible cancellation is exact kernel classified above. More generally under no-coloop, M' vanishes on column span, rank(M')≤2·corank(B). Thus enough incidence diversity avoids hidden cancellation without private neighbors.

Simpler sufficient criterion: ONE private outside neighbor per cycle vertex suffices (not two). Cross coefficients between these distinct private labels force τ_vw=0 for all v≠w. Then for each v choose ANY other outside neighbor (nine available), coefficient between its private label and this other label equals τ_vv after offdiagonals vanish, forcing τ_vv=0. Thus projection injective at output for one-private-neighbor condition. Still assumes input top quadratic depends only on cycle variables; if polynomial contains outside variables, additional terms can mix and need separate argument.

These are structural incidence rank criteria at arbitrary order, not assuming all low-root cycles have private neighbors. They may be particularly useful with multiple-source profile spaces (a nonzero invariant supported entirely on a cycle can arise from eliminating a shared low connector whose active neighbors all in that cycle).
