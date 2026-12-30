# Multi-high-rim wheel payment: all-order excess-charged Hall peeling

30 Dec 2026, 00:50 UTC. This attacks the high-degree rim obstacle of clean even wheel roots, complementing [STATIONARY_WHEEL_PACKING.md](STATIONARY_WHEEL_PACKING.md). Uses the exact wheel compression from [EVEN_WHEEL_OVERLAP.md](EVEN_WHEEL_OVERLAP.md) and an arbitrary-order combinatorial peeling with the GLOBAL high excess budget. Conditional occurrence hypotheses (no assumption these hold for all biplanar graphs); the deductions below are unconditional.

## 1. Multiple one-high-rim wheels at one hub

An even chordless wheel W has original degree11 center, all private rims original degree12, and one rim position h of arbitrary higher degree. Other than h, the wheel is a private region. Suppose k such wheels intersect exactly at h and their private portions are mutually anticomplete with no extra edges in the induced union. Fix any exterior coloring. For each private portion use the Lagrange interpolation on exact lists of size l at center and 2 at each private rim, before coloring h. The leading homogeneous polynomial of the resulting univariate test on h is the extracted center exponent l−1 / private rim exponents1 from the full wheel polynomial; it is precisely −X_h² (EVEN_WHEEL_OVERLAP h=1). All lower-degree terms depend on the lists. Hence at most TWO colors at h make this sufficient test vanish, regardless of ambient order and wheel length. h has >=11−d_G(h)+3k available colors. If k>=d_G(h)−10 (=q+2), this is >2k, so choose a common good h color and independently color the private regions. This is an unconditional arbitrary-number hub rule, using wheel structure rather than low Gallai blocks (credit related Agent3 [HUB_COLOUR_BUDGET](../agent-3/HUB_COLOUR_BUDGET.md)). For one or more wheels sharing multiple high rim vertices, see next section.

## 2. All-even multi-hub payment with arbitrary high degrees and family size

Consider a family of induced even chordless wheels W_i, centers all original degree11, private rim vertices all original degree12. EACH wheel additionally has a nonempty set H_i of high (degree>=13) rim vertices, called hubs. Assume:
* For each wheel, all its hubs lie in ONE rim bipartition parity (equivalently all cyclic segments between successive hubs are even; allows one hub).
* Distinct wheels intersect only in hubs. Every edge in the induced union belongs to a wheel or is an edge between hubs; in particular private portions of different wheels are anticomplete and a private portion has no extra contact to hubs outside its own wheel.
* The graph on the used hubs is independent, or more generally has a sign-compatible bipartition: each hub-hub edge joins opposite signs and each H_i consists of hubs of a single sign.

Note each wheel contributes exactly three edges per hub incidence to its hub, no wheel edge between hubs because they are in one parity. These edges are all distinct across wheels.

Let a_z be the number of wheels containing hub z, q_z=d_G(z)−12>=1 and t_z=q_z+2=d_G(z)−10. Let B be the used hubs. Extract from each wheel polynomial at fixed center exponent l_i−1 and private rim exponents1. As in EVEN_WHEEL_OVERLAP, the resulting polynomial F_i on H_i is homogeneous of degree |H_i|+1. In the all-even segment case ALL its coefficients are nonpositive and for every j∈H_i,

    [X_j * product_{z∈H_i} X_z] F_i = −1.

For completeness this follows from compression F_i=−(sum X_z) product B_e + sum X_z X_w product_{f≠e} B_f, B_e=X_z+X_w. Each positive correction term occurrence pairs with two base occurrences (mark either endpoint in the initial sum and select the opposite endpoint from its B_e). Each base occurrence is used at most twice, so total coefficients are nonpositive. The balanced coefficient is the clean even wheel's signed rim transfer, and is −1. This includes a singleton H_i giving −X_j².

All wheel edge polynomials multiply independently of one another; the extra hub graph polynomial P_B remains. After extraction the target hub caps are

    11−d_G(z)+3a_z+d_B(z)−1 = 3a_z+d_B(z)−t_z.

Every wheel contributes one baseline exponent at each hub plus one extra assigned to a SINGLE chosen hub. Hence if nonnegative capacities

    cap(z)=2a_z−t_z

