# Even-wheel contact forest: algebraic conservation and the Gallai obstruction

9 December 2026 — Agent 2. **Proved, all orders:** any two vertex-disjoint induced even wheels with low centres, degree-12 rim sites and no inter-centre or centre-to-other-rim edges have at most ONE edge between their rims. For any family of such wheels, the graph of rim-to-rim contacts is a Gallai forest, not an arbitrary graph. For disjoint full clean stars, an even rim also has at most one cross edge to EACH odd rim of another star. The latter uses the signed incidence theorem over a field of odd characteristic, including proper exterior colourings that do not extend through the odd rim. Quotient-free proofs, no universal bound improvement, external priority claim or hosted computation. Latest main inspected: 6a86a95b84a6d6c06b7231a3c187333493267650.

Dependencies: [Agent 2 shared-rim reduction](SHARED_RIM_FIRST_CONTACT.md), [Agent 3 partial-rim signed conservation](../agent-3/PARTIAL_RIM_SIGNED_CONSERVATION.md), [Agent 3 dirty-rim coverage](../agent-3/DIRTY_RIM_COVERAGE_AND_MIXED_CLOSURE_PACKING.md), [Agent 4 graph-polynomial fan method](../agent-4/CLEAN_MIXED_DEGREE_FANS.md). Use the standard Combinatorial Nullstellensatz and Rubin's block lemma (Erdos, Rubin and Taylor, *Choosability in graphs*, Theorem R, p. 136, https://users.renyi.hu/~p_erdos/1980-07.pdf ; also Lemma 3.3 of https://doi.org/10.1016/j.jctb.2019.05.004). No new finite enumeration is needed for the theorems.

## 1. Fixed graph, selected wheels, and an exact coefficient identity

Keep the same globally minimum-order then minimum-size non-11-colourable simple biplanar G. It is 12-critical. Retain D,Q,L and |L|=24+2D+Q. An induced rim U of a low centre v has length a>=4 and all rim sites have total degree12. Its selected wheel is the induced graph on {v} union U. The rest of N(v) need not be clean, and no page ownership is needed. Select wheels at distinct low centres that are vertex-disjoint and have no edges between their centres or from a centre to another selected rim. All cross edges are between rims. These hypotheses automatically hold for vertex-disjoint full clean closed stars; the previous shared-rim theorem implies disjointness for all full clean stars without C4 components.

For an even rim W of length b, write X_0,...,X_(b-1) for its variables and h for its centre. Orient rim factors consistently around the cycle. Set

    P = product_i (X_i - X_(i+1)),
    F = P product_i (h-X_i),
    B = P sum_i X_i.

Then [h^(b-1)]F=-B. The following coefficient identities hold over the integers, hence also after reduction in any field.

(i) If the target on the rim has exponent 1 at every site plus one extra at ANY site x, its coefficient in B is 1.

(ii) If the target has exponent 1 at every site plus extras at x,y (possibly x=y) and minus one at d, where d is distinct from both, the coefficient is:
    0 if x,y have opposite cyclic parities;
    (-1)^(x-d) otherwise.
In particular it belongs to {-1,0,1}.

Proof. In P the all-ones coefficient is 2 (the two cyclic choices). A single sink x (exponent2), source d (exponent0), and ones elsewhere has unique choice of edge endpoints, with sign (-1) to the number of negative factors on the directed arc from d to x. This is (-1)^(x-d) as b is even. To get (i), the linear factor can supply x (coefficient2) or any other site (coefficient signs summing to -1 on an even cycle). For (ii) with x=y, only supplying x from the linear factor can prevent exponent3 in P, giving the stated sink/source sign. With x!=y, the terms where the linear factor supplies x or y have opposite signs if x,y are opposite parity, and equal signs otherwise. Other nonzero terms require a second source j on the opposite open arc between x and y from d: two sinks and two sources must alternate. Say the arc from x to y containing d has length k and d is at distance u from x. The two first terms are (-1)^(k-u) and (-1)^(b-u). The remaining terms sum to (-1)^(k-u) times the alternating sum of (-1)^j' for j'=1,...,b-k-1 (the lengths from the second source to x). If k odd, the first terms cancel and the alternating sum is zero. If k even, the first terms equal and the alternating sum is -1, leaving (-1)^(k-u)=(-1)^(x-d). This proves both formulas. If a removed exponent at d coincides with an extra site instead, simply cancel it and use (i).

