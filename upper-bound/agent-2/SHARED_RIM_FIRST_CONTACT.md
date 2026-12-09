# Shared-rim first contact: two-sided rainbow support and a quotient-free reduction

9 December 2026 — Agent 2. **Proved:** two clean low stars cannot share a rim site if either rim through that site has length at least five. In fact the sole surviving shared-site configuration is two C4 rims through the common site with exactly one cross edge, joining their opposite sites, and a precise five-colour list obstruction. This eliminates shared degree-12 support on every eligible spoke, improves the global high-blocker deficit coefficient, and strengthens the clean-star density bound. All-order hand proof; no new universal bound or external novelty claim. Main inspected before writing: 89d007a424f3b5b018e85c51aacc82aa6a60d412.

Dependencies: [Agent 3 closed-star rigidity](../agent-3/CLOSED_STAR_EXTERIOR_RIGIDITY.md), [rainbow lock](../agent-3/RAINBOW_LOCKS_AND_LOW_CAPACITY.md), [partial-rim signed conservation](../agent-3/PARTIAL_RIM_SIGNED_CONSERVATION.md), [Agent 2 full-link blocker](EXTERIOR_PATH_BLOCKERS_AND_CLOSURE_PACKING.md). We use the actual criticality-dependent exterior stability, saturation, clean-cycle successor permutations and low overlap lemmas, not general free-closure stationarity. This is a quotient-free reduction, so no hidden simultaneous embedding condition.

## 1. Setting and precise first contact

Keep the same minimum-order then minimum-size non-11-colourable simple biplanar G. Write L,H12,H+,q,Q,D as in the previous note. In particular |L|=24+2D+Q. A clean low v has neighbourhood C_v a disjoint union of induced cycles of lengths >=4, all sites of degree12. Every clean low is isolated in G[L]. In every proper G-v colouring its eleven neighbours are rainbow; the two lists on each rim vertex define a successor permutation along rim edges. The nine exterior neighbours of each rim vertex are rainbow. In J_v=G-N[v], every boundary site z sees all ten other colours; r_v(z)=|N(z) intersect C_v|<=d(z)-10. A boundary site of exterior degree ten is saturated, and adjacent saturated sites have equal r_v. Proper recolourings of J_v using at most four colours extend through C_v to G-v.

Suppose distinct clean lows v,w share h in their neighbourhoods. By the low-overlap theorem they share only h. Put U_v=C_v-{h}, U_w=C_w-{h}, S=N[v] union N[w], K=G-S. The two private rim graphs each have ten vertices, a path obtained by deleting h from its rim, and any remaining cycle components. Denote the two path endpoints on each side by p_i,q_i, and call the other eight vertices interior (including any separate cycle). Endpoints are nonadjacent, since every rim has length >=4.

**Cross-matching lemma.** The edges between U_v and U_w form a matching, and no endpoint p_i or q_i is incident to one.

Proof: w is a saturated boundary site in J_v with r_v(w)=1, since its eleven neighbours consist of h and U_w. Any x in U_w has degree12 and r_v(x)<=2; if r_v(x)=2 it is saturated with different attachment weight from its neighbour w, impossible. Thus r_v(x)<=1. If x is a path endpoint it already touches h, so cannot touch U_v. Apply symmetrically to all sites in U_v. QED. Write t for the number of cross edges.

## 2. Transport the hole while retaining the common exterior

Choose ANY proper G-v colouring phi. There is a proper G-w colouring with EXACTLY THE SAME restriction to K.

