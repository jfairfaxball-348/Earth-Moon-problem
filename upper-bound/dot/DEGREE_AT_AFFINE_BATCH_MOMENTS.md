# Arbitrary degree-AT batch: actual affine transfer by interpolation moments

30 Dec 2026. Unconditional. Generalizes EVEN_CYCLE_DEGREE_LIST_BATCH_TRANSFER (previous half-transfer required alternating balance) and connects actual affine locks to the coefficient matrix of BATCH_SIGNED_TRANSFER. Applies to arbitrary-size degree-AT induced batches, not just even cycles, with either degree-list or greedy threshold. Prior batch signed transfer was a polynomial payment certificate; this proves an actual necessary list identity after gluing and a full-payment condition for arbitrary retained profiles.

## General theorem

Let A be a full-payment affine region with profile space P. Let B be disjoint induced batch; every u∈B has baseline list size before coloring A at least

    f_B(u) = 11−d_G(u)+d_{G[A∪B]}(u).

Assume all f_B>=1 and B has a nonzero coefficient c_alpha=[X^alpha]P_B in its graph polynomial, with alpha_u<=f_B(u)−1 (degree-AT applies to connected non-Gallai B at f_B=d_B). Let p∈P, and aggregate w_u(p)=sum_{v∈A∩N(u)}p_v. Define transfer

    T_i(p) = (1/c_alpha) sum_{u∈B} w_u(p) [X^{alpha+e_i−e_u}] P_B.    (T)

A coefficient with negative exponent means zero. Then in every locking assignment of A∪B, we have actual affine profile extending p on A by p'_i=−T_i(p) on B. There is NO balance condition on w. Different allowed alpha yield different valid extensions. The entire old profile space extends injectively by restriction to A (no dimension loss).

If for EACH i∈B there exist some p∈P and some allowed alpha with T_i(p)≠0, then A∪B is full-payment at every vertex (or reducible entirely, of course). Thus arbitrary-degree AT batch can grow actual full-payment closure whenever each new position has at least one nonzero transferred row, including degree-list batches with k=d_G−11 contacts to A.

## Proof, coefficient moment

Fix exterior coloring outside A∪B. Within B choose lists of exact size f_B (any extras may be restricted); let t_i=f_B(i)−1, beta=t−alpha >=0. Work with numerical labels, or choose distinct rationally independent labels to identify their indicator-vector coefficients. For any locking assignment of union, ANY proper B list-coloring must leave A locked with tight original baseline lists; any shortage of removed distinct colors at a port would leave a bonus and pay A. Hence for any p the equality

    sum_u w_u(p) X_u = C_A(p)
    C_A(p) = sum_{v∈A} p_v sum_{c∈augmented L(v)} c

holds at EVERY proper B coloring. Write sigma_i=sum_{c∈L_B(i)}c (from the chosen exact subsets).

Define interpolation functional over this grid

    Phi(F)= sum_{a in product L_B} F(a) /
                    product_i product_{c∈L_B(i)−{a_i}} (a_i−c).

For monomials, univariate Lagrange interpolation gives factors 0 for exponent<t_i, 1 for exponent=t_i, sigma_i for exponent=t_i+1. Thus for every F of degree<=sum t_i, Phi(F)=[X^t]F. Since |alpha|=|E(B)|, total degree of X^beta P_B is sum t, so Phi(X^beta P_B)=c_alpha. For improper colorings P_B=0, for proper use invariant, giving exact moment identity

    C_A(p) c_alpha = Phi((sum_u w_u X_u) X^beta P_B).

The polynomial inside Phi on right homogeneous degree sum t +1. Only exponent vectors t+e_i can contribute (any other vector has some coordinate below t); each contributes factor sigma_i. Its coefficient there is sum_u w_u [X^{alpha+e_i−e_u}]P_B. Divide by c_alpha to get C_A(p)=sum_i T_i(p) sigma_i, exactly required extended affine identity. Valid componentwise for each color indicator because coefficients rational and labels independently generic. When actual uncolorable assignment has all lists at baseline (full-payment conclusion), these are actual profiles; absent full-payment, they remain valid on every exact-baseline lock.

