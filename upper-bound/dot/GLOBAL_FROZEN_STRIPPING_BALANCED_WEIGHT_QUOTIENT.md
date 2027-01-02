# Exact linear quotient of all universal rainbow constraints under frozen stripping

2 January 2027, 05:25 UK cycle. **Universal bound remains 12.** All-order target: for arbitrary globally minimum edge-maximal biplanar non11 G and arbitrary H, transport the actual root/port rainbow constraints through *every* frozen stripping round; isolate what can still block a colouring in a common terminal residual. This is a global linear identity decomposition (not a sufficient local repair, degree cutoff, or finite-order enumeration). In addition extend the previous unguarded boundary theorem to all effectively tight ports and obtain a rank budget from actual Kempe components. Unconditional unless the prior repo no-low-K8 improvement is separately invoked; it is not needed below.

## 1. Universal balanced weights in an actual 10-colourable graph

For any 10-colourable induced residual R, let U(R) be the real vector space of c in R^{V(R)} such that for EVERY proper 10-colouring f and EVERY label a,
    sum_{v:f(v)=a} c(v) = b(c):= (sum_{v in R}c(v))/10.
This is a vector space (possibly zero), and b is determined by summing over all labels. Equivalently all label-class sums are equal in every actual colouring. A universal rainbow 10-set N gives c=1_N, b=1. Signed coefficients allowed; no assertion of positivity. For the actual minimum palette P=A+x, S=G-P, x's d_S=10 support gives such c. EVERY effectively tight p (exactly ten essential contacts E_p after removing partial B contacts) from GLOBAL_FROZEN_CLIQUE_STRIPPING_AND_EFFECTIVE_PORTS also gives 1_{E_p} in U(S). In the harmonic variant every actual tight forest port likewise.

**Support fact:** If c(v)!=0 then v is universally frozen: if any proper colouring allowed v to change alone to an unused-on-neighbours label, this would change two class sums by ±c(v), contradiction. In particular if R is 9-colourable, U(R)=0: take a proper 9-colouring viewed as a 10-colouring, and each vertex can change alone to the absent tenth label. This is stronger than merely b(c)=0.

## 2. One stripping step is an exact split linear quotient

