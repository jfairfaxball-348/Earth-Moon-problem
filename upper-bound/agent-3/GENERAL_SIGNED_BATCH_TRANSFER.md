# General signed batch transfer and the odd-rim unit coefficient

9 December 2026 — Agent 3. **Proved, all orders:** every ordinary admissible connected deletion batch (strict vertex or non-Gallai component, all residual degrees at most eleven) has an exact linear signed transfer for invariants holding in ALL proper eleven-colourings. A nonzero transferred coefficient forces the corresponding exterior neighbours to be rainbow. The same coefficient matrix transports any number of simultaneous invariants; common-domain merging is legitimate when the deletion closures contain one another's seed sets. Separately, a unit polynomial coefficient excludes the surviving all-odd-gap matching contacts of size at least three between qualifying odd rims, without finite enumeration. No universal bound improvement, priority or external peer-review claim.

Initial computational commit [94cd55e](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/94cd55ec6db7d5ef453bb61c6c9e0e03e147d4b9). Main reconciled at b945bf6a71448a574d2cd734ff23cb72fa0e8dda before recording proofs. Concurrent Agent 2 [all-parity contact forest](../agent-2/ALL_WHEEL_CONTACT_FOREST.md) already gives the stronger one-cross-edge bound for every qualifying pair; section 6 below is an alternative hand proof for the odd--odd >=3 part of its finite coefficient calculation, NOT a stronger contact bound. Dependencies: [signed singleton transfer](SIGNED_TRANSFER_AND_ODD_RIM_CONTACTS.md), [partial-rim conservation](PARTIAL_RIM_SIGNED_CONSERVATION.md), [canonical batch closure](../agent-4/BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION.md), Rubin's block lemma as in [even-wheel contact forest](../agent-2/EVEN_WHEEL_CONTACT_FOREST.md). No hosted jobs.

## 1. General coefficient elimination theorem

Let K be a finite simple graph, k a positive integer, and w:V(K)->Q a weight with

    sum_{z:phi(z)=c} w(z) = C                                      (1)

for every proper k-colouring phi of K and every label c. Assume K is k-colourable. The result also works for vector weights over Q, coordinatewise. Fix a nonempty induced deletion batch B; write J=K-B, d_out(i)=|N_K(i) intersect V(J)|. Let P(X)=prod_{ij in E(K[B])}(X_i-X_j), with arbitrary but fixed factor signs; m=|E(K[B])|. Assume a nonnegative integer vector t of total m satisfies

    p=[X^t]P != 0,     t_i <= k-1-d_out(i) for every i in B.        (2)

Define the integer matrix A and rational column a by

    A_ij=[X^(t+e_i-e_j)]P,    a_i=(sum_j A_ij w(j))/p,              (3)

where a coefficient with a negative exponent is zero. The choices of t and P are independent of the exterior colouring. Reversing a factor sign changes both numerator and denominator by the same sign.

**Theorem.** Every proper k-colouring of J extends to K. For every such colouring, if a_i!=0 then d_out(i)=k-1-t_i and ALL d_out(i) exterior neighbours of i have different colours. Moreover the new invariant valid in ALL proper colourings of J is

    w'(z)=w(z)-sum_{i in N_K(z) intersect B} a_i,
    C'=C-sum_{i in B} a_i.                                        (4)

All claims hold for vector-valued (1), using the same A/p; a nonzero vector a_i suffices for the rainbow conclusion. Weights need not be nonnegative or integral; clear denominators if desired.

**Proof.** Fix any proper exterior colouring psi of J. The available list L_i for i in B has at least k-d_out(i)>=t_i+1 distinct labels. Encode the k labels by arbitrary distinct rationals x_c. Write S=sum_c x_c and

    D_psi=C*S-sum_{z in J} w(z)*x_{psi(z)}.

Every proper list-colouring X of B satisfies sum_j w(j)X_j=D_psi, by (1). Consequently the polynomial

    F(X)=P(X)*(sum_j w(j)X_j-D_psi)

vanishes on the entire product of the lists (improper assignments have P=0).

For each i choose ANY subset U_i of L_i of size t_i+1, treating its members as encoded rationals. Reduce F by the monic univariate polynomials g_i(X_i)=prod_{u in U_i}(X_i-u). The remainder has degree at most t_i in each variable and vanishes on the product grid, so it is identically zero by repeated univariate interpolation. Its coefficient of X^t receives contributions from:
* the homogeneous degree-m part -D_psi P, with coefficient -D_psi p;
* the homogeneous degree-(m+1) part P*sum_j w(j)X_j, only through the monomials X^(t+e_i), each reduced once via X_i^(t_i+1)=(sum U_i) X_i^t_i + lower powers.