Full payment: extra at A pays after coloring B by AT certificate. If extra at i∈B and T_i(p)≠0 for some p, choose two different exact-size subsets at i and fixed exact subsets elsewhere, with different sum sigma_i. Both B families colorable by same AT certificate, and if union locked both moment identities must hold with SAME C_A. RHS differs nonzero, contradiction. So any such extra pays. This works independently for each vertex using potentially different p,alpha. Thus complete proof.

This can generate ADDITIONAL profiles on B: take two different alpha transfers of SAME p and subtract, yielding supported-on-B identity; no need choose a globally single allowed alpha. Translation invariance of P_B also gives for each u:

    sum_i (alpha_i+1) [X^{alpha+e_i−e_u}]P_B / c_alpha = 1,

by coefficient of X^{alpha−e_u} in sum_i partial_i P_B=0 (when alpha_u=0 same identity via lack of other terms). Thus sum_i (alpha_i+1) T_i = sum_u w_u. For nonzero aggregate total, some transfer nonzero. Do NOT infer all positions from this.

## Even-cycle exact specialization (no balance restriction)

For induced even cycle B with f_B=2, unique feasible alpha=all1, c_alpha=2. With signs s_i=(-1)^parity, matrix M=(I+s*s^T)/2 as BATCH_SIGNED_TRANSFER:

    T_i(p) = [w_i(p)+s_i sum_u s_u w_u(p)]/2.

This is invertible on R^l. For alternating-balanced w gives half-list lemma; otherwise gives exact correction. If each row functional w_i+s_i sum s_u w_u genuinely nonzero on P, absorb full cycle with ALL old profiles, never lose a dimension. Uniform nonzero still sufficient but far from necessary. If some transfer row identically zero, extra there not covered (do not claim full payment), but exact-baseline profiles still valid, and any nonzero target row can be paid if extra at that vertex. For zero-extension target p where aggregate w≡0, extends unchanged when other profiles permit full payment.

For an even cycle plus ONE chord (endpoints s,t, degree lists 3 there, 2 elsewhere), allowed t has sum=e+1; alpha=t−e_u. By orient cycle consistently, chord s→t, c_alpha explicitly:
* u=s: (-1)^(t−s)−2;
* u=t: 2−(-1)^(t−s);
* other u: (-1)^(t−u)−(-1)^(s−u).
Hence endpoint alpha always allowed, all others when chord endpoints opposite parity. Evaluate transfer (T) using these and neighboring coefficient vectors (simple exact cycle formula). This offers concrete affine extension even for nonuniform/chorded non-Gallai links at arbitrary lengths, not generic graph-order checks.

## Actual occurrence target

Previous free-closure algebra propagated signed payment coefficients through arbitrary non-Gallai batches but actual full-payment affine closure was only available for special wheels/tight singleton gateways. This theorem transfers ACTUAL profile identities through every degree-AT batch and makes full payment a finite-dimensional row-activity condition. At each free-closure step, choose induced even cycle or one-chord cycle from a non-Gallai block (Rubin), compute its exact transfer of existing profile space, test all row functionals, preserve/augment profile ranks, and continue if all active. Need show a global strategy can always find such batch or repair zero rows; no such occurrence theorem yet. An entire connected B of degree-list-colorable non-Gallai type does have degree-AT theorem (Hladký–Král–Schauz), so existence of alpha is not the main barrier, but choose it to ensure row activity. Do not infer all rows active solely from rank of internal profiles. Universal bound unchanged.

## Extra linear annihilator constraint from surplus total degree

Let t_i=f_i−1, B polynomial P_B degree e. If sum t_i>=e+1, then every actual invariant aggregate w obeys

    [X^gamma] ( (sum_u w_u X_u) P_B ) = 0
      for EVERY gamma<=t with |gamma|=e+1.          (A)