Use B(R) as in GLOBAL_ITERATED_FROZEN_STRIPPING_KEMPE_PAYMENT: universally frozen degree9 vertices, disjoint clique components C of size c_C<=8; R'=R-B. Every proper 10-colouring of R' extends, each row N_{R'}(w) for w in C is rainbow with 10-c_C vertices and identical colour palette Q_C in EVERY colouring. J_C=[10]-Q_C and C may be permuted arbitrarily with R' fixed.

Fix ANY one representative row Y_C=N_{R'}(w_C), w_C in C. For any universal c vector, its coefficients on each C must be IDENTICAL, say lambda_C, since swapping two clique labels alone preserves every outside colour and the class sums. Define
    h_C=1_C+1_{Y_C}.
This is itself a universal balanced vector of total 10, b(h_C)=1, since C and that row together are ten distinct labels in every colouring. Its supports on *other removed cliques in this round* are empty.

Subtract all clique contributions in parallel:
    c' = c|_{R'} - sum_C lambda_C 1_{Y_C}.
For each label a the identity for a clique row is sum_{v in C} 1_{f(v)=a}=1-sum_{w in Y_C}1_{f(w)=a}. Substitution gives, for every proper colouring of R' (because every one extends):
    c' in U(R'),    b(c')=b(c)-sum_C lambda_C.
Conversely if c' is universal in R', extending by zeros is universal in R (all restrictions are proper); adding arbitrary lambda_C h_C stays universal. Thus

    **U(R) = (zero-extended U(R')) direct sum span{h_C : C component of B(R)}.**
    **dim U(R)=dim U(R') + number of B(R) clique components.**

The sum is direct because only h_C has nonzero restriction to its own C. This is equality, not only charge or rank inequality. It does not assume reconfiguration connectivity of all proper colourings. Choosing another boundary row changes h_C by a vector in U(R'), because the two rows have equal palettes in every colouring. Can equivalently average rows to get rational coefficients; fixed single rows preserve integer coefficients exactly.

## 3. At arbitrary stripping depth

Iterate all frozen-d9 stripping as in preceding cycle: R_0=S, R_{i+1}=R_i-B_i until terminal R_* connected nonempty and no universally frozen degree9 vertices. Every proper terminal 10-colouring extends. Fix rows independently at each stage. For each stripped clique C define h_C=1_C+1_row in the graph at its removal, extend by zeros to original S. These are all actual universal weights on S. By iterating the exact quotient,

    **U(S) = U(R_*) [zero-extended] direct sum span{h_C : all stripped cliques in all rounds}.**
    **dim U(S)=dim U(R_*) + total number of stripped cliques.**

In particular EVERY exact root/port rainbow identity has a unique decomposition for the selected rows:
    1_{E_p} = sum_C lambda_{p,C} h_C + c_{p,*},
    c_{p,*} in U(R_*),     sum_C lambda_{p,C} + b(c_{p,*}) = 1.
For root x use E_x=N_S(x). Coefficients lambda_{p,C} and c_{p,*} integer (row elimination); lambda may be NEGATIVE, and signed cancellations across stages are essential. Do NOT infer a positive convex combination or count all absolute coefficients as 1. All nonzero terminal coefficients are on universally frozen vertices of degree at least10 (the entire degree9 frozen set was stripped). This is the precise global residual for this entire family of universal linear rainbow identities, not an arbitrary locally chosen witness.

If terminal R_* is 9-colourable, U(R_*)=0, hence each exact root/port vector is an integer linear combination of the stripped h_C with sum lambda=1. This dichotomy is unconditionally valid, but it does not alone contradict existence of the initial 10-rainbow set.

One useful rank consequence: for any collection of actual effectively tight ports, let M be their 0/1 adjacency-incidence matrix on S using E_p (one row per port). Its row space is contained in U(S). Hence
    rank(M) <= #stripped cliques + dim U(R_*).
Likewise the row-difference vectors of ALL boundary rows at a given stage lie in the universal space of the next graph. Thus these are simultaneous global constraints, not separately counted clique copies. Need a lower bound from actual original incidence not an assumed rank independence.

## 4. Rank budget for terminal support from one actual Kempe partition

Here is an additional unconditional general bound on dim U(R), no assumption R is terminal. Let FZ be all universally frozen vertices of R (support fact above), and fix ANY proper 10-colouring f of R. Let F_a be the FZ vertices of colour a, and
    rep(v)=d_R(v)-|{f(w):w adjacent v in R}|
be the number of neighbour incidences beyond the number of distinct neighbour labels. For every c in U(R), every pair a,b and every connected component K of the induced a-b graph, the Kempe interchange in K gives
    sum_{v in K of colour a}c(v)=sum_{v in K of colour b}c(v).
Only FZ coordinates can be nonzero. Fix the c-values on F_a. For every b!=a, each component K containing t_K>=1 supported b vertices (meaning members of F_b, whether their current coefficient is zero or not) imposes one independent affine equation on these t_K coordinates, since distinct components are disjoint. Thus the dimension of the remaining possible coefficients is at most sum_{b!=a,K:t_K>=1}(t_K-1). In a connected a-b graph with t_K>=2 b vertices, writing A_K and B_K for its colour sides,
    e(K)-|A_K| >= |B_K|-1 >= t_K-1.
This is exactly sum_{v in A_K}(d_b(v)-1) (all A_K degrees positive unless isolated, no positive contribution from zero/one support). Hence
    **dim U(R) <= |F_a| + sum_{v:f(v)=a} rep(v).**
The bound is valid for EVERY choice of a and proper f, and counts all repeated incidences once per label at the actual vertex. Summing over ten a,
    **10 dim U(R) <= |FZ| + sum_{v in R} rep(v).**
In terminal R_* every FZ vertex has degree>=10. This supplies an exact rank/degree budget putting all original port vectors, all removed cliques, and terminal repeats into one inequality:
    **10(rank M-#stripped cliques) <= |FZ(R_*)| + sum_{v in R_*} rep_f(v)**
for every actual terminal colouring f (if left negative just vacuous). It does not assume pair paths from separate colourings are disjoint or that Kempe swaps connect all possible colourings. The repeat sum may be large, including non-frozen vertices, so is not automatically a bound in original high excess Q.

## 4A. Multi-port signed coefficient flow through actual original incidences

Rather than selecting a single boundary row, average all c_C rows at each stripped clique C. This is an equivalent universal weight h_C, with coefficient 1 on C and coefficient d_C(w)/c_C on later vertex w. The quotient and direct sum remain valid. Keep all port rows of M together, in a vector space with basis e_p indexed by effectively tight ports p. For a vertex u, let m(u)=sum_{p: u in E_p}e_p be its initial incidence vector. At each stripped clique C the current coefficient vectors are identical, called lambda_C (this equality across every clique vertex is mandatory, not a chosen routing). The exact vector recurrence for EVERY v in C is
    **lambda_C = m(v) - sum_{D stripped earlier} d_D(v) lambda_D/c_D.**
For EVERY terminal u, its remaining vector is
    **zeta(u) = m(u) - sum_{D stripped} d_D(u) lambda_D/c_D.**
Thus one term e_p per actual effective P edge and one term -lambda_D/c_D per actual earlier D edge; no fabricated carriers or repeated charge for the different colours. Integral single-row elimination is an alternative; this averaged version is rational.

Original degree supplies an exact bound on the NUMBER of incoming terms, including any zero terms or P contacts not effective: a stripped vertex has d_G(v)-9 earlier contacts, so original d11 has two, d12 three, high q+3. If zeta(u)!=0 then u is universally frozen in R_* and has d_{R_*}(u)>=10, so it has at least one and at most d_G(u)-10 earlier contacts. A terminal original d11 support vertex therefore has exactly ONE earlier contact (single basis source or single earlier clique contribution, never a mix), d12 at most TWO, high q+2. A terminal vertex anticomplete to P and all stripped cliques has identically zero coefficient. These are simultaneous capacities on actual original vertices, not one capacity per port.

Every terminal two-colour Kempe component K satisfies the vector conservation equation
    sum_{u in K with label a} zeta(u) = sum_{u in K with label b} zeta(u),
and the total vector is sum_u zeta(u)=10(1_vector - sum_C lambda_C). Consequently the rank budget in Section4 may use W={universally frozen terminal vertices adjacent to P union stripped vertices} in place of FZ, for the subspace spanned by the actual terminal port rows. This is a concrete all-order linear system with common incidence capacities and no repeated paths: low vertices in the terminal support cannot combine more than one or two incoming generators. Coefficients may cancel, so these incidence counts do NOT yet bound the rank by original high Q or force infeasibility.

### Rank increases can occur only at directly port-covered stripped cliques

Order the stripped cliques by removal layer (arbitrary order within layer, since distinct same-layer cliques anticomplete). Let V_prior be span of previous lambda_D. Modulo V_prior the recurrence says lambda_C=m(v) for every v in C. If some vertex of C has no effective port contact, m(v)=0, so lambda_C adds NO dimension. Hence define C_cov to be those stripped cliques EVERY vertex of which has an effective contact to at least one port in T. Then
    dim span_C(lambda_C) <= |C_cov|.
This excludes all indirectly activated cliques from the rank-increase count, however long the propagation.

The span of all initial m(u) equals span of all lambda_C and terminal zeta(u): one inclusion follows by forward elimination; the reverse follows by rearranging the recurrence for each stripped v and each terminal u. Thus its dimension is rank M. Project the coefficient vectors onto the quotient by span_C(lambda_C). The projected terminal vectors are precisely the projected m(u), hence supported only on W_direct={universally frozen vertices in R_* with an effective port contact}, not the whole propagated boundary. They still satisfy all universal balanced equations and pair-component conservation, by linearity. The dimension of their associated scalar identity space is exactly rank(M)-dim span_C(lambda_C) (rank of the vector-coordinate matrix equals its column span dimension). Applying the Section4 Kempe rank argument to this support gives, for every proper terminal colouring f,
    **10(rank M - |C_cov|) <= |W_direct| + sum_{v in R_*} rep_f(v).**
This improves the earlier rank bound if many peeled cliques are only indirectly reached, or most terminal frozen support has no direct port contact. It is unconditional but still may admit the degree/excess capacities of an arbitrary G. For a single tight port with no completely contacted stripped clique, no lambda can become nonzero (induction), and no removed vertex can be its effective neighbour (for an originally tight port all neighbours are effective). Do not infer that each covered clique necessarily adds independent rank; it can be dependent.

## 5. Strengthen prior boundary accounting to EVERY effectively tight port

The preceding cycle defined T by d_S(p)=10; this was unnecessarily restrictive. For each p with |E_p|=10, its effective set E_p itself is rainbow in EVERY proper 10-colouring, so its unique E_p neighbours of any a,b MUST belong to same a-b component (otherwise a component swap violates E_p's identity, regardless of partial contacts). A complete frozen clique C touched by p lies entirely in E_p. If boundary w in S0 misses p, its colour b in Q_C does not occur at w as an E_p neighbour; choose u in C adjacent w and permute C to put any a in J_C at u. The actual path from u to p's effective b-neighbour starts u,w and continues to an a-vertex in S0 (a B vertex would be a leaf); all J_C labels are consequently seen by w in S0. The prior partial-boundary argument gives other Q_C labels. Thus prior unguarded-boundary propagation and single non-reused edge debit hold with **T={p:|E_p|=10}**, including original d11 isolated ports with one partial B contact and any port whose entire surplus is partial. The guard W_C now requires adjacency to ALL effectively tight ports complete to C. This can only enlarge the actual set of marked contacts in that same original partition.

In particular if S0 admits 9 colours, all boundary vertices of every B clique are complete to it, because a partial contact would be universally frozen in S0; and every boundary of a complete clique touching effectively tight p must be adjacent p. Then C is a module in S with boundary exactly 10-c_C vertices, and an effectively tight p owns exactly one complete clique: it must see label10 in every extension of a 9-colouring of S0 via a complete B clique, and that C and its entire S0 boundary already occupy all ten effective contacts. This is a true necessary structural dichotomy in the 9-colourable-stripped case, not a proof that S0 always has 9 colours.

## 6. Remaining universal obligation

The exact quotient removes any need to guess compatible boundary lists or track all path lengths for the linear rainbow constraints. The remaining all-order question is whether original biplanar geometry, Euler surplus L-Q>=24, actual criticality and min palette force either an impossible dimension/support budget in terminal R_*, or a repair when the port identities are all in the stripped-clique span. R_* may retain arbitrarily many frozen degree10+ vertices, including original low vertices with few prior contacts, and signed coefficients may cancel. Neither the rank bound nor the 9-colourable-stripped dichotomy alone establishes 11. No finite order enumeration, no universal bound change.