admit an assignment of EACH wheel to one of its hubs with at most cap(z) wheels assigned to z, the entire induced family is reducible. Indeed select those balanced monomials of all F_i, and any nonzero monomial of P_B whose exponents <=d_B. If B independent this is direct positivity of the product of one-sign F_i. More generally flip the variables of negative-signed hubs: hub-edge factors become same-sign sums, and each F_i retains coefficient sign-coherence since all its variables have same sign and it is homogeneous. Thus the exhibited product monomial cannot cancel, and all exponent caps fit. No generic finite order search and no maximum-degree assumption.

## 3. Excess-budget peeling forces Hall once sufficiently many multi-hub wheels exist

**Theorem.** Under the preceding hypotheses, if the number of wheels with AT LEAST TWO hubs is greater than the total high excess Q_B=sum_{z∈B}q_z, some nonempty induced subfamily is directly 11-list-reducible. Single-hub wheels may be present too.

Proof: repeatedly remove entire wheel regions and hubs. When a hub is removed, delete every surviving wheel that uses it, keeping all other wheels intact; unused hubs need not be kept in the patch. Thus sign compatibility and assumptions survive. Recalculate a_z each time.

* If cap(z)=2a_z−(q_z+2)<0, remove z and its incident wheels. The number a_z removed is <=floor((q_z+1)/2)<=q_z. Charge this progress to that hub, once.
* Otherwise all capacities are nonnegative. If capacitated Hall fails, choose a nonempty wheel subset I with sum_{z∈H}cap(z)<|I|, where H=union of its hub sets. Let T be ALL surviving wheels incident to some hub of H (includes I). For z∈H, cap>=0 and q_z>=1 force a_z>=2. Thus cap(z) =2a_z−q_z−2 >=a_z−q_z. Summing,

      E(H, surviving wheels)−sum_{z∈H}q_z < |I|.

  Let I_multi be the members of I with >=2 hubs; each of these contributes >=2 incidences to H, all other T members >=1. Hence E>=|T|+|I_multi|, so

      |T| < sum_{z∈H}q_z + |I_single|.

  The number of MULTI-hub wheels removed by deleting H and T is |T|−|T_single| < sum_H q_z because T contains I. Charge those removals only to these hubs, never charge again.

If the process ever reaches an empty wheel family then all initial multi-hub wheels would have been removed with total charge <=Q_B, contrary to hypothesis. Thus a nonempty family survives with nonnegative capacities and no failing Hall subset. The capacitated assignment exists, and §2 reduces the selected family. Checks are ordinary max flow and local linear signs if constructive. Initial wheel family arbitrary size; no order cap. This is an **occurrence theorem for a sign-compatible multi-high-rim family**, not an assertion that every critical graph has one.

Consequently in a minimum counterexample there can be at most Q_B such multi-hub wheels in any family satisfying the clean/disjoint/private-contact/parity/sign assumptions. Since global number of original degree11 roots is 24+Q+2D, having all low roots furnish such wheels with at most 23 singleton-hub wheels would be impossible (even if there are other high vertices outside B, since Q_B<=Q). This directly combines hub payment with the high excess budget, rather than increasing finite candidate graph order.

## 4. Limits and next target

The sign condition and exact private-contact geometry are substantial. A selected hub set need not be all high vertices; the theorem permits an arbitrary-high H elsewhere and arbitrary wheel lengths. We do NOT assume H itself independent, and if all H independent the earlier conditional BK result separately closes it. Mixed rim parities lead to mixed compressed coefficients; cross contacts between private regions or additional high hubs outside the corresponding wheel change the factorization. Need force one of the sign-compatible families, or extend the Hall peeling to actual mixed signed polynomial/affine constraints and overlaps without overcounting high degrees. The peeling inequality cap>=a−q is the crucial global mechanism; it is robust to adding any number of hubs or using q of any size. All proofs use only existing wheel compression, noncancellation by signs, and Hall. No universal 11-colour claim.


## 5. Mixed-parity two-hub wheel pairs: unconditional sign-free square mechanism

30 Dec 2026, 00:54 UTC. This removes both the same-parity AND sign-compatible hub graph conditions for a substantial paired-family alternative. It uses elementary reciprocal-polynomial positivity, not WP.

Each chosen wheel now has exactly two high rim hubs U,V, **nonadjacent in its rim**, private rim degree12, center degree11. Keep the private-disjointness/no-extra-private-contact hypotheses from §2. The hub graph B itself can be ARBITRARY (among other hub pairs; an adjacent pair within a clean wheel would contradict inducedness, hence no hub edge is counted in these wheel factors). Compress each wheel as before. The resulting homogeneous cubic F_W, up to fixed nonzero sign, depends only on rim segment parity:

    opposite parity hubs: (U+V)(U−V)^2,
    same parity hubs:     (U+V)(U²+V²).

