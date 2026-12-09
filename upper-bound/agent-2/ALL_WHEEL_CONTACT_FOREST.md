# All-parity wheel contact forest and exact two-terminal rigidity

9 December 2026 — Agent 2. **Proved:** any two disjoint qualifying induced wheels at distinct low centres have at most one rim cross edge, irrespective of parity. For ANY separated-centre family of these wheels, the simple contact graph is a Gallai forest. This removes the even-rim restriction of the preceding result. The one-extra-slot and two-terminal list lemmas, the cycle reductions, and the singly chorded even-cycle reductions are elementary all-order arguments (no polynomial computation). For three or more cross edges in the general pair theorem, there is a finite exact local coefficient proof covering all possible rim sizes 4 through 11, arbitrary graph order, and all attachment profiles. No universal bound improvement, external priority claim or hosted computation. Main inspected before writing: bde286f09d08efc02eceea4c734e4e89e7cf3b5e. The exact local checker was committed at dbe78b5a605aac5f0e7b0d0c667df0ac4b12180d.

Dependencies: [previous even-wheel theorem](EVEN_WHEEL_CONTACT_FOREST.md), [Agent 3 signed incidence](../agent-3/PARTIAL_RIM_SIGNED_CONSERVATION.md), [dirty-rim clique support](../agent-3/DIRTY_RIM_COVERAGE_AND_MIXED_CLOSURE_PACKING.md), [shared rim first contact](SHARED_RIM_FIRST_CONTACT.md). Use the standard Combinatorial Nullstellensatz for section 4 and Rubin's block lemma (the same as in the preceding note) for section 7. No quotient or planar contraction is used.

## 1. Setting

Keep one globally minimum-order then minimum-size non-11-colourable simple biplanar G, hence 12-critical. Retain D,Q,L and |L|=24+2D+Q. A qualifying wheel consists of a degree-11 centre v and an induced cycle U of length a>=4 among its neighbours, all rim sites of total degree12. The remainder of N(v) can be dirty. Necessarily 4<=a<=11. Select at most one wheel per centre. Assume selected wheels are vertex-disjoint and that their centres have no edges to another selected centre or rim. Cross edges are therefore rim-to-rim only. These assumptions hold for one rim chosen from each of any family of vertex-disjoint full clean stars, in particular all clean stars without C4 components by the preceding shared-rim theorem.

For a literal induced union of selected wheels, fix a proper eleven-colouring of its exterior by criticality. The centre of a wheel of rim length b has an available list of size at least b. A rim site with r incident cross edges within the union has available list size at least 2+r, since its total degree is 12 and it has three neighbours within its own wheel. We call each such extra unit a slot. The next two lemmas apply to arbitrary finite lists, not just exterior lists of critical graphs.

## 2. The one-extra-slot theorem for ALL rim parities

Consider a wheel with rim C_b, b>=4, centre list of size >=b, each rim list of size >=2, and at least one rim list of size >=3.

**Every such wheel is list-colourable.**

Proof. First colour the rim: an even cycle is 2-choosable, and an odd cycle with one list of size >=3 can be coloured greedily ending at that site. Suppose no proper rim colouring permits extending to the centre. Then EVERY proper rim colouring uses all colours in the centre list, hence exactly b colours, each once. In particular the centre list has size exactly b. Fix one proper rim colouring and label its colours by their sites.

A rim list cannot include any colour outside the centre palette: that colour could be used at its site alone, leaving a centre colour unused. Nor can a site list the identity colour of a nonadjacent site, since it could copy it alone, making a repeated rim colour. Thus the only possible list colours at each site are its own and its two actual neighbours'. Draw an arc x->y for each retained nonidentity neighbour label. Every site has at least one outgoing arc. No site can have two incoming arcs: the two senders are its nonadjacent rim neighbours, and the recipient reciprocates at least one of them. Exchange its colour with that reciprocal neighbour, then give the other neighbour the recipient's old colour. This is proper on the rim and noninjective, a contradiction. Therefore every indegree is at most one. The outgoing sum is at least b, so every indegree and outdegree is exactly one. This contradicts the site with a list of size >=3. QED.

