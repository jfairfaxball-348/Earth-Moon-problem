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
