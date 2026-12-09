# Signed deletion transfer, legal exterior augmentation, and odd-rim contact parity

9 December 2026 — Agent 3. **Proved:** exact signed conservation transfer through successive singleton deletions, preserving four-colour stability; a general cycle-wave obstruction and a new cross-star first-contact restriction; legal geometric tests on the transferred invariant at later stages of a free closure; and an odd–odd rim contact parity theorem. No universal improvement to 9 <= chi_2 <= 12. All arguments concern the same minimum-order, then minimum-size hypothetical 12-critical biplanar graph. No new hosted jobs or external priority claim.

Initial main 7ee44c020f1c5b3c49e06d53bd8710d7f42b5d9e. Before recording, inspected concurrent Agent 2's EVEN_WHEEL_CONTACT_FOREST (indexed at 7f2c57710a6bea58cb3c685b62193571cdcd96a6) and main 24cd8664054710b9e3e55d796490f5f95bf3966d. Its much stronger even-wheel contact theorem supersedes any attempt to classify even-even contacts merely by local transfer. The genuinely new contact case pursued here is odd–odd, as well as general later closure propagation. Dependencies: [signed partial rims](PARTIAL_RIM_SIGNED_CONSERVATION.md), [closed-star rigidity](CLOSED_STAR_EXTERIOR_RIGIDITY.md), [dirty-rim separation](DIRTY_RIM_COVERAGE_AND_MIXED_CLOSURE_PACKING.md), [Agent 2 even-wheel forest](../agent-2/EVEN_WHEEL_CONTACT_FOREST.md), [Agent 4 batch closure](../agent-4/BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION.md).

## 1. The exact transfer operation

Let K be an induced residual graph and let A be a nonempty family of its proper eleven-colourings, closed under every proper recolouring using at most four colour labels (the old and new labels of all changed sites are included). Suppose integer weights w satisfy

    sum_{z:phi(z)=c} w(z) = C    (every c, every phi in A).       (1)

The same proof works for a vector of weights and constants. No assumption of nonnegativity. Two initial choices are available:

* K=G-v for any low v, w=1_{N(v)}, C=1; ALL proper eleven-colourings are admissible.
* K=G-({v} union U) for a qualifying induced rim U, w(z)=r_U(z)-2*1_{N(v)-U}(z), C=|U|-2. If U is even, ALL proper colourings are admissible. If odd, the extendable colourings are nonempty and four-colour-stable by the earlier partial-rim proof.

Every nonzero-weight vertex must see every other colour (a proper single recolouring would change (1)), hence has residual degree at least ten. Call x active if w(x)=a != 0 and d_K(x)=10. In every admissible colouring its ten neighbours are rainbow; x has precisely their missing colour.

**Transfer lemma.** Delete any active x and take the family A' of restrictions of A to K'=K-x. Then

    w'(z)=w(z)-a*1_{z adjacent to x},    C'=C-a.                 (2)

The family A' remains nonempty and four-colour-stable. If A consisted of all proper colourings, so does A'.

Proof: the ten neighbours have each colour exactly once except phi(x). Thus 1_{phi(x)=c}=1-sum_{z in N_K(x)}1_{phi(z)=c}; substituting in (1) proves (2). For stability, lift a recolouring of K' with label set T (size at most four) from its old admissible extension. If x's old colour is outside T keep it. Otherwise precisely |T|-1 of its neighbours had labels in T and those same sites still do, so some label in T remains available for x. The lifted recolouring uses no new labels and belongs to A. For the all-colourings assertion every proper K-x colouring extends at x because d_K(x)=10, so every colouring is a restriction. QED.

In the all-colourings case we may additionally delete any zero-weight site of degree <=10, without changing the other weights or C (all residual colourings extend). In the merely four-colour-stable case this last assertion about stability is NOT automatic, so all the wave proofs below delete only active vertices.

A nonzero weight at degree <=9 is a contradiction. Every neighbour of an active vertex is frozen, since otherwise a proper single recolouring destroys the neighbour-rainbow property. In particular no active vertex may meet a site of degree <=9. If a neighbour also has degree ten it is frozen and the two sites form an isolated bichromatic edge; exchanging its colours forces identical weights, even when one was initially zero. The active degree-ten induced graph is a disjoint union of cliques: for an induced active P3 (a,b,c), the three labels are distinct because b's neighbours are rainbow; recolour both endpoints to b's old label and b to a's old label. Each new colour is available outside the path by saturation, so this is proper and removes the nonzero weight of c from its old label, contrary to (1). These tests apply at EVERY intermediate residual state by (2).