The same proof establishes an exact NECESSARY classification of any uncolourable wheel with centre list >=b and all rim lists >=2:
* either the rim cannot be coloured, which occurs only for an odd rim with the identical two-colour list at every site;
* or the rim can be coloured, all rim lists have size exactly two, the centre list has size b, all rim colours belong to the centre palette, and EACH centre colour occurs in exactly two rim lists. Its support consists of adjacent rim sites. Indeed the arc permutation just proved has one incoming and one outgoing arc at every site.

Call the latter a rainbow-lock baseline. No need to assume that every proper rim colouring is connected to every other by Kempe swaps.

## 3. Exact two-terminal rigidity

Give a wheel two slots, at designated rim sites x,y (possibly the same). Its list bounds are >=2 plus the number of slots at each site, and centre list >=b. Let R be the set of ordered pairs of colours (at x,y) realised by its proper list-colourings. By section 2, both projections of R have at least two colours: deleting any one colour at either terminal consumes at most one slot, leaving one extra and hence a proper colouring. This holds also if both slots occur at one site.

**Two-terminal rigidity theorem.** If R is a bijection between two two-colour sets, then R={(a,a),(b,b)} for distinct colours a,b. In particular different terminals must be nonadjacent.

Proof. Coincident terminals give the conclusion immediately. For distinct terminals, write R={(a,c),(b,d)}, where a!=b and c!=d. Form two baseline list assignments:
    I: delete a at x, d at y;
    II: delete b at x, c at y.
Both kill every allowed terminal pair, so neither wheel is list-colourable. Their rim lists all have size >=2 and centre lists are identical. By section 2 both are baseline obstructions. They cannot both be uniform odd-rim obstructions, since they agree at every nonterminal site but differ at x and y. If one is a uniform odd-rim obstruction and the other a rainbow lock, the b-2>=3 nonterminal sites have the same two colours in their lists, violating the exact two-occurrences rule in the rainbow lock. Thus both are rainbow locks. Each uses the same centre palette, with every palette colour occurring twice. Compare the colour incidences of the two systems; all unchanged list entries cancel:
    {a,d}={b,c} as multisets.
As a!=b, this forces a=c and d=b. QED.

This proves the two-terminal identity for both odd and even rims without a polynomial coefficient. It also shows that there is a real equality-gadget barrier: in C5 with centre list {0,1,2,3,4}, rim lists in cyclic order {0,1,2}, {0,1}, {0,1,3}, {3,4}, {2,4}, the terminals 0 and 2 have exactly the two pairs (0,0),(1,1). Direct checking: if the two terminals have distinct colours, a proper rim colouring uses all five colours (or no such rim colouring exists); if equal, both common colours 0 and 1 are feasible with an unused centre colour. A bare demand for terminal inequality is not automatically satisfiable.

## 4. Exact exclusion of three or more cross edges

Take two qualifying wheels {v} union U and {w} union W with rim lengths a,b. Let r_i be the number of contacts of W site i with U, and t=sum r_i. Choose a proper G-v colouring and fix all of G outside the two wheels as coloured there. In K=G-({v} union U), W is a literal list-colouring patch with centre list >=b and rim lists >=2+r_i. Every proper colouring of that wheel gives a proper K colouring, retaining the exterior. The source remainder R_v=N(v)-U is fixed and rainbow. Agent 3's partial-rim freezing bound gives r_i<=2 for every degree12 W site, because it is outside N[v].

The signed incidence theorem says that every K colouring extending through U to G-v has U-attachment weight a-2+2*1_(colour on R_v) at each colour. If a is even, every proper K colouring extends. If a is odd and a proper K colouring does not extend, its U lists must all be the SAME two-element list; all U sites then see the same nine distinct exterior colours, so each colour has incidence either a or 0.

**Small-contact observation.** If t<2(a-2), EVERY proper K colouring obtained by varying just W extends. Starting with the actual G-v colouring, each colour has at least a-2 attachment incidences. Two colours would have to lose ALL their incidences to give a nonextendable uniform two-list assignment. At most t literal cross-edge incidences change their exterior colours, hence at least 2(a-2) changes would be necessary. This argument does not require a recolouring sequence.

When all these colourings extend, use characteristic zero and arbitrary distinct encodings of colours. For odd a without the small-contact assumption, choose an odd prime p dividing a and a field of characteristic p containing eleven distinct encodings with sum zero on the complementary a-colour palette P_v of R_v. For example use independent transcendentals for all but one of P_v, the negative sum for its last colour, and independent variables for the other colours. The encodings are distinct since a>=5. In the admissible case the weighted sum of encodings over all U contacts is a times the sum of all encodings minus twice the sum on P_v, hence zero. In the nonadmissible case it is also zero, since every incidence is a or 0. In either field, subtract the contribution of the FIXED exterior contacts to U. We obtain the exact invariant
    sum_i r_i X_i = constant c