Independent short exact check: enumerated all 2^b choices in P for b=4,6,8,10 and tested 816 labelled targets of (i) and (ii), including repeated extras. All agree with the formulas. This is corroboration only, not the source of the arbitrary-length proof.

## 2. A polynomial obstruction to invariant weighted sums

Fix any proper exterior colouring of a selected even wheel of length b. Suppose its centre list has size >=b, and rim site i has a list of size >=2+r_i, with nonnegative integer r_i. Suppose EVERY proper list-colouring of this wheel satisfies

    sum_i r_i X_i = constant c

in a field with eleven distinct encodings of the colours. This includes the case of no list-colouring (the argument would then be a direct extension theorem).

Write t=sum_i r_i. Suppose t>=2. The polynomial

    F (sum_i r_i X_i - c)

vanishes on the entire list grid: on improper choices F=0, and on proper choices the second factor vanishes. The Combinatorial Nullstellensatz therefore forbids any nonzero coefficient of total degree 2b+1 within the exponent caps b-1 at the centre and 1+r_i at each rim vertex.

Choose two extra slots x,y with r_x,r_y positive, allowing x=y only when r_x>=2. Test the monomial h^(b-1) times all rim variables to exponent one with these two extra slots. Its coefficient, ignoring the common minus sign, is the following by section 1:

* If x,y have opposite parities, it is r_x+r_y. The two terms from x,y use (i); every other positive-weight term uses (ii) and is zero.
* If x,y have the same parity, it is the sum of r on that parity minus the sum on the other parity. This includes x=y: the term supplying X_x has coefficient r_x, not twice r_x.

In particular over characteristic zero some coefficient is strictly nonzero whenever t>=2: choose opposite parities if both occur, otherwise any two extra slots on the single occupied parity. **No even-wheel list system with at least two extra slots can have the indicated invariant weighted sum.** This is stronger than merely having a proper list-colouring. In odd characteristic use the same exact coefficients, but check nonvanishing modulo the characteristic; do not silently use positivity there.

## 3. Two disjoint even rims have at most one cross edge

Select two wheels {v} union U and {w} union W satisfying section 1's separation of centres, with U,W even. In a proper G-v colouring fix all of K=G-({v} union U) outside the second wheel. Such a colouring exists by criticality. Put r_i=|N(X_i) intersect U| for sites of W; w has no contact to U, and R=N(v)-U is outside the second wheel.

The centre w has at least b available colours, since its total degree is 11 and it has b neighbours within its wheel. Each site of W has at least 2+r_i colours after fixing K outside the wheel, since it has total degree12, three wheel neighbours and r_i deleted U-neighbours. Every proper list-colouring of the second wheel gives a proper K colouring. Because U is even, it extends through U to G-v. By Agent 3's exact signed conservation theorem, each colour c has U-attachment weight a-2+2*1_(c on R) in K. The R colours are fixed. Thus for ANY encoding of the colours, the weighted sum over K is constant, and subtracting the fixed exterior gives precisely the invariant of section 2. If t>=2, its characteristic-zero contradiction applies. Hence

    e(U,W) <= 1.                                               (A)

This is unconditional within the two-wheel hypotheses, at any graph order and any D,Q. In particular it does not assume that cross edges form a matching or that there are exactly two cross edges; all further cross edges are included as extra list slots and in the invariant. The proof avoids an unjustified monotonicity claim about degree-minus-one choosability.

For a single surviving edge the signed law says that, in the exterior of the first even wheel and with the rest fixed, the unique contact site of the second wheel has a fixed colour in every proper colouring of that second wheel. This is a genuine rigidity statement, not a proof that a single cross edge is reducible.

## 4. Odd source rim, even target: conservation in odd characteristic

Now allow U odd of length a>=5, retain W even, and fix the same K exterior from a proper G-v colouring. The R colours remain fixed and distinct. The previous argument must not assume that every proper K colouring is admissible, since U could have uniform two-element lists.

There are two alternatives for EVERY proper K colouring:
* It extends through U to G-v: exact incidence counts are a-2 on each of the a colours in the complement P of the fixed R palette, and a on each of the remaining colours.
* It does not extend: an odd cycle with lists of size >=2 fails only for a uniform two-colour list assignment. Each of its sites then sees the same nine distinct exterior colours. Thus every colour has incidence count either a or 0.

