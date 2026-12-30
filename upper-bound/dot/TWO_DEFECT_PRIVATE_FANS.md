# Two-defect private even fan: exact boundary quadratic and multi-hub savings

30 Dec 2026, 01:37 UTC. Attacks one-high-rim wheels and their arbitrary extra hub contacts. Uses [MULTI_HIGH_RIM_PAYMENT.md](MULTI_HIGH_RIM_PAYMENT.md) and [AFFINE_CONNECTOR_CONSTRAINTS.md](AFFINE_CONNECTOR_CONSTRAINTS.md). Unconditional, no graph-order bound. Distinct from the one-defect clean wheel; a private fan carries two deficits.

## 1. Exact two-extra exponent profile

Let F be an even wheel with one rim vertex h removed. Its center x has original degree11; the remaining r=l−1 (odd) path rim vertices have original degree12. In this private induced fan, baseline exterior-list cap b is r−1 at center, 0 at both path endpoints, 1 at internal path vertices. The cap sum is e(F)−2. Let s_v=(-1)^v along the path numbered 0,...,r−1. Orient spokes out of x and the path forward.

For the coefficient of P_F at b plus two unit extra exponents, the exact table is:

    center twice: 0
    center and rim v: s_v
    two rim positions v,w of same parity (incl. doubled): −s_v
    two rim positions of opposite parity: 0.

Proof: for center exponent r the remainder is oriented path polynomial P_path. Writing t for rim baseline exponents (endpoints0, internals1), coefficient at t+e_v is s_v, from the unique edge-term selection directed toward the extra exponent (r−1 even). For center exponent r−1 the remainder is −(sum_v X_v) P_path. At t+e_v+e_w the terms of the initial sum at v,w give s_v+s_w if distinct, or s_v if doubled. A term z distinct from the two can contribute only if strictly between them: its removed exponent splits the path at a zero position; one extra sink needed on each side, with coefficient s_v s_w s_z. Summing interior signs gives 0 for opposite parity, −s_v for same parity. The doubled case has no interior-split contributions. Center exponent r+1 impossible. This is an arbitrary-path-length calculation, independently checked by direct path graph-polynomial expansion for r=3,5,7,9,11 over every target.

Thus any two extra colors at same-parity rim positions, or one at center and one rim, pay the entire private fan. Two opposite-parity rim bonuses alone need not. A removed high rim h is adjacent to center and the two path endpoints (same parity), hence restoring its three contacts has the leading quadratic degree2 seen in the earlier high-wheel compression.

## 2. General arbitrary connector quadratic (exact coefficient)

Take any connectors B disjoint from the private fan, with arbitrary contacts from F. For every contact write a copy of the connector variable Y_z. Let A_+, A_- be sums of these copies over contacts at even/odd path positions, and C the sum over center contacts. Extract coefficient at b(v)+number of contacts from v to B in the private variables of P_F * product(X_v−Y_z). Exactly two cross factors must choose connector variables, so the remaining homogeneous degree2 polynomial is

    Q_F(Y) = C(A_+−A_-) − e_2(even contact copies)
                            + e_2(odd contact copies).

e_2 is over DISTINCT contact edges (copies may name same Y variable). The overall sign is fixed by orientation. This follows directly from the two-extra table, with no bound on number of connector variables or contacts.

For a connector z with center contact c∈{0,1}, e even and o odd rim contacts, the diagonal coefficient is

    [Y_z²]Q_F = (e−o)(2c−e−o+1)/2.

If designated high rim h removed from an actual chordless even wheel, it has c=1,e=2,o=0, hence coefficient +1 regardless of additional contacts to OTHER connectors. Cross coefficient with connector z (besides h) is 2c−e−o. In particular ordinary designated h always gives a nonzero quadratic, even with arbitrary many extra external high contacts.

Analogous to AFFINE_CONNECTOR_CONSTRAINTS, the list interpolation functional on chosen augmented private lists gives an actual polynomial in connector choices of degree at most2, with leading homogeneous part exactly Q_F (only total private excess 0,1,2 terms contribute). If it evaluates nonzero, fan colors. For any single connector with nonzero diagonal coefficient it is a univariate genuine quadratic, at most2 bad colors. A hub degree d with k contacts into private fan, if k>=d−8 (t+2) and this diagonal coefficient nonzero, yields reduction. Zero cases at large k have balanced even/odd contacts, except center+3 rim contacts neutral regardless parity counts. This is an actual high-hub restriction across arbitrary order.

## 3. Arbitrary extra high contacts allowed in simultaneous fan payment

Take any nonempty collection of private fans with all private portions disjoint and anticomplete. Each is an induced even wheel minus one designated high rim h, all its other rims low12 and center low11. All designated high hubs are retained as connectors B; include arbitrary other connector vertices if desired. In contrast to the earlier clean multi-high-rim family theorem, ALLOW any number of extra private-fan–connector edges beyond the three designated contacts. Connector graph itself arbitrary.

Let k_iz be #contacts from fan i to connector z, K_z=sum k_iz, t_z=d_G(z)−10. By extracting all private exponents b_i+their cross contact degrees, the remaining connector polynomial is precisely P_B * product_i Q_i. Every Q_i nonzero by its own designated h_i² coefficient. Its degree in Y_z is <=min(2,k_iz), regardless of signs or cancellations. Hence this whole nonzero product lies within every connector cap if

    sum_i max(0,k_iz−2) >= t_z   for every connector z.

Then CN proves extension. This is a robust sign-free multi-hub theorem: each designated fan contributes at least one savings unit at its high rim hub (3−2), and extra contacts can only increase these savings. If a connector used for a fan has only one or two contacts from that fan, its factor doesn't cost more than contact count. No capacity matching assumptions or restriction on exact private–hub contact incidence pattern needed; unlike prior §1 one-high wheel hub proof this covers arbitrary connectors and extra hub edges and all pairwise sharing of high hubs. Requires private portions anticomplete; still not guaranteed by global geometry.

In particular if every used connector is the designated hub of at least d_G(z)−10 fans, the condition holds even with arbitrary extra contacts. The global min counterexample needs L original roots>=Q+24, while threshold sum=Q+2|B|, so this alone does not force density with many distinct hubs. Need connect private fan savings to planar contraction charge F=l per fan, and handle two-contact groups which yield no savings or neutral quadratic. Do not claim global occurrence.

## 4. Next target

For a private fan, planar contraction charge is l (r+1 vertices, e=2r−1, 3r−e=r+1=l). A designated hub provides three same-page contacts and hence two duplicate contraction losses per fan. If many privately separated one-high-rim wheels exhaust the degree-excess budget, extra contact theorem may pay them. Need control non-designated repeat contacts, particularly 2 contacts (whether same or opposite parity), and actual overlaps / activated frontiers. The two-defect fan matrix above permits composition with other signed one-defect regions; its quadratic form may also integrate with actual color constraints as in TWO_SOURCE_FRONTIER. No universal 11-upper-bound improvement yet.