on ALL proper list-colourings of W. In particular we did not assume odd-rim stability for arbitrary changes of the whole target wheel.

Let F_W be the wheel graph polynomial. With consistent cyclic factors on the rim and hub h, put
    P_b = product_i (X_i-X_(i+1)),
    B_b = P_b sum_i X_i.
Then [h^(b-1)]F_W=-B_b. The polynomial F_W(sum_i r_i X_i-c) vanishes on the whole list grid. Nullstellensatz therefore prohibits any nonzero homogeneous degree-(2b+1) coefficient within the available caps: h exponent <=b-1, rim i exponent <=1+r_i.

The following exact local coefficient lemma supplies a contradiction whenever t>=3.

**Finite lemma.** For 4<=b<=11 and r in {0,1,2}^b with sum r>=3, consider the coefficients of
    B_b (sum_i r_i X_i)
on monomials with exponents <=1+r_i. A nonempty subset of these integer coefficients has positive power-of-two gcd, with the sole allowed exceptions b even, t=3, where the gcd of all the admissible coefficients is 3. Thus some admissible coefficient is nonzero in every odd characteristic, or the profile has t=3 and admits a nonzero coefficient over characteristic zero.

Complete certificate: [check_wheel_contact_coefficients.js](check_wheel_contact_coefficients.js), run with Node, no dependencies. The proof is finite because b<=11 follows from the centre's degree, not a bound on G. The checker expands the product exactly, records the coefficient of each monomial as a vector linear in r, and enumerates ALL 3^b labelled profiles. It retains exponent digits <=3 (all possible caps), and tests each target against the actual caps. For speed it first tries all-ones-plus-two-extra targets, and scans the entire admissible homogeneous coefficient table whenever these do not yet give a power-of-two gcd. No symmetry pruning. A gcd of a subset suffices: if all admissible coefficients vanished modulo an odd prime, that prime would divide the subset gcd. For exceptional profiles it scans all admissible targets. All numbers are exactly represented integers in JS: the base-five exponent encoding is injective (individual exponents never exceed four), keys <5^11, coefficient magnitudes far below 2^53. An independently written direct binary-choice expansion and modular tests reproduced the nonvanishing for b=5,7,9,11; the full checker uses successive polynomial multiplication and gcd, including all even lengths.

    b    profiles   homogeneous nonzero-vector targets   exceptional
    4          66           40                           4
    5         222          115                           0
    6         701          333                          14
    7        2151          875                           0
    8        6516         2248                          32
    9       19628         5571                           0
    10      58983        13545                          60
    11     177069        32307                           0

Total: 265336 labelled profiles, 110 small-contact exceptions, zero uncovered. The exact coverage count per b is 3^b-1-2b-binomial(b,2), excluding totals zero, one, two. No timeout or probabilistic test. For every exception t=3<2(a-2) at any odd source a>=5, so use the small-contact observation and characteristic zero instead. In all cases select a nonzero coefficient in the appropriate field. This contradicts the vanishing polynomial, with hub exponent exactly b-1. Hence t<=2.

This simultaneously handles the a=9 partial-rim case, including characteristic 3, that was not covered by the previous full-clean odd/even calculation.

## 5. Cycle transfer lemma (including a two-edge parallel cycle)

Consider an induced cycle of k>=3 selected wheels with exactly one cross edge for each consecutive pair and no other cross edges among them. Also allow k=2 if exactly TWO literal cross edges connect the two wheels, taking them as the left and right contacts of a two-edge cycle. Fix a proper exterior colouring of their entire union. For each wheel i, let R_i be its relation of ordered left/right terminal colours with cross edges omitted; there are exactly two slots per wheel. By section 2 each projection contains at least two colours and the local wheel can be coloured while avoiding any ONE specified colour at either terminal.

