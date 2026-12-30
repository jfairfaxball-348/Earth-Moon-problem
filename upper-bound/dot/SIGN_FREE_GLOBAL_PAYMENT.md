# Sign-independent global seed payment via the weighted permanent theorem

30 Dec 2026, 00:16 UTC. This follows [GLOBAL_SEED_PAYMENT.md](GLOBAL_SEED_PAYMENT.md), the unresolved simultaneous-payment step of [Agent 4's GLOBAL_CLOSURE_PACKING.md](../agent-4/GLOBAL_CLOSURE_PACKING.md), and [FREE_REGION_CYCLE_COMPOSITION.md](FREE_REGION_CYCLE_COMPOSITION.md). It addresses an actual obstruction to all-order composition: cancellation when region boundary transfers have different signs, and edges among the shared connectors. No graph-order enumeration.

**Status:** Sections 1–2 and 4–5 are elementary, unconditional algebraic deductions. Section 3 is conditional on the new preprint *Proof of the Weighted Permanent Conjecture*, Hehui Wu and Ningyuan Yang, arXiv:2612.29378v2, 24 Dec 2026 ([primary paper](https://arxiv.org/html/2612.29378v2), Theorem 1.2). The relevant theorem was independently proposed/proved by Cinna Davis (credited in Wu–Yang); not our novelty. It is very recent, not treated here as a refereed result, and its full differential-form proof still needs independent audit. We checked the exact statement from v2 and the deduction below; do not conflate this dependency with John's already stated BK assumption.

## 1. Exact connector polynomial with arbitrary connector edges

Use r disjoint pairwise anticomplete induced free regions D_i, each with one forced original degree-11 root x_i and an internal coefficient profile a_i as before. Let p_i(v) be the signed coefficient at a_i−e_{x_i}+e_v. Let A=union D_i and let B be any disjoint set of connectors, NOT necessarily independent. Every original degree is at least 11. Put

    t_z=d_G(z)−10,    k_z=e(z,A),    d_B(z)=d_{G[B]}(z),
    c_z=d_B(z)+k_z−t_z,
    w_iz=sum_{v in D_i adjacent z} p_i(v),
    L_i(X)=sum_{z in B} w_iz X_z.

Take the partial coefficient of P_{G[A∪B]} at exponents a_i(v)−[v=x_i]+e(v,B) on every region vertex v. The result, up to a fixed sign, is exactly

    R(X_B)=P_{G[B]}(X_B) * product_i L_i(X_B).

Indeed, orient all interface polynomial factors from region vertices toward connectors. Homogeneity in D_i forces exactly one cross factor per region to choose its connector variable, so each weighted endpoint sum is L_i. All graph factors inside B remain; no sign-coherence condition is required for this identity. Each fixed region exponent is within the exterior list cap by the free-profile definition. Connector caps are c_z. Thus if c_z>=0 and R has any nonzero monomial within those caps, the entire induced patch is directly 11-list-reducible. This generalizes the independent-connector formula and does not require knowing a particular sink allocation.

## 2. Unconditional sign-free ample-capacity case

Write s_z=#{i:w_iz nonzero}. If all L_i are nonzero and for every z

    k_z >= t_z+s_z,

then every monomial of R lies within caps: the degree of R in X_z is at most d_B(z)+s_z<=c_z. R is a product of nonzero polynomials in an integral domain, hence has a nonzero coefficient. No sign, connector adjacency or graph-size restriction.

One useful structural corollary: suppose every used connector z has original degree>=12 (t_z>=2), touches q_z>=2 distinct free regions, and is individually greedily eligible after deletion of at least TWO touching regions (at least t_z actual neighbors in each of these). Then k_z>=2t_z+q_z−2>=t_z+q_z>=t_z+s_z. Provided each free region has nonzero aggregate transfer to at least one used connector, the family is reducible. Extra contacts or connector-connector edges do not invalidate this. In particular:

**Two nonzero free prefixes cannot meet at a common independently eligible terminal** in an actual critical graph, if the prefixes are disjoint and anticomplete. If z has d_G(z)>=12 and each prefix independently activates z, and its signed transfer after each prefix is nonzero, take B={z}. The two linear forms are nonzero multiples of X_z, the exponent 2 fits since k_z−t_z>=t_z>=2. This covers arbitrary prefix lengths and all high degrees. For ordinary greedy prefixes, the transfer to z is −w_iz exactly. If d_G(z)=11, one extra contact beyond the minimum one per region suffices. Overlap through zero transfer or earlier cross edges is not covered.

## 3. Imported all-order sign-free Hall theorem (conditional)

Wu–Yang Theorem 1.2, v2, in our notation: for nonzero linear forms F_j in variables X_z over a characteristic-zero field, positive powers p_j and nonnegative capacities c_z, if for every nonempty set J of form labels

    sum_{z in union support(F_j), j in J} c_z >= sum_{j in J}(p_j+1)−1,

then product_j F_j^{p_j} has a nonzero monomial satisfying every capacity. This includes arbitrary integer signs, not just common sign. Apply to R: one factor per connector edge (X_u−X_v) and one per region L_i. With powers 1, an equivalent sufficient check is: for every vertex subset U of B containing the support of any factor,

    sum_{z in U} c_z >= 2(e_B(U)+r_U)−1,       (WP)
    r_U=#{i: support(L_i) is contained in U}.

Here both the support and counts refer to nonzero coefficients. Proof of equivalence: the union of the supports of any form selection is U, and there are no more than e_B(U)+r_U selected. Conversely take all factors contained in U; their union may be smaller than U, but capacities are nonnegative. The Hall version can be checked by capacitated matching: demand two copies of each factor, allow ONE shared universal dummy capacity-one slot, and match to cloned variable vertices. The dummy exactly handles the common −1. Proportional factors may be grouped into powers p, reducing the number of extra demand slots from one per copy to one per group, as in the full weighted theorem. This is a genuinely all-order signed payment test, with no bounded expansion of coefficients.

### Global density implies a reducible subfamily, even with arbitrary signs and connector edges

Let E* be the number of actual region–connector edges whose region–connector pair has nonzero aggregate weight (all edges in a supported pair count, zero-weight pairs do not count). If

    E* >= sum_{z in B} t_z + 2r − 1,             (D)

then some nonempty induced subfamily of the regions and connectors is reducible (conditional on WP).

Proof. Choose a minimal subfamily with at least one region satisfying (D), keeping complete regions. Define surplus F=E*−sum t−2r+1. In this subfamily each region has nonempty supported neighborhood, otherwise dropping it increases surplus and preserves at least one region; if it were the sole region E*=0 cannot suffice. For any nonempty U⊂=B put I_U={regions whose whole supported neighborhood is in U}. Remove U and I_U. Since E* counts only supported pairs, the loss of E* is exactly E*(U,A). If the complement has at least one region it has negative surplus by minimality (unless empty); if no regions and at least one connector its surplus is <=0 because every t>=1. If empty its surplus is 1. Thus

    E*(U,A)−sum_{z in U}t_z >= 2|I_U|−1.

If complement is nonempty the stronger bound without −1 holds. In particular c_z>=0 (a singleton U with empty I_U has nonempty complement; if complement empty then I_U includes at least one region). Since

    sum_{z in U}c_z−2e_B(U)
      =e_B(U,B−U)+E(U,A)−sum_{z in U}t_z,

and E(U,A)>=E*(U,A), WP follows. The exact R coefficient identity now proves extension. This is a global analogue of the earlier sign-coherent edge density theorem: the price of removing the sign restriction is one extra unit per seed (minus one), not a finite order bound. It also removes the connector independence assumption.

### Consequence for independent degree-11 sources

Take any independent set A of a original degree-11 vertices, singleton free regions, so all supported contacts have weight +1. Let B be ALL vertices outside A of residual degree d_{G−A}(z)<=9, without requiring independence. If

    sum_{z outside A} max(0,10−d_{G−A}(z)) >= 2a−1,

then a subfamily reduces by (D). In particular the total (including negative terms) equals

    10(n−a)−2e(G−A) = 10n+12a−2m.

Thus a hypothetical minimum counterexample must satisfy 2m>10n+10a+1 for EVERY independent degree-11 set A. With m<=6n−12, it cannot have a>=ceil((2n−25)/10). This is an arbitrary-order conditional exclusion for a sufficiently large independent collection of low sources, not an assumption that such a set exists. With disconnected Gallai closures or wheel regions, A can be much larger than the number of seeds; use the corresponding supported-border deficit D directly. The remaining task is unavoidability of that deficit, not coefficient cancellation.

## 4. Elementary sign-independent local injection alternative

We can obtain an unconditional algebraic ordering test without the new preprint. Work over reals in the monomial quotient ring R_c=R[X_z]/(X_z^{c_z+1}). Multiplication by a linear form with support U is injective on the degree-d component in U variables whenever 2d<sum_{z in U}c_z (outside variables are held fixed). Proof: scale variables to make the linear form the raising operator E=sum X_z. On monomials in U define lowering F by F(X^alpha)=sum alpha_z(c_z−alpha_z+1) X^{alpha−e_z}; choose positive diagonal inner product with squared monomial norm product_z alpha_z! c_z!/(c_z−alpha_z)!, so F=E* and [F,E] acts as C−2d. If E q=0, then 0−||Fq||²=(C−2d)||q||², forcing q=0 when 2d<C. Scaling nonzero coefficients preserves injectivity.

Consequently a product of arbitrary linear factors has a nonzero bounded monomial if they can be ordered so each factor F_j has sum of capacities of its support strictly greater than TWICE the number of earlier factors whose supports meet it. In each outside-monomial fiber, degree in U is at most that count, so multiplication does not kill any nonzero component. Apply to the exact connector polynomial. This is a sufficient ordering condition, generally weaker than the full weighted Hall theorem, but fully audited elementary and useful on sparse signed interfaces. Can test by reverse peeling factors with the inequality relative to all remaining other factors. (No claim every signed Hall instance meets it.)

## 5. Compressed linear-factor elimination as a new potential all-order route

For a product of nonzero linear forms, define the incidence degree of a variable as number of factors containing it (copies counted). To extract a coefficient <=10 at a variable x, two exact operations preserve a product of nonzero linear forms:
* If incidence d<=10, extract exponent d: all incident forms contribute their x coefficients, disappear; leave the other forms.
* If d=11, write incident forms as a_i x+b_i with a_i nonzero. Extract exponent 10: replace all eleven by the single linear form sum_i b_i/a_i, times product_i a_i, if this sum is not zero. All other forms remain.

Both operations are exact coefficient extraction in a homogeneous product, so the final surviving product with bounded monomial proves 11-choosability, no matter how many variables have been eliminated. The initial degree-11 graph root operation creates a linear payment factor −sum_{N(x)} X_v. If an adjacent degree-11 y is processed next, its new form has coefficients equal to differences of neighborhood incidence vectors: common neighbors cancel exactly, lowering their incidence by TWO and enabling additional eliminations. For adjacent y12 the incidence is normally still 12, so this alone does not solve the unavoidable 11–12 edge; extracting 10 there creates the quadratic in TWO_SOURCE_FRONTIER_CONSTRAINTS instead. The new weighted permanent theorem can be applied to the remaining compressed product when it meets Hall, not only to independent free regions. Investigate whether arbitrary-size terminal incidence cores are structurally impossible in actual critical biplanar graphs, and whether one quadratic defect can be incorporated without losing the nonvanishing guarantee.

## Verification and next work

The doubled matching conjecture (a special case of the newly located WP theorem) was independently probed before finding the paper, using 729 real sign/support 3x3 diagonal-nonzero cases and 14000 random small integer arrays with manufactured capacity-doubled matchings. No counterexample. These were targeted tests of the all-order algebraic claim, NOT evidence for graph-order exclusion; superseded by reading the exact theorem statement. No claim of proof of WP or of an Earth–Moon improvement yet. Next priority: try force (D) by closure packing and a family of arbitrary-order weighted regions, strengthen the nonzero-overlap-first-event theorem in Section 2, and audit the new WP paper's proof before relying on it for a final result.


## 6. Additional classical sign test and WP proof audit

The exact connector polynomial also admits an unconditional ordinary Hall test on arbitrary connector graphs if its signed incidence graph is balanced: there exist signs assigned to each variable and each factor such that after variable sign flips and multiplying factors by a sign, every nonzero coefficient is positive. This is equivalent to positive sign product around every cycle of the bipartite factor/variable incidence graph, and is efficiently testable by propagating signs. For connector edge factors it requires opposite signs on adjacent connector vertices; for payment forms it requires compatible endpoint signs. All monomial contributions then have the same sign for each exponent, so matching factors to capacity slots suffices. The density proof of Section 3 works with E*>=sum t+r (one demand per seed) instead of 2r−1, and with arbitrary balanced connector graph: after minimal subfamily deletion, sum c(U)−e_B(U)>=r_U because E*(U,A)−sum_U t>=r_U and the remaining internal/cut edge terms are nonnegative. Balanced signs persist under restricting regions and connectors. This requires no WP preprint.

Independent initial audit of Wu–Yang v2 (24 Dec 2026): checked the substantive intermediate steps in §§2–5 from the primary HTML, including the constant-term reduction using Euler contraction, the flat induction in Lemma 3.2, deletion/restriction induction proving the uniqueness of logarithmic decomposition, polynomial primitive from the Koszul splitting and leading-degree argument, exchange-order independence and flat-pole avoidance (first exchange denominator-free by its matched nonzero incidence), specialization at parameters zero, and the two-copy argument obtaining the −1 Hall slack. No gap identified in this first hand audit; exact theorem statement and application checked. It remains a fresh preprint and all results using its full theorem are still explicitly labelled conditional. The new [AFFINE_CONNECTOR_CONSTRAINTS](AFFINE_CONNECTOR_CONSTRAINTS.md) and [STATIONARY_WHEEL_PACKING](STATIONARY_WHEEL_PACKING.md) routes bypass WP entirely for important actual wheel interactions. Do not claim a universal proof from WP or from these deductions.