Consequently a free seed may generate new rainbow restrictions much later in a deletion sequence, not just on its original neighbours. This is an exact algebraic certificate for singleton propagation; it is not an assertion that the seed was paid, or that an arbitrary non-Gallai batch has a scalar transfer rule.

## 2. Legal geometric reductions after transfer

For this section the invariant must hold in ALL proper colourings of K=G-S, where S is nonempty. This is true for the initial G-v or the partial even-rim exterior and every subsequent permitted singleton deletion. Merely preserving four-colour stability does not suffice.

**Late terminal-pair test.** If x is active, its ten neighbours must have distinct colours in every proper colouring of K-x: every such colouring extends to K. Suppose two distinct nonadjacent sites y,z among them can be joined on EACH original planar page by a path with interior in S union {x}. Independently contract the paths on the pages, delete the other removed sites, and suppress duplicates. The resulting planar page graphs give a biplanar graph on the residual vertices with y,z identified. It has smaller order than G and is eleven-colourable by global minimality. Lifting its colouring gives a proper colouring of K-x with y,z equal, impossible. There is no need for y,z to be neighbours of the original low seed or to pay that seed directly. The same argument applies to any forced-unequal pair in a residual all-colourings family.

**Active-clique equal-palette test.** If Q is a clique of active sites, all have degree ten and see the ten other labels. Every colouring of K-Q extends across Q by greedy list colouring (each site has at least |Q| available labels before colouring Q). In every such colouring, all the sets N_K(x)-Q for x in Q have the SAME rainbow palette, the complement of the labels on Q. Thus for x,y in Q, each site of (N_K(x)-Q) minus (N_K(y)-Q) must share a label with exactly one site of the reverse difference. When both differences have size one the two sites are forced equal. This supplies geometric EDGE ADDITION tests as well as contraction tests.

**Anchored star augmentation.** For a residual vertex t, call another residual vertex u accessible from t when adjacent in K or when a path in at least one of the two original pages joins them with all interior sites in S. All accessible vertices can SIMULTANEOUSLY be made adjacent to t in a biplanar supergraph of K: on each page independently contract into t each component of that page induced on S which has a neighbour at t, then delete all remaining S vertices and suppress duplicate edges (including across the two pages). The residual edges of K survive, and every required added edge is incident to t. The smaller supergraph is eleven-colourable. This implies:

* If an equal-palette constraint demands a same-coloured counterpart of t in a specified set B, at least one site in B must be inaccessible from t. If all are accessible the augmentation yields an actual contradiction, not a hypothetical payment.
* For the all-colourings invariant (1), C-w(t) must be the sum of weights on SOME independent subset of the inaccessible vertices other than t. For multiple signed invariants it is the same independent subset for all coordinates. This follows by taking the colour class of t in a colouring of the anchored augmentation. In particular the sum of positive inaccessible weights bounds C-w(t) above, and the sum of negative ones bounds it below.

These are exact, overlap-safe necessary tests for each actual prefix of a free closure, including prefixes containing multiple low seeds. There is no assumption of common rotation of the pages. They do not prove that every possible propagated closure produces an accessible forced pair or an impossible subset-sum.

## 3. Uniform cycle wave lemma

Let K carry (1), with the four-colour stability of section 1. Consider an induced cycle of length n>=4. Some of its sites are marked. Each unmarked site has residual degree eleven and the same weight b; each marked site has residual degree ten and the same nonzero weight c. Assume also b-c != 0.

**Wave lemma.** At most one marked site is possible. If there is one marked site and b-c != c, the cycle must have odd length.

Proof: delete an active marked site and propagate along an unmarked arc. Each next unmarked site loses one neighbour and acquires weight b minus the predecessor's current weight. Because the cycle is induced, this alternates c,b-c,c,b-c,..., all nonzero, and every such site becomes active at degree ten. Stop before reaching another marked site. If the two adjacent active weights differ we already contradict section 1. Otherwise delete the predecessor: the marked site is now degree nine, weight zero, and cannot have an active neighbour.

If there are exactly two marked sites A,B, start at A and use one arc to reduce B to degree nine as above (if adjacent, deletion of A does this immediately; choose this arc first). The other arc has at least one unmarked site and its first site becomes active on deleting A. Propagate it toward B, until an active neighbour of degree-nine B is obtained, contradiction. If there are >=3 marked sites, choose three cyclically consecutive marked sites A,B,C with A and C nonadjacent. Such a choice exists for a cycle of length >=4: for three marks choose the closing gap with length >=2; for >=4 marks another mark lies on the closing arc. Delete and propagate from A toward B, turning B into a degree-nine site. C is not affected by these deletions (induced cycle), and remains active. Propagate from C along the other arc toward B, contradiction. The argument uses the fact that each active deletion is legitimate for the invariant, not that all outside neighbours of the cycle are frozen.