Suppose the union is not extendable. Starting from any chosen proper colouring of one wheel (root), propagate the set of attainable right-terminal colours along the consecutive other wheels. From a preceding reachable set S, a pair (l,r) of the next wheel is usable iff some c in S differs from l. If |S|>=2, every pair of the next wheel is usable, so its whole right projection, of size >=2, is reachable. This property persists and the last wheel can avoid the root's left colour, closing the cycle. Thus nonextension requires all intermediate reachable sets to be singletons, for every choice of root and its colouring.

In particular for any wheel i and every colour c in the right projection of its predecessor, the set of right colours in R_i with left colour !=c is a singleton. Choose two distinct such c,d. These singleton sets must be distinct, because their union equals the entire right projection of R_i. Every pair of R_i has left colour either c or d (otherwise its right colour belongs to both singleton sets). Each of these two left colours has exactly one right colour, and both occur. A third predecessor right colour is impossible, since forbidding it leaves both pairs. Thus R_i is a bijection of two two-colour sets; the left palette equals the predecessor's right palette. This argument works for k=2: there is only one wheel after the root, and the final reachability condition is the same.

Section 3 shows that EVERY such R_i is an equality gadget with the same two colours at both terminals. The palettes therefore agree all around the cycle. The cross edges demand alternating choices. If k is even, colour alternately, contradicting nonextension. This proves the cycle exclusion for arbitrary rim parities, including two parallel edges, without the polynomial method. In the odd case the exact two-colour equality structure is necessary, and two distinct contact sites in any wheel must be nonadjacent.

Combining with section 4 gives the **pair theorem**:
    e(U,W)<=1 for ANY two qualifying wheels satisfying section 1.
No assumption of even length, no bound on D,Q or graph order, and no prior conclusion about matching contacts is needed. In particular this supersedes the previous even-only pair bound. The distinct-centre hypothesis is essential.

## 6. Singly chorded even-cycle exclusion, ALL rim parities

The pair theorem means the contact graph T of any qualifying family is simple. Suppose T has an induced even cycle of length k with exactly one chord joining wheel A to wheel B. There are three A-B routes: the chord, and paths of lengths p,q with p+q=k. If p,q are odd, either path plus the chord is an induced even cycle, already excluded by section 5. Thus both are even, each >=2. Fix a proper colouring outside the union of the entire induced theta of wheels. Internal route wheels have two slots, A and B each have three (several slots may occur at the same rim site).

### 6.1 The exact two-ended path transfer

For a nonchord path, fix the endpoint A,B terminal colours but not the internal wheel colourings. As in section 5, from any prescribed colour c of A, the first internal wheel can avoid c, and propagation always leaves a nonempty set of reachable right colours. If it ever has size>=2, the remainder has at least two reachable colours and can avoid any prescribed terminal colour at B. Thus a forbidden endpoint pair (c,d) arises only when all the internal reachable sets are singletons, in which case d is the unique final right colour.

There are at most TWO starting colours for which this happens. For the first internal wheel, two starting colours with singleton output force its entire relation to be a two-pair bijection, as proved in section 5. Then there cannot be a third such starting colour. If two distinct starts remain singleton throughout, their reachable colours are distinct at every step: apply the same union-of-two-singletons argument inductively at each next internal wheel. Each internal relation is then exactly a two-colour equality gadget by section 3, with a common palette across consecutive wheels. Since the path length is even, the number of internal wheels is odd. The two forbidden endpoint pairs are consequently precisely (a,b),(b,a) on one common two-colour palette {a,b}. This proves that the forbidden relation of the path is either empty, a single pair, or those two off-diagonal pairs. All allowed endpoint choices really extend through the path, since the propagation construction is exact.

### 6.2 Three-slot endpoints and contradiction

Name the three contact slots of A (and likewise B) by x for chord, y for path1, z for path2. The local list bounds include all three slots. We can avoid any one prescribed forbidden colour at EACH of any two designated slots simultaneously: remove those colours from the relevant lists, retaining at least one extra slot and all rim lists >=2, then apply section 2. This is valid if slots coincide; deleting the same colour twice only helps. In particular each single-slot colour projection contains at least two colours.

Suppose no simultaneous colouring of the entire theta exists. For any local colouring of A, each nonchord path forbids at most one colour at its designated B terminal, and the chord forbids A's x colour at B's x. If a path forbids nothing for some A colouring, then B can avoid the at most two remaining restrictions by the preceding property. Both paths extend independently, a contradiction. The same reasoning applies from B towards A (reverse each path). Thus for each path every feasible endpoint colour lies in its forbidden domain or range. A single-pair forbidden relation would fix an endpoint colour, contradicting the projection bound. Both paths must have two off-diagonal forbidden pairs on palettes P1,P2 respectively, each of size two.