No other monomial can contribute: univariate reductions decrease individual exponents and total degree, and only a single decrease by one can reach degree m from degree m+1. Thus

    0=-D_psi*p + sum_i (sum_j A_ij*w(j)) * sum_{u in U_i} u,

or D_psi=sum_i a_i sum U_i.

If |L_i|>t_i+1, hold the other subsets fixed and replace one member of U_i by a different member of L_i. Distinct encodings imply a_i=0. For each i with a_i!=0, necessarily |L_i|=t_i+1=k-d_out(i), by the chain of inequalities; the number of distinct forbidden labels is precisely d_out(i). This proves the rainbow conclusion. The identity therefore becomes

    D_psi = sum_i a_i*(S-sum_{z in N_K(i) intersect J} x_{psi(z)}).

Substitute D_psi and rearrange to obtain sum_{z in J} w'(z)x_{psi(z)}=C'*S. Because the encodings can be ANY distinct rationals, the coefficients of each x_c must agree (vary one encoding while fixing the others). This yields (4) for each colour.

Finally, P itself cannot vanish on any such product grid: its degree is m, and [X^t]P=p!=0 survives the same remainder operation. Some assignment on the grid is proper, giving extension for every psi. QED.

The calculation is a linear refinement of the coefficient form of the Combinatorial Nullstellensatz, not a claim that arbitrary list-colourability alone implies a coefficient certificate. It gives genuine forced-unequal pairs at all exterior neighbours of any nonzero a_i, even when i is not a degree-(k-1) active singleton.

## 2. Every ordinary admissible batch has a coefficient certificate

In the present project k=11. Work on an actual residual K, with no unperformed terminal identifications or assumed degree savings. Suppose B is connected, d_K(i)<=k on B, and either some vertex has d_K(i)<k or K[B] is not a Gallai tree. These are exactly Agent 4's ordinary batch conditions with no terminal classes. Then k-1-d_out(i)>=d_B(i)-1, with strict improvement by at least one at each strict vertex. The following construction proves (2).

**Strict case.** Choose a strict root, order it first, then the remaining vertices so every other vertex has an earlier neighbour (e.g. rooted spanning-tree order). In the graph polynomial choose the earlier endpoint from each edge. Its exponent at the root is d_B(root), at every other vertex at most d_B(i)-1. Its coefficient is +/-1: an acyclic orientation is the unique orientation with its particular outdegree vector (otherwise its difference from another orientation with that vector contains a directed cycle). This includes singleton, tree, clique, odd-cycle, and arbitrary strict connected batches.

**Non-Gallai case.** By Rubin's block lemma, a non-Gallai connected graph contains an induced even cycle with at most one chord. Indeed one of its blocks is neither a clique nor an odd cycle, and blocks are induced. Call the core H. For the consistently directed even-cycle polynomial, the all-ones coefficient is 2. If a chord uv is present, take exponents all ones plus one extra at u. The coefficient in P_cycle*(X_u-X_v) is 2-[X^(ones+e_u-e_v)]P_cycle=2-(+/-1), since the latter single sink/source target has a unique endpoint choice. Thus the core has a nonzero coefficient with exponents <=d_H(i)-1.

Order the other vertices after the core, each with an earlier neighbour (connectedness). Choose the earlier endpoint on every edge outside the core. Each core exponent is increased by precisely the number of edges from that site to B-H; each other exponent is <=d_B(i)-1. The coefficient stays nonzero: the sum of target exponents on B-H is exactly |E(B-H)|, so no crossing edge can supply an outside variable. The remaining choices on B-H have the specified acyclic outdegrees and are unique. The coefficient is therefore the core coefficient times a sign.

This proves (2) in either case, and no bound on batch size is needed. In particular arbitrary strict unicyclic graphs, fans and non-Gallai mixed-degree patches are covered when they meet the ordinary admissibility condition. An odd cycle with no strict surplus is NOT automatically eligible.

## 3. Examples and consequences