If there is just one marked site, deleting it creates two fronts of weight b-c. Propagating one front around the unmarked path until adjacent to the other forces the final two weights to agree. When n is even these two weights are c and b-c, impossible if distinct. QED.

A useful corollary: if x is active of weight a and touches an induced cycle all of whose vertices have degree eleven and constant weight b, deleting x gives marked weight b-a and unmarked weight b. If a and b-a are nonzero, x can have at most one contact to that cycle, and a contact to an even cycle requires b=2a. This is a general later-closure obstruction not restricted to low stars or actual page wheels.

## 4. Saturated contact between selected rims

Choose two distinct low centres v,w and qualifying induced rims U in N(v), V in N(w). Require the selected wheels disjoint, v and w nonadjacent, and no centre-to-other-selected-rim edge. (Vertex-disjoint full clean stars satisfy these conditions.) U may be odd or even. In the partial-rim exterior K=G-({v} union U), all sites of V have weight r(z)=|N(z) intersect U| and residual degree 12-r(z); w has weight zero and residual degree eleven. Nonzero sites freeze, so r<=2.

Suppose some x in V has r(x)=2. It is active of weight two. Delete x, so w becomes active of degree ten and weight -2. Every other r=2 site of V is impossible: if adjacent to x it now has degree nine, otherwise degree ten and weight two, in either case violating the active-neighbour rule at w. Also either of the two neighbours of x on V cannot have r=1: after deletion of x it would be active of weight -1 adjacent to w of weight -2. Thus both rim neighbours have r=0.

Delete w by (2). The induced path V-x now has endpoints of degree ten and weight zero (originally r=0, lost x,w, transferred -2+2). Each interior site has degree 11-r and weight 2+r. If any interior site has r=1, choose one nearest a path endpoint. Propagate through the intervening unmarked sites toward that endpoint, alternating active weights 3,-1. This yields an active neighbour of the zero-weight degree-ten endpoint, impossible. Hence:

    If one site of V has two contacts to U,
    every other site of V has zero contacts to U.                (3)

The entire argument used only four-colour stability, so it holds even for an odd source rim and for partial wheels whose remaining neighbourhoods are dirty.

For vertex-disjoint full clean stars, apply the same argument with the full closed-star weight r=|N(z) intersect N(v)| and C=9. After deleting x,w, a second rim of w (if any) is an induced cycle with unmarked degree eleven/weight two, marked degree ten/weight three (r=1). No other r=2 is possible by the active-neighbour rule at w. Section 3 implies that at most one other contact is possible on that rim, and only if it is odd. In particular a double-contact vertex on an odd rim of a clean star leaves no contacts at all on its even opposite rim. For full clean stars whose cross-edge graph has any degree-two site, there are at most THREE cross edges in total, and at most two if the degree-two site's rim is odd. This generalises to any qualifying second induced rim of w outside N[v] when it is anticomplete to V. It is not a replacement for Agent 2's stronger even-even/odd-even contact bound; it gives a separate constraint on saturated propagation and on the surviving odd-odd regime.

## 5. Odd–odd rim contacts: matching and cyclic parity

Retain the disjoint selected-wheel hypotheses of section 4, and assume both U,V odd (lengths a,b>=5). Write t=e(U,V). If t>=3, (3) in both directions forces all cross edges to form a matching. Mark the t contact sites on each rim.

**Theorem.** If t>=3 then EVERY cyclic gap between consecutive marked sites is odd on BOTH rims. In particular t is odd. Thus for two qualifying odd rims, even contact counts >=4 are impossible, and all contacts of size >=3 obey the matching and parity restrictions. No claim that t=2 or any of the surviving odd matching patterns occurs in a critical graph.

Proof of parity uses the exact field conservation introduced by Agent 2 in EVEN_WHEEL_CONTACT_FOREST, now with a different odd-wheel coefficient. Fix the exterior of the target wheel {w} union V in K=G-({v} union U), using any proper G-v colouring. The R=N(v)-U labels are fixed and distinct, since R is disjoint from the target wheel. Let P be their complementary a-colour palette. Choose an odd prime p dividing a and eleven distinct field encodings of the colours with sum of encodings on P zero (over a rational-function field of characteristic p, use a-1 independent variables, their negative sum, and independent variables for the remaining colours). They are distinct as a>=5.

For ANY proper K colouring with this fixed exterior, if it extends through U then signed incidence gives weighted sum
    sum_z r_U(z)*phi(z) = a*sum_all_labels phi - 2*sum_P phi = 0