For ANY prescribed pair (a,c) in P1 x P2, A can realise y=a, z=c: forbid the other colour at each slot, use the simultaneous two-slot avoidance property, and use the proved projection bounds within P1,P2. The same holds at B. In particular y,z cannot be the same site (one can prescribe two different colours). For matched path values (a,c) at A and B, both paths extend by section 6.1. Nonextension of the theta now means that every local colouring of A and every local colouring of B with these values must have identical chord-terminal colour. Each of these sets is nonempty. Hence there is a common deterministic function f(a,c) giving the chord colour.

In A's local lists forbid the other y colour to fix y=a. The remaining two slots are x,z; lists satisfy precisely the hypotheses of section 3, including if x coincides with either other slot. The z,x relation is the two pairs (c,f(a,c)) for c in P2. Its x projection has at least two colours by the one-slot lemma, so it is a bijection. Section 3 implies f(a,c)=c. Similarly fixing z=c and retaining the x,y slots shows f(a,c)=a for every a in P1. Thus a=c for every element of P1 x P2, impossible for two sets each of size two. If x coincides with a fixed slot the projection contradiction occurs even earlier. QED.

This covers any number of internal wheels and all attachment positions. There is no finite list enumeration or parity assumption on the actual wheel rims in sections 2,3,5,6. The only parity used in section 6 is the length of the cycle in the CONTACT graph.

## 7. The all-wheel contact Gallai forest

By the pair theorem T is simple. Sections 5 and 6 exclude every induced even cycle with at most one chord. Rubin's block lemma says a 2-connected graph neither complete nor an odd cycle contains such an induced configuration. Blocks are induced on their vertex sets, hence:

    EVERY block of T is a clique or an odd cycle.

This is a genuine all-order structural theorem for any family in section 1, including selections consisting entirely of odd wheels, or mixed odd and even rims. Moreover for every induced cycle in T, the fixed-exterior two-slot obstruction forces the two contact sites of each wheel to be identical or nonadjacent. For a clique block of size >=3 apply the triangle restriction to every pair of its neighbours at a wheel: the distinct rim sites supporting cross edges within that block form an independent set of its rim, of size at most floor(b/2). This is a structural conclusion, not a claim that independently fixed exterior palettes for different triangles are the same.

If T is triangle-free and has s wheels in c components, e(T)<=5(s-c)/4 as before. More generally with clique block order bounded by k>=3, e(T)<=max(k/2,5/4)(s-c). No claim that the contact graph itself is biplanar, or that k<=8; such claims would require a legitimate two-page contraction or further geometry.

For two disjoint full clean C5+C6 stars, apply the pair theorem separately to each of the four rim pairs. There are at most FOUR cross edges between the closed stars, one of each type C5-C5,C5-C6,C6-C5,C6-C6. All initial full clean C5+C6 stars are vertex-disjoint by the earlier shared-rim theorem. Every choice of one rim per centre yields a Gallai contact forest. Do not identify this with the graph of ENTIRE two-rim stars; a centre shared by two rim wheels is not a permitted family in section 1.

## 8. Audit and remaining problem

The earlier even-wheel contact polynomial is consistent with the new two-terminal and theta arguments; the latter replace the earlier parity-restricted cycle calculations. Section 4 genuinely uses a checked finite local lemma with complete finite domain b<=11, r_i<=2 supplied by actual criticality. It is not a bounded search for a counterexample. The other sections are hand proofs and do not require that computation. No claim of external mathematical priority or independent peer review. The explicit C5 equality gadget shows why a leaf or odd-cycle block cannot be assumed freely colourable from its two-slot lists. The isolated-defect and stationary-region chain controls need not have nonempty initial contact graphs and do not contradict these results. No new replay of the historical heavy-C5 certificates, no new hosted jobs.

Remaining: control large clique blocks, convert the all-parity contact-forest structure into an overlap-safe high-blocker or closure propagation charge, and handle the shared-C4 first-contact exception and genuinely dirty low neighbourhoods without qualifying rims. Free-closure interaction can arise through vertices outside these initial wheels even when T is empty. No inference of separated free closures from this contact theorem is valid. Established interval remains 9<=chi_2<=12.