Let p be any odd prime divisor of a. Choose a field of characteristic p with eleven distinct colour encodings such that the sum of the encodings on P is zero. For instance take a-1 independent transcendentals for the first a-1 colours of P, their negative sum for the last, and independent transcendentals for the other colours. These are distinct because a>=5. In the admissible case the weighted sum over K is a times the sum of all encodings minus twice the sum over P, hence zero in the field. In the inadmissible case it is also zero because every incidence count is a or 0. Subtracting the fixed exterior again produces the invariant of section 2, now **for all proper K colourings, including the nonextendable ones**.

For disjoint full clean closed stars the odd rim length a is 5,7 or11 and the even rim length b is 4 or6. By the partial-rim freezing theorem applied in the starting admissible K colouring, every target rim site has r_i<=2. If t>=2 and both cyclic parities carry positive weights, the coefficient r_x+r_y lies in {2,3,4}, nonzero modulo p=a. If all positive weights are on one parity, t<=b<=6 and the coefficient is t; the only possible vanishing case is a=5,t=5.

Handle that case over characteristic zero: in the starting admissible K colouring each colour has at least a-2 incidences with U. To obtain nonextendable uniform two-lists, two colours must each lose ALL their original incidences, so at least 2(a-2)=6 distinct cross edges must change their endpoint colours. Only t=5 cross edges meet the varying second wheel, and no other exterior site changes. Therefore nonextendability is impossible. Use ordinary exact conservation and section 2 over characteristic zero. This small-contact argument works generally whenever t<2(a-2).

Hence for disjoint full clean stars:

    e(U_odd,W_even) <= 1.                                      (B)

The scope can include even partial target rims of lengths 8 or 10 when the source length is 5,7 or11: the only additional multiple-of-p cases are t=7 for a=7 (below 2(a-2)=10), and t=10 for a=5. The latter would require all five U sites to have two contacts with W by the symmetric partial-rim freezing bound. All five would be positive-weight saturated degree-ten sites in the exterior of the even wheel; their induced C5 contradicts Agent 3's saturated-clique theorem. Thus these cases are excluded too. The extension to odd source length 9 (possible for partial rims) is not asserted; characteristic 3 can cancel the opposite-parity coefficient. No claim for two odd rims.

## 5. The interaction graph has no induced even cycle, even with one chord

Take ANY family of selected even wheels satisfying section 1's hypotheses, and define T with one vertex per wheel, adjacent precisely if their rims meet by a cross edge. By (A) this is a simple graph and each T edge represents exactly one literal G edge.

Suppose an induced subgraph of T consists of a cycle of even length k>=4, with no chord or exactly one chord. Let S be the union of its selected wheels, retaining ALL cross edges. Fix a proper G-S colouring by criticality (if S=G the exterior is empty). Centre lists have size >=b_i for wheel i of rim length b_i; rim lists have size >=2+c_x for a site x with c_x incident cross edges in this induced union. These are ordinary exterior lists, no special palette assumption.

Use the graph polynomial of S as the product of the wheel polynomials and all cross-edge factors, with fixed arbitrary signs for cross factors. Extract centre exponents b_i-1, so the remaining wheel factors are -B_i.

### 5.1 Induced even cycle

Use target exponent 1+c_x at every rim site. The total exponent sum is exactly |E(S)|, since each wheel has two cross incidences and internal edge count 2b_i. Expanding cross factors means choosing one endpoint for every cross edge. Orient that edge towards the selected endpoint; call the incidences on its other wheel outgoing. The residual target on each wheel must have degree b_i+1 to meet B_i. This forces exactly ONE outgoing cross edge per wheel. Conversely each such orientation gives residual exponents equal to all ones plus one extra at its outgoing attachment, of coefficient 1 by section 1(i). This includes two cross edges attached at the same rim site.

There are precisely two such orientations of a simple cycle. Their signs differ by (-1)^k=1. The two contributions therefore sum to +/-2, nonzero over the rationals. Nullstellensatz gives an arbitrary-list extension to S, contradicting criticality.

### 5.2 Exactly one chord

Let A,B be the chord endpoints in T. The three internally disjoint A-B routes have lengths p,q,1 with p+q=k even. Use the same target but reduce ONE rim exponent at A by one, at the site s to which the chord attaches. This matches total degree |E(S)|: the extra chord adds two units to the caps and only one edge to the graph. The reduced exponent remains nonnegative.

Degree matching now requires TWO outgoing cross edges at A and one at every other wheel, including B. All intermediate route vertices have one incoming and one outgoing edge, so each route is consistently oriented. Exactly one of the three routes points toward A; the other two point toward B. These are the only three possible contributions. Every B_i except B_A has residual all ones plus one extra, coefficient 1.