in the field. If it does not extend, the odd rim has identical two-element lists at every site (its lists all have size >=2); hence each colour incidence is either a or zero, and the same field sum is zero. Subtracting fixed exterior contributions gives a linear invariant sum_i r_i X_i = c0 in every proper list colouring of the target wheel, including those that do NOT extend through U. Since t>=3 and the cross edges form a matching, r_i are zero or one.

The hub h has a list of size at least b and each rim site i a list of size at least 2+r_i. Put
    P_b=prod_i (X_i-X_(i+1)),  B=P_b*sum_i X_i,
    F=P_b*prod_i(h-X_i).
Indices mod b. The polynomial F*(sum_i r_i X_i-c0) vanishes on the whole list grid, and has degree 2b+1. The coefficient of h^(b-1) times any rim monomial with every exponent one and extras at two DISTINCT marked sites x,y must therefore vanish. These exponents are within the list caps. For completeness the coefficient principle follows by restricting each variable to exponent+1 distinct values and using the product Lagrange interpolation coefficient functional (it kills smaller exponent in that variable; total degree is the sum of target exponents). Hence a nonzero target coefficient contradicts vanishing on the grid. Extracting h^(b-1) leaves -B*(sum_i r_i X_i); c0 is lower-degree.

Here is the exact coefficient of B for the vector of rim exponents one, plus at x,y, minus at d. For d=x or y it is zero: the all-ones coefficient of P_b is 0 (b odd), and the sum of signs (-1)^j, j=1,...,b-1, is zero. Otherwise name the endpoints so the cyclic order is x,d,y. Put beta=distance(d,y), gamma=distance(y,x) along the fixed directed cycle. Then the coefficient is

    (-1)^beta if gamma is even, and 0 if gamma is odd.           (4)

Indeed, in P_b a sink (exponent two) and source (exponent zero) force an orientation choice with sign (-1)^(forward distance from source to sink); an all-ones site merely continues the choice. If the sum factor supplies x or y the signs are (-1)^beta and (-1)^(beta+gamma). Other nonzero contributions supply a second source j on the open arc y to x; alternating sources and sinks force signs (-1)^(beta+distance(j,x)). No term supplies d. The resulting factor is
    (-1)^beta [1+(-1)^gamma+sum_{l=1}^{gamma-1}(-1)^l],
which equals (4). This proves the coefficient formula for all odd lengths, without numerical extrapolation.

If the cyclic gaps among marked sites have mixed parity, choose two adjacent gaps of opposite parity. Let their three consecutive marked endpoints be x,d,y. The arc x to y containing d has odd length, and its complementary arc y to x is even. In the selected coefficient, only d contributes: the other marked sites are outside the odd arc and their complementary arc is odd, so (4) gives zero; x,y themselves also contribute zero. Thus the coefficient is +/-1, nonzero in any characteristic, a contradiction. All gaps therefore have the same parity, and since their sum is b odd, they must all be odd. Reverse the roles of the rims to prove parity on U. QED.

This fills part of the exact parity gap in the even-wheel contact-forest theorem. It works at every graph order and for arbitrary Q,D, without assuming common embeddings or relying on finite-characteristic positivity. It does not give a Gallai forest for the odd-wheel contact graph: the odd wheel polynomial's one-extra coefficient is zero, so the even contact-forest proof cannot just be reused.

## 6. Exact computational controls and limits

[check_signed_transfer.py](check_signed_transfer.py) independently enumerates every labelled binary mark pattern for cycles of orders 4 through 11 and every active deletion order, testing only the rigorous degree/weight/saturation conditions. It is an abstract transfer-rule checker, not a graph-colouring or biplanarity solver. It also enumerates the two endpoint choices in every factor of P_b for odd orders 5,7,9,11 and verifies (4), then tests every binary contact support of size >=3 for unit coefficient witnesses. In total:

* 4080 wave patterns: exactly no mark, or a single mark on an odd cycle, survive for b=2,c=3.
* 1126 ordered-deficit coefficient targets: all agree with (4).
* 2562 binary contact patterns: every mixed-gap pattern has a unit nonzero coefficient witness; the all-odd-gap patterns give zero in these chosen coefficients.

The hand proofs above are independent of these finite checks. No numerical proof of global closure unavoidability. No implication that an all-odd-gap matching is actually realisable as a critical exterior. Agent 2's concurrent result on even-wheel interactions and Agent 4's matching-based residual clique programme remain complementary. The real remaining challenge is to force a late accessible terminal pair or an impossible signed independent subset sum from arbitrary interacting closure histories, including excess vertices and non-Gallai batches. The transfer lemma currently covers singletons, not arbitrary batch deletions with nonconstant internal weights. Established universal interval remains 9<=chi_2<=12.