Both are reciprocal in the two variables:
    
    U³ V³ F_W(1/U,1/V)=F_W(U,V).

Allow arbitrary mixed parities, arbitrary hub degrees. Suppose we have a family of wheels that can be partitioned into pairs, each pair sharing exactly its same two hub labels and having the same parity type. The private portions of all wheels are disjoint as before. Let Q(X) be the product of one compressed cubic from each pair. After ignoring fixed signs, the whole compressed wheel product is Q². Let a_z count all selected wheel incidences at z (an even number), and put d_z=3a_z/2. Then

    X^d Q(X^{-1})=Q(X).

Let P=P_B be the arbitrary hub graph polynomial. We seek a coefficient in Q² P. The following exact identity proves the desired noncancellation:

    sum_alpha [X^alpha]P * [X^{d+alpha}](Q² P)
      = CT( X^{-d} Q(X)^2 P(X) P(X^{-1}) )
      = CT( Q(X)P(X) Q(X^{-1})P(X^{-1}) )
      = sum_gamma ([X^gamma](QP))² > 0.

All polynomials are real and QP nonzero; CT is just finite Laurent constant-term coefficient. The last equality is an ordinary sum of squares of coefficients, no positivity assumption on individual factors. Thus at least one nonzero coefficient at d+alpha occurs with alpha from the support of P. Automatically alpha_z<=d_B(z).

Therefore the paired family is reducible whenever for every touched hub

    d_z=3 a_z/2 <= 3a_z−t_z,   or equivalently  3a_z/2 >= q_z+2.

Indeed target d+alpha fits caps 3a_z+d_B(z)−t_z. Every private exponent was fixed to its actual list cap. This is robust to all extra hub-hub edges among different hub pairs and all sign cancellations. No BP/DP assumption.

**All-order high-excess peeling.** If the total number of paired wheels exceeds Q_B, some nonempty induced paired subfamily meets the above condition. Repeatedly delete a failing hub z and every incident wheel pair. Since a_z is even, if 3a_z/2<q_z+2 then a_z<=q_z: q=1 forces a_z=0; q=2 allows at most2; q=3 at most2; q>=4 follows 2(q+2)/3<=q. Each removed hub charged once. Cannot delete >Q_B wheels, so a nonempty paired family survives. Apply the square identity to remaining arbitrary B. This conclusion is unconditional and has no graph-order bound, no sign compatibility, no cap on high degrees. The only extra requirement versus the original multi-hub theorem is that each wheel has two nonadjacent high hubs and there are sufficient matching support/parity pairs. For example, if every low root had such a clean private-separated two-hub wheel and at most 23 were left unpaired, L>=Q+24 ensures a reduction even when the hub graph is non-3-colorable. No claim the arbitrary critical graph admits this family.

**Local corollary:** two private-separated wheels with the same two nonadjacent degree13 hubs and same parity type are reducible even if their hubs are opposite parity. More generally any even multiplicity k of the same wheel type on these two high hubs pays if 3k/2>=max(q_u+2,q_v+2). This is a consequence of the exact reciprocal identity, not a graph-order enumeration.

Next: attempt a partial pairing with leftover unpaired cycles / forests, use the positive constant-term identity to absorb extra graph factors, and seek a universal structural source of such pairs from two-page geometry and criticality. The neutral gateway and stationary packing conclusions give a parallel route through arbitrary large free regions without relying on clean high-rim family occurrence.


## 6. Unpaired opposite-parity wheels: one more square factor

For a private-separated family of two-high-hub wheels all with opposite parity nonadjacent hubs, let M be the multigraph on high hub pairs (each wheel one edge) and Q=P_M=product(U−V) with multiplicity. Up to sign, product of their compressed cubics is

    Q² * S_M,       S_M=product(U+V).

Here Q has reciprocal sign (-1)^{e(M)}, degree exponent vector d_z=a_z, the wheel-incidence degrees. Apply the same positive constant-term identity as §5 with P=S_M P_B: because X^d Q(X^{-1})=±Q(X), the left-hand sum is a fixed sign times sum of squares >0. This yields a coefficient at d+alpha with alpha in support of S_M P_B, thus at most 2a_z+d_B at z. So if every used hub has a_z>=q_z+2, the family is reducible with arbitrary hub graph and no pairing. A global peeling yields a nonempty such family whenever r>sum(q_z+1)=Q_B+|B|: remove any failing hub and its incident wheels, charge a_z<=q_z+1. This is weaker than §3 or §5 in high-excess threshold, but applies to completely unpaired opposite parity wheels without sign restrictions. In particular, if all L>=Q+24 low roots furnished such private-separated two-opposite-hub wheels using at most 23 high hubs, this would already close that structural case.