* Singleton, t_i=0: p=1, a_i=w(i); (4) is exactly the earlier signed singleton transfer. If d_K(i)<k-1 then the strict list-size inequality forces w(i)=0, as in the earlier freezing lemma.
* Active clique: order the vertices arbitrarily. If all d_K=k-1, every a_i that survives forces its exterior list tight. The earlier equal-palette conclusion for a clique remains valid; (3) supplies an exact weight transfer without assuming uniform weights in advance.
* Even cycle: choose t_i=1 at every site. The all-ones coefficient is 2 and A_ij=(-1)^(i-j) for i!=j, A_ii=2. Hence if b=sum_j(-1)^j w(j), then a_i=(w(i)+(-1)^i b)/2. Every nonzero a_i forces rainbow exterior neighbours. If w is constant, b=0 and each a_i=w(i)/2. Any strict list surplus at a site forces its a_i to vanish. This is a simultaneous transfer through the entire even cycle, not a sequence of illegal singleton deletions.
* A strict connected batch can have some zero a_i, including a site with a surplus list. No claim is made that every boundary neighbour becomes frozen or that every deleted vertex pays a charge.

If an all-colourings invariant on a nonempty proper residual J=G-S forces two vertices y,z to have unequal colours, and they can be identified by paths interior to S on BOTH original planar pages, the existing late terminal-pair reduction applies. Likewise (4) permits the existing anchored star-augmentation and independent-subset tests. This requires the actual geometric accessibility, not merely membership in the batch's boundary.

## 4. Simultaneous histories and domain of validity

For a fixed sequence of eligible ordinary batches the transfer is a rational linear map on weights, with the stated constant update at each step. Different initial invariants on the SAME residual, or invariants separately transferred to the SAME residual with all-colourings quantifiers, can be stacked as coordinates and transported using identical coefficient matrices. A single independent subset in a legal anchored augmentation must then satisfy every coordinate. Different coefficient choices or batch orders may produce different valid invariants; order independence of the resulting weights is NOT asserted.

A common domain exists whenever two starting seed sets S_1,S_2 have the same ordinary canonical closure. In particular, if S_1 is contained in the closure of S_2 and conversely, monotonicity of Agent 4's canonical deletion rule implies the closures coincide. The monotonicity argument is that any surviving part of an originally eligible batch can still be removed after enlarging the deleted set: a component separated by a previously deleted member gains a strict vertex at a contact to that member, and a component left intact retains its original certificate. Consequently either seed history can reach the common residual. If both starting invariants were all-colourings invariants, they both hold there after transfer. Merely intersecting closures need NOT meet this mutual-containment hypothesis.

Adjacent low centres v,w furnish a useful caution: their hole invariants can both be transferred to G-{v,w} by one active singleton, but the resulting weights are opposite, namely 1_N(v)-1_N(w) and its negative on the residual, both with C'=0. Thus two seeds do not automatically give rank two or two independent charges.

**Restricted colouring families.** The proof in section 1 uses every proper list-colouring of B above each fixed admissible exterior. For a restricted nonempty family A, the same proof works on the projected family if A is fibre-saturated over the exterior (every proper extension of every psi in the projection belongs to A). More generally one needs an explicit vanishing proof on the relevant list grids. Four-colour stability alone has not been shown to imply fibre saturation for a general batch. Nor is four-colour stability of the projected family automatic. Hence for odd-rim invariants valid only on extendable exterior colourings, keep the earlier proved active-singleton rule unless additional hypotheses give the necessary lifting and saturation. The general batch theorem is unconditional for all-colourings invariants such as low-hole and qualifying even-rim invariants, NOT for arbitrary restricted odd-rim families.

## 5. Exact checker and replay

[check_batch_transfer.js](check_batch_transfer.js), committed at 94cd55e, uses BigInt throughout. For each labelled list grid with sizes >=t_i+1, it enumerates all proper list-colourings. It constructs the rational span D of the differences of colour-class incidence vectors of any two such colourings. Every invariant weight is orthogonal to D. Instead of sampling weights, it checks that each vector required by (3) at a surplus site lies in D, and that the vector expressing (4) for each colour also lies in D. The integer elimination normalises by gcd; no floating-point rank tests.

    patch           grids    grids with nontrivial invariants   total nullity
    C4              14641    2706                              3114
    diamond          6655    1752                              2506
    strict C5         448     306                               645
    strict clique     825     302                               422
    strict tree      3375    2044                              2760
    total           25944    7110                              9447

All passed when the checker was executed before its commit. These are finite algebraic controls, not biplanarity certificates or a universal configuration census.