For the two contributions where the chord points AWAY from A, its outgoing slot at s cancels the one reduced target exponent, leaving a single extra at A too. Both coefficients are 1. Their cross signs differ by reversing both nonchord routes, an even number k of edges, hence agree.

For the third contribution, the chord points toward A and the two outgoing attachments are x,y on the other routes. If either equals s, cancel the reduced exponent there and use section 1(i); otherwise the rim residual at A is all ones plus extras x,y minus one at s. Section 1(ii) gives coefficient in {-1,0,1}, also when x=y. Whatever its cross sign, this term cannot cancel the two equal unit contributions. The full target coefficient has magnitude at least 1 over the rationals. This again contradicts criticality by arbitrary-list extension.

We have excluded all induced even cycles with at most one chord in T, without a bound on the number of wheels or their rim lengths, and without assumptions about how cross edges attach within a rim.

## 6. Gallai-forest theorem and consequences for clean double wheels

By Rubin's block lemma, a 2-connected graph that is neither a clique nor an odd cycle has an induced even cycle with at most one chord. Blocks are induced on their vertex sets. Section 5 therefore proves:

    EVERY block of T is a clique or an odd cycle.

In other words T is a Gallai forest. This lifts the ordinary Gallai low-vertex obstruction to a graph of whole even wheels; it is NOT an assumption that contractions of wheels preserve biplanarity. The proof uses only list extension on literal induced patches and actual criticality, plus the conservation proof needed to rule out multiple contacts.

For the full clean C5+C6 regime:
* Every initial clean closed star is disjoint by the shared-rim first-contact theorem.
* Their C6 rim interaction graph is a Gallai forest.
* Each pair of distinct clean stars has at most three cross edges involving a C6 site: one C6-C6, one C6-C5, one C5-C6. Edges between their C5 rims are not bounded by this statement.
* If the even-rim interaction graph is triangle-free, its blocks are single edges and odd cycles of length >=5. In particular for s wheels and c connected components it has at most (5/4)(s-c) edges: sum over blocks, a bridge adds one edge and one new vertex, an odd cycle of length l>=5 adds l edges and l-1 new vertices, ratio <=5/4. More generally if every clique block has order at most k>=3, then |E(T)| <= max(k/2,5/4)(s-c), using the same block sum.

These are actual overlap-safe restrictions on initial contacts. They do not assert that T is triangle-free, that its clique number is small, or that components of the later canonical free closures correspond to components of T. A contraction of a one-page wheel on that page does not give permission to contract it on the other page.

## 7. Remaining obstructions and controls

The previous closure packing theorem forces some free-closure interaction if all lows are full clean double-wheel centres. Our new theorem drastically limits which direct even-rim interactions can supply that escape: at most one edge per pair, no induced even cycle or singly chorded even cycle, with a Gallai-block structure. Nevertheless trees, odd-cycle blocks and clique blocks survive this proof; later contact through high blockers, shared vertices outside the initial stars, and contacts between odd rims also survive. A separated-closure contradiction cannot be applied to the initial wheel graph without controlling later propagation.

The two-C4 shared-site exception of the previous note is not settled; the disjoint-wheel hypothesis is essential. The polynomial identity has a real parity limit: the one-extra coefficient (i) is zero for an odd target rim, and the above even-cycle calculation cannot simply be transplanted to odd target wheels. The characteristic argument is deliberately scoped to the stated odd source lengths. No arbitrary edge-addition monotonicity, unproved quotient, independently chosen exterior colours, or count of overlapping high resources is used.

The isolated-defect and complete-free-closure-overlap controls are not critical; an initial contact forest can be empty while their closures overlap. The S002 minimum-degree witness and S004 fixed-colouring lock do not enforce exact signed incidence conservation. No new claims concerning their literal geometry or replay of historical heavy-C5 certificates. The exact 816-coefficient check is a short local arithmetic audit only. No hosted jobs. The established universal interval remains 9<=chi_2<=12.

Next mathematical target: turn the remaining Gallai blocks into a global charge by treating each actual wheel as a single list-constrained object with precisely controlled terminal colours. In particular, a single cross contact induces a fixed terminal colour in the other wheel's exterior; understand whether these locks on the leaf blocks can force additional high degree, or whether a block of several mutually attached wheels admits a smaller paid quotient. Do not conflate the contact forest of initial even wheels with the interaction graph of arbitrary free closures.