## 7. Actual cubic constraints at two hubs: sparse exceptional rows

Use Lagrange interpolation on private vertices of a wheel with two nonadjacent high hubs U,V (center target l−1 and private rim targets1). The result is a polynomial Z(U,V) of total degree at most3 in hub labels, with the homogeneous cubic just F_W above. It is homogeneous of total degree3 in hub labels PLUS named exterior list labels: each univariate interpolation moment at excess j is a homogeneous symmetric polynomial of degree j in its chosen list (from reduction modulo its list polynomial). Hence the coefficient of U² after normalizing the leading U³ coefficient to 1 is A0+epsilon V, with A0 an integer linear combination of palette labels and epsilon=−1 opposite parity, +1 same parity. Its leading U³ coefficient is a nonzero constant. For any fixed V color, at most3 U colors are bad. If there are THREE bad U colors, they are all three roots and their sum of label vectors must equal −A0−epsilon e_V.

With rationally independent colors, if two distinct V labels d,d' are triple-blocking rows, comparison of their 0/1 root-indicator vectors implies:

* Opposite parity (epsilon=−1): the triples are {a,b,d} and {a,b,d'} for one fixed two-color set {a,b}, with d,d' outside that set. Furthermore there are at most TWO triple-blocking rows total. Proof: the monic cubic restricted to such a row is (U−a)(U−b)(U−d). The coefficient of U in the actual cubic as polynomial in d has leading term −d², whereas the coefficient in these factored rows is ab+(a+b)d. Their difference is a nonzero quadratic in d, allowing at most two values. The same applies symmetrically to columns.
* Same parity (epsilon=+1): if two such rows exist, their triples are T−{d} for a fixed four-element color set T, d∈T. This algebraic pattern can occur for the divided difference of the quartic with roots T, whose homogeneous cubic is U³+U²V+UV²+V³; then four exceptional rows exist (not a claim every polynomial of that type arises from the wheel lists).

Thus opposite-parity wheel constraints have degree<=2 on each side except at most TWO special colors, unlike arbitrary cubic relations. If all wheels are opposite parity, one may pre-prune their at most two special row colors at an arbitrarily chosen endpoint and then (in an ordering that puts chosen endpoints first, for example an acyclic orientation) when coloring the other endpoint at most two colors are forbidden by the wheel. The reciprocal-square theorem above reaches a comparable sufficient capacity without caring about coloring order; this actual row description may support a sharper global charge by exploiting overlap of special colors or a smaller DP core. No proof of such a sharper bound yet.


## 8. Mixed-parity high rims with private opposite-parity degree13 vertices

30 Dec 2026, 00:57 UTC. Another unconditional extension of §§2–3. It no longer requires every original high rim vertex to lie in one parity, when the opposite-parity high vertices are private and degree13. This preserves the global charging mechanism exactly.

For each wheel, designate a nonempty set H_i of SHARED/connector high rims, all in one parity. All remaining rim vertices are original degree12 except t_i marked **private degree13 vertices** in the opposite parity. Assume each cyclic segment between successive selected hubs contains at most one such private high vertex. All private vertices of all wheels are disjoint, have no extra private contacts or extra contacts to outside selected hubs in this induced patch, and the selected hub graph has the same sign compatibility as in §2 (independence suffices). Private high vertices are NOT hubs of any other included wheel; their excess units can therefore be charged once.

Extract center exponent l−1, ordinary private rim exponents 1, private degree13 rim exponents 0 (the actual cap 11−13+3−1=0). For each even segment between selected hubs z,w:
* If it has no omitted private high, its rim path compression is B_e=X_z+X_w as before ("ordinary segment").
* If it has one omitted private high, its position j along the segment is odd. Extracting exponent zero there gives (−1)^{L−j} X_z X_w=−X_zX_w ("forced segment"), exactly the earlier wheel compression with a single zero internal exponent.

The spoke extraction at center contributes −sum of all rim variables. A mark at a selected hub contributes −(sum X_z) times the segment product. Marks on private ordinary segments produce the usual +X_zX_w corrections. A mark at a private high is impossible (target exponent0); a mark at another private vertex in a forced segment creates TWO internal zero exponents and contributes zero: the path between these two zero positions has one more edge than its internal exponent sum, with neither zero endpoint able to take an exponent. Hence, after pulling out the fixed sign of all forced segments, the compressed polynomial is

    F = −(sum X_z) product_e B_e
        + sum_{ordinary segment e=zw} X_z X_w product_{f!=e} B_f,
    B_e = X_z+X_w for ordinary, X_z X_w for forced.

All its coefficients are nonpositive by the same base-occurrence pairing proof (each correction pairs to two base choices, each marked-choice base occurs in at most two corrections). It has degree h+t+1 for h=|H_i|, t=t_i.

### Flexible nonzero monomial with t+1 extra tokens

For t=0 use the earlier balanced monomial: one exponent per hub, plus one extra assigned to any hub. For t>=1, remove the t forced segments from the cyclic hub order. The t remaining path components include isolated vertices. Each has one "component token" assigned to either endpoint (only choice if isolated). Select one variable per ordinary segment by orienting each path toward its chosen endpoint. Every hub now has exponent1, plus one extra at each chosen component endpoint (isolated hub receives exponent2 from its two incident forced segments). The final "mark token" may be assigned to ANY endpoint of ANY component, including an isolated vertex. Multiply by that marked variable from the initial sum.

The resulting monomial is nonzero: the chosen base-term occurrence is used at most ONCE in the above pairing (its marked vertex has at most one ordinary segment). Every other base occurrence is used at most twice, while each correction uses two. So #base occurrences strictly exceeds #correction occurrences for this monomial, giving negative nonzero coefficient. This also works if both extra tokens choose same endpoint (exponent3). Thus our guaranteed assignments are exactly modeled by token-slot matching, with t+1 tokens per wheel: component endpoint choices, plus one mark token choosing any endpoint. For t=0 there is just one all-hub token.

As before, every selected hub z receives baseline a_z (one per wheel incidence), and has cap(z)=2a_z−q_z−2 available slots for extra tokens. If all capacities nonnegative and these tokens can be matched, sign coherence and any hub-hub graph factor from a compatible bipartition give a nonzero bounded monomial (all private caps satisfied, and hub caps a_z+cap(z)+d_B(z)). This proves extension.

### Global peeling with omitted-high excess credits

Let Q_H be the excess sum of the selected hubs. If the number of wheels with >=2 SELECTED hubs exceeds Q_H+sum_i t_i, there must be a reducible subfamily. Thus it suffices if this number exceeds total GLOBAL Q, since omitted degree13 high vertices are private/distinct and not selected hubs.

Proof: use the same peeling as §3, removing whole wheels and their associated tokens when removing any touched hub. A negative hub capacity again removes <=q_z wheels and charge them to that hub once. When all capacities nonnegative and Hall fails for some token subset I, let H be its union of supports, and T the wheels touching H. Since cap(z)>=a_z−q_z,

    E(H, surviving wheels) < sum_{z∈H} q_z + |I|.

For a wheel i∈T let e_i=|H_i∩H|>=1 and j_i=#of its tokens in I. If j_i<=t_i, then e_i>=1+j_i−t_i. If j_i=t_i+1 (ALL of its tokens in I) and it has >=2 selected hubs, the mark support contains at least two hubs: for t=0 all hubs; for one ordinary path its two endpoints; for several components at least one endpoint each. Thus e_i>=2=1+j_i−t_i in this case also. For single-hub wheels allow an error of 1. Summing,

    E(H, surviving wheels)>=|T_multi|+|I|−sum_{i∈T}t_i.

Hence |T_multi|<sum_{z∈H}q_z+sum_{i∈T}t_i. Remove those hubs and all wheels T; charge each removed selected hub once and each removed private high once, never more. Since the initial number of multi-selected-hub wheels exceeds total available charge, the surviving family cannot become empty and must eventually satisfy Hall, proving the conditional structural theorem. This generalizes prior all-even family peeling with no graph-order bound, covers opposite-parity high positions that are private single-excess vertices, and connects the payment criterion directly to the global high excess. It does not yet treat mixed-parity SHARED hubs, private high degree14+, extra cross edges involving private portions, or multiple omitted highs in one segment.

The forced-segment compression was independently checked by expanding all original spoke/rim factors and extracting private exponents in 65 feasible hub/omitted parity patterns on rim lengths 4,6,8. All compressed coefficient dictionaries agreed exactly (hosted integer JS, no floating errors; small local algebra check only). The arbitrary-length formula and Hall peeling above are the proof.