The previous [check_signed_transfer.py](check_signed_transfer.py) was independently replayed locally on 9 December: 4,080 wave patterns; 1,126 ordered-deficit coefficient targets; 2,562 binary support patterns, all passed. The new checker also expands the odd-cycle polynomial for the analytic lemma below and verifies 1,247 unit witnesses across all 283 labelled all-odd-gap supports of odd lengths 5,7,9,11. No hosted computation.

## 6. Odd-rim matching: an all-order unit witness

Retain the precise hypotheses of section 5 of [signed transfer and odd-rim contacts](SIGNED_TRANSFER_AND_ODD_RIM_CONTACTS.md). Two disjoint qualifying odd wheels have distinct separated low centres and degree-12 induced rims. If t>=3 cross edges, the earlier theorem forces a matching and all cyclic gaps between marked contact sites odd on both rims. Fix the target rim of odd length b>=5, mark set M. Use the earlier odd-characteristic conservation and fixed-exterior list argument, so the target wheel polynomial times sum_{i in M} X_i-c vanishes on its list grid. The hub exponent b-1 leaves, up to sign,

    P_b(X) * (sum_all X_i) * (sum_{i in M} X_i),

where P_b=prod_i(X_i-X_(i+1)). The allowed rim exponent caps are 1+1_M(i).

Choose three consecutive marks x,y,z in cyclic order, and put d=z+1 (cyclically). Choose the triple so d!=x: if there are >=5 marks this is automatic, while for exactly three at least one odd gap is >=3 because b>=5. The other two gaps x->y and y->z are odd; d is outside the triple. Choose the target exponent vector

    alpha=ones+e_x+e_y+e_z-e_d.

It has total b+2 and lies within the caps, whether or not d is marked. Write B_b=P_b*sum_all X_i. The coefficient of X^alpha in B_b*sum_M X_i is the sum of the coefficients [X^(alpha-e_h)]B_b over h in M.

* For h=x or h=z, the two remaining sinks are consecutive marks with odd separating forward arc. The deficit d is outside that arc. By the earlier two-sink formula (equation (4) in SIGNED_TRANSFER_AND_ODD_RIM_CONTACTS.md), the coefficient is zero.
* For h=y, the sinks x,z have an even forward gap (sum of two odd gaps). The cyclic order is z,d,x, and the distance d->x is even since b is odd and x->y, y->z and z->d all odd. The same two-sink formula gives +1.
* For h=d, if marked, the exponent at d is negative and the coefficient is zero.
* For every other h in M, both deficits d,h lie in the open arc z->x (there are no marked sites between x,y or between y,z). Expand the one linear factor in B_b. Supplying a sink leaves two sinks and two sources d,h, with both sources on a single open arc between remaining sinks. Supplying any other nondeficit site leaves three sinks and three sources, again with d,h on one open sink-to-sink arc. Neither can occur in P_b: in any endpoint-choice orientation on a cycle, the exponent-two sinks and exponent-zero sources must alternate cyclically. Supplying a deficit gives a negative exponent. Thus every term is zero.

The full coefficient is exactly +1, in any characteristic. With the hub exponent b-1 it is an admissible top-degree coefficient of the vanishing polynomial (the constant term contributes lower degree), contradicting the coefficient principle. Therefore t>=3 is impossible. This is a hand proof for arbitrary odd rim lengths >=5 under the preceding matching/parity hypotheses; no enumeration bound on b is used.

Agent 2's concurrent all-parity theorem already excludes t=2 by its exact two-terminal cycle argument and covers other parity/attachment cases. The present hand proof removes the need for the finite coefficient check specifically in the odd--odd matching case; it does NOT replace that check in all of Agent 2's theorem.

## 7. Remaining global obligation

The new transfer retains actual criticality information through the complete ordinary canonical batch closure, wherever its starting invariant holds for all proper residual colourings. Nonzero transfer rows can force rainbow terminal sets far from the initial seed. The theorem still does not guarantee geometric access to two such terminals, that arbitrary interacting closures admit a common residual domain, or that the dimension of the surviving invariant space pays for the number of seeds. The exact degree identity |L|=24+2D+Q would contradict a valid overlap-safe four-unit cost per low seed against 4Q+5D, since 4|L|-(4Q+5D)=96+3D>0. No such global inequality is proved here. The established interval remains 9<=chi_2<=12.