Indeed h has exactly one repeated neighbour colour among N(h)-{v}: the colour of the rim neighbour p which is not its successor, repeated at one of its nine exterior neighbours. All nine exterior colours are distinct. If w's colour is not repeated, move the hole v -> h -> w (colour v by old h, then colour h by old w). If w's colour IS repeated, it equals old p. Rotate the directed successor cycle containing p, which is a proper rainbow recolouring of C_v from the two-element lists, leaving all exterior colours unchanged. The old p colour now sits at its predecessor in that successor cycle. This predecessor cannot be h (h's successor was not p), nor the other rim neighbour q of h (p,q are nonadjacent). Thus w's colour now occurs at neither rim neighbour of h, and is unique among N(h)-{v}. Perform the same hole move. Clean v,w are nonadjacent, so the move is proper. The rotation and the two moves change only S, hence retain K. No comparison of different unrelated exterior colourings is used below.

## 3. Two-sided private rainbow support

Fix the resulting common proper K colouring. For i=v,w and x in U_i let A_i(x) be the eleven-colour list after forbidding only colours on its K-neighbours. Let H be the analogous list at h. A private site has its centre, two original rim neighbours (one may be h), and at most one cross edge in S. Its total degree is twelve. Hence

    |A_i(x)| >= 2 + 1_(x incident with cross edge),    |H| >= 5.     (1)

The latter holds because h has exactly six neighbours in S: the two centres and four path endpoints.

**Clique-support theorem.** For each i, the sites of U_i listing any given colour form a clique of U_i. In particular each colour occurs at most twice on each side, and a double occurrence is on an actual private rim edge.

Proof for i=w (symmetrically use the transported G-w colouring for i=v). Restrict phi to J_v, which consists of K together with w and U_w. The saturated site w has exactly U_w as its J_v neighbourhood and these ten sites have distinct colours, complementary to w's colour. Proper recolourings of J_v using at most four colours preserve the rainbow at w, because they extend to G-v and the closed-star freezing theorem applies again.

Suppose nonadjacent x,y in U_w list c. If c is w's current colour, colour both x,y by c and w by old x; this is proper on J_v and changes at most three colours. If c is currently on one of x,y, give the other c, a proper single recolouring. Both contradict the rainbow at w.

Otherwise c is currently on a third private site z. Any site listing c other than z must be adjacent to z: otherwise it alone can copy c properly in J_v. Thus x,y are the two private rim neighbours of z. Because |A_w(z)|>=2, z lists an alternative colour d. Any such d must be w's current colour or the colour of a private neighbour of z (by the same single-copy argument). If d is the colour of x or y, exchange z with that site and give the other site c. This is proper because x,y are nonadjacent, the old c colour has left z, and every new colour is on the relevant list. If d is w's colour, give z old w, both x,y colour c, and w old x. All moves are proper simultaneously: w has no K-neighbours and its new colour has been vacated in U_w. These moves use at most four colours, and again destroy the rainbow at w. Contradiction. This handles the third-holder case; simply recolouring two nonadjacent recipients without freeing the old holder would not be valid. QED.

Since ten lists on either side have total size >=20+t but there are at most 22 occurrences, we obtain

    t <= 2.                                                     (2)

The result includes arbitrary page ownership and does not presume absent edges except those proved by the cross-matching lemma.

## 4. Exact list extension using a common interior colour

Here is an elementary matching fact. For a finite system of lists of size >=2 in which each colour occurs at most twice, there is an injective choice of colours, and ANY specified available colour at one site can be prescribed. Indeed for every subset X of sites, the >=2|X| incidences and cap two give |N_lists(X)|>=|X|. For a prescribed site x and colour c remove x,c. A Hall failure on a set X not containing x would require |N_lists(X)|=|X| and c in N_lists(X). Equality forces every colour there to occur twice within X, incompatible with c also occurring at x. Hall's theorem therefore applies with the prescription. This proof remains valid after deleting one colour from lists initially of size >=3, provided all resulting lists retain size >=2.

Call a colour good on side i if it occurs at an interior site of U_i. Let B_i be the set of bad colours, b_i=|B_i|. Call c unsafe if it is good on both sides but every pair of interior recipients across sides is adjacent. By the cross-matching lemma, this can happen only if there is exactly one interior recipient on each side and the two are matched by a cross edge. Let T be the set of unsafe colours.

**Extension criterion.** If H contains a colour c outside B_v union B_w union T, G is eleven-colourable.

Choose nonadjacent interior recipients x in U_v, y in U_w listing c. Use the matching fact to colour U_v injectively with x coloured c. Delete from each cross endpoint in U_w the colour of its cross neighbour. Equation (1) ensures every list still has >=2 colours, and the occurrence cap two persists. The colour c remains at y because its possible cross neighbour is not x and U_v is rainbow. Colour U_w injectively with y coloured c. Each centre now receives the unique colour missing from its ten private sites. Give h colour c, which is present at an interior site on each side but at neither endpoint and is different from either centre colour. All edges of G are respected, including the exterior and all cross edges. This is a direct extension of the fixed K colouring, no quotient or free-seed assumption.

We show such c exists except for a very specific C4+C4 contact.

For side i, let e_i=sum_x |A_i(x)|-(20+t)>=0, let m_i be the number of absent colours and s_i the number occurring exactly once. Since each of eleven colours occurs 0,1,2 times,

    2m_i+s_i+e_i=2-t.                                          (3)

Let s_Ei count colours whose sole occurrence is at a path endpoint. Since the two endpoints are nonadjacent and supports are cliques, a bad colour is either absent or occurs only once at an endpoint. Thus b_i=m_i+s_Ei<=2-t. An unsafe colour must occur uniquely among interior sites on BOTH sides. On a given side it must either be a single occurrence there or have its other occurrence at an endpoint, and its interior recipient must be a cross endpoint.

* t=0: T empty, b_v+b_w<=4; |H|>=5.
* t=2: (3) forces e_i=m_i=s_i=0. Both B_i empty; each of the two path endpoints has exactly two list colours. Every unsafe colour must be among these four endpoint colours on either side. Hence |T|<=4 and |H|>=5.
* t=1: b_i<=1. Suppose the unique cross endpoint on at least one side i is adjacent in U_i to at most one of its path endpoints. Every unsafe colour on side i is either a singleton at its cross endpoint or a double whose other site is that one endpoint. There are at most s_i-s_Ei of the former and at most 2+e_i of the latter (the endpoint's list size). Hence

      |T| <= (s_i-s_Ei)+2+e_i
           =3-2m_i-s_Ei <=3-b_i.

  On the other side b<=1. Thus |B_v union B_w union T|<=4, again enough. This covers every case in which at least one of the shared rims has length >=5; it also covers C4 rims if the cross endpoint is elsewhere in the private graph.

The sole remaining geometry is t=1 with BOTH paths having three sites (both shared rims are C4) and the cross edge joining their middle sites x,y (opposite h in the original rims).

## 5. Exact exception at two C4 rims

In the remaining geometry each private graph is P3 plus C7, because 11=4+7. The two components' list palettes are disjoint by the clique-support theorem. The nonadjacent path endpoints require at least four distinct colours, and the cycle requires at least seven by its fourteen list occurrences and cap two. Thus the palettes have exactly four and seven colours respectively; the path endpoint lists partition the four-colour palette P_i into two pairs. The middle site's list I_i is a subset of P_i of size three or four (one cross edge). The cycle's seven colours each occur twice. The bad set is P_i-I_i, of size zero or one; the unsafe set is exactly I_v intersect I_w, because only the middle sites are cross endpoints.

If either I_i has size four, the union of the two bad sets and unsafe set has size <=4. If both have size three, the only way this union has size >=5 is

    I_v=I_w=I, |I|=3,
    P_v=I union {a}, P_w=I union {b}, a!=b, a,b outside I,
    H=I union {a,b}.

(The last equality follows from |H|>=5 and failure of the criterion.) This is an exact obstruction for THESE list systems: h=a or b is unavailable as an interior colour on one side, while h in I forces both adjacent middle sites to use h. In any full extension each private graph must be rainbow by clique-support, so its centre uses its missing colour and h must occur at an interior site. The obstruction is therefore real at the abstract list level. We have NOT proved that this list pattern is realisable in an actual minimum biplanar counterexample; nor that the C4+C4 geometry itself is reducible. Do not infer a universal reduction for all shared sites.

## 6. Global consequences for clean spokes

**Shared-site exclusion theorem.** No rim site on a clean rim of length >=5 can also be a neighbour of another clean low. All shared clean sites, if any, lie on C4 rims of BOTH centres and satisfy the exceptional geometry above. This sharpens the previous at-most-two clean-centre capacity theorem on every eligible spoke. It works at arbitrary n,D,Q; no full-page or separated-closure assumption was used.

Let A0 count clean lows without a C4 component, A4 clean lows with one. Every eligible spoke (all 11 per A0, the 7 on C7 per A4) has a distinct degree12 support globally. Noneligible spokes lie on C4 rims and each site supports at most two clean centres by Agent 3. The eligible and noneligible support sets are disjoint. Consequently

    |H12| >= 11|A0|+9|A4|.                                     (4)

For each eligible spoke whose owning-page link at its support is full, the preceding Agent 2 blocker theorem gives an actual H12-H+ edge. The assignment is now injective simply by distinct support endpoints. Each defective eligible spoke costs a distinct support/page defect, so at most 4D of them can be defective, rather than the previous 8D. Precisely as in the predecessor theorem this charge applies to the eligible actual clean wheel spokes for which the full-link condition is defined; if a rim need not be an actual full wheel, use that theorem's completed-link/full-spoke argument (the two actual triangle flanks at a full support link must be its two rim neighbours).

    11|A0|+7|A4| <= 4D+e(H12,H+)
                  <= 4D+13Q
                     -12 sum_(h in H+)(q(h)-1)
                     -2e(H+) - e(H+,L).                       (5)

When all lows lie in A0, (4) gives n>=12|L|+|H+|=288+24D+12Q+|H+|, and (5) plus the exact degree identity gives

    Q >= 132+9D + 6 sum_(h in H+)(q(h)-1) + e(H+) + e(H+,L)/2.

This improves Q>=132+7D and the earlier |H12|>=11|L|/2. If all lows are clean but A4 is permitted, the analogous inequality is Q+2|A4|>=132+9D plus the same slack terms. These are genuine necessary inequalities, not contradictions at unrestricted Q.

## 7. Scope, audits, next obstruction

This resolves the first-contact case of two clean stars overlapping in an eligible initial rim site (not the general case of free closures meeting at a later propagated site). It also reduces any possible clean-star shared C4 site to a very small exact two-rim list obstruction. The proof is based on one common exterior colouring, using a legal hole transfer to obtain two different one-hole colourings; palette labels on K are literally unchanged. It relies on saturated weight mismatch and four-colour stability, not merely list sizes. The isolated-defect and complete-free-closure-overlap controls can have disjoint initial stars, so no assertion that they violate this theorem. S002's min-degree witness need not have clean centres; S004's fixed-colouring lock does not give the universal saturated rainbow. No heavy-C5 explicit-witness replay, hosted jobs, or fresh exhaustive enumeration claimed.

The remaining first-contact types are cross edges between vertex-disjoint initial stars, propagation through common positive-excess or degree12 vertices outside the initial stars, and the exact C4 exception. In the full clean C5+C6 regime every initial closed star is now vertex-disjoint from every other clean star; compulsory free-closure interaction therefore cannot be explained by sharing an initial rim vertex. The 13 coefficient on Q is still too large. No universal eleven-colour theorem yet; interval remains 9<=chi_2<=12.