Proof: choose beta=t−gamma, so degree(X^beta P_B)=sum t−1, hence Phi(X^beta P_B)=0. The fixed-value identity gives Phi(X^beta L_w P_B)=0. Its degree=sum t, coefficient identity is (A). This is a local linear annihilator condition in truncated polynomial ring, independent of actual labels. If a chosen batch has no nonzero annihilator compatible with aggregate profile space, region pays directly. More generally each competing alpha-transfer must yield the SAME actual fixed vector on tight B lists; subtracting gives supported-on-B affine profiles. No claim generic multiplication by L_w injective at this high degree (usually it is not).

## Opposite-parity one-chord cycle: uniform aggregate fully pays all positions

B is an even cycle length n plus chord between 0 and b (2<=b<=n−2), degree lists f_i=d_B(i), t_i=f_i−1. Let s_i=(-1)^i and chord orientation X_0−X_b. If b odd, then for **every nonendpoint s** alpha=t−e_s has coefficient c_s=−2s_s. Under uniform aggregate w_u=a nonzero, transfer from this alpha is:

    T_i = a/2 for ALL i≠s,     T_s=0.

Since at least two nonendpoint vertices, every position i has nonzero transfer for some alpha. By general theorem, B absorbs full-payment A through this degree-list block, not just partial payment, at any even length. Different s transfers of the same p0 differ by ±(a/2)(e_s−e_t) profiles supported on nonendpoint positions, so all nonendpoint lists EQUAL as indicator vectors in any lock. (They have degree-list size2.) This gives arbitrary-length affine profile dimension growth, beyond clean wheel.
 
Hand coefficient proof: cycle polynomial oriented cyclically has central all1 coefficient2 and coefficient at 1+e_i−e_j (i!=j) equal (-1)^(i−j) (unique flipped arc). More generally two distinct plus and two distinct minus indices give nonzero iff plus/minus alternate cyclically, and sign (-1)^(sum plus−sum minus); this follows binary edge choices r_i∈{0,1}, exponent diff=r_(i−1)−r_i. For nonendpoint s, i!=s, and j!=s put
  
    F(j,i,s)=[X^(1+e_j+e_i−e_s)] ((sum_u X_u) P_cycle).

If i=j, only u=i contributes, F=(-1)^(i−s). If i≠j, terms u=i,j contribute (-1)^(j−s)+(-1)^(i−s). Other nonzero terms correspond precisely u in open arc between i,j NOT containing s, by cyclic alternation, with sign (-1)^(i+j−s−u). If i,j opposite parity, their first terms cancel and open arc has even number alternating entries, sum0. If same parity, first terms double and open arc alternating sum=−(-1)^i, total F=(-1)^(i−s). Therefore chorded coefficient of (sum X)P_B at t+e_i−e_s is F(b,i,s)−F(0,i,s)=−s_s when b odd, i!=s. For i=s, coefficient at t exactly sum_u c_(t−e_u)=0 by translation invariance or (A) with uniform w. Divide by c_s=−2s_s gives asserted half transfer. All lengths valid.

### Same-parity chord

If b even, allowed alpha at chord endpoints only (c_0=−1,c_b=1). Annihilator (A) says w_0=w_b in ANY lock. For opposite parity general compatibility is 2 sum_i s_i w_i + w_0−w_b=0 (c_0=-3,c_b=3,c_s=-2s_s other). Thus if some profile violates this even before transfer, region pays. Same-parity chord uniform contact can have zero transfer rows (exact example all vertices same parity as chord get zero); use partial-payment propagation in PARTIAL_PAYMENT_AFFINE_BOOTSTRAP rather than falsely claiming full payment. 

## Independent local check

[verify_batch_affine_moments.js](verify_batch_affine_moments.js) and [batch_affine_moments_audit.json](batch_affine_moments_audit.json) use direct graph-polynomial expansion and DFS enumeration of all proper colorings for 1,600 fixed random local list assignments on eight types of batches (cycles, chorded cycles, K2,3, clique with surplus, cycle surplus). Checked 29,800 transfer identities and 3,000 annihilator relations independently by rank of actual color-difference vectors. Separate binary-cycle orientation coefficient oracle checked 43,680 opposite-parity chord formula positions for even lengths up to30. All passed. General proofs above are not dependent on these bounded local tests; no assertion of global occurrence.
