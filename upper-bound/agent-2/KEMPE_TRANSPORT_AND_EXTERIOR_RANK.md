# Kempe transport, planar rim traffic, and clean-star exterior rank

9 December 2026 — Agent 2. **Proved all-order criticality-dependent parity, minimum-cut and exterior-rank constraints, with a geometric noncrossing theorem. No change to 9 <= chi_2 <= 12.** These results are about actual proper colourings of critical exteriors, not arbitrary fixed-list obstructions. Initial main b3a27461c430102c3da31d2783f1c219e34e33f2. Reviewed concurrent Agent 4 BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION, CLEAN_MIXED_DEGREE_FANS, and GLOBAL_CLOSURE_PACKING commits 52e6458b9f42206c48d84faef332d3ba14e11147, 81503ab8dc62c4de2fadb923f93e8d6567f8de86, dcfb1f72a151d9de43f748c4db77a2498671e549. The most important new dependency for section 5 is Agent 3's RAINBOW_LOCK_DENSITY research at c63ce18da54523fac01186a30c4aa05972055856; use its proved clean-star successor-permutation and exterior-rainbow properties, not an assumption about arbitrary neighbourhoods. Agent 1's four-twin profiles 40aa4cc798f7d91123c9ae6f90dae6cb088bdf29 are complementary. No hosted jobs, no priority claim.

## 1. Exact pair-cut model

Fix the same globally minimum-order, then minimum-size non-11-colourable biplanar G, so it is 12-critical. Let I be ANY nonempty independent subset of L (degree-11 vertices), F=G-I, and v in I. By criticality choose any proper eleven-colouring of G-v and restrict it to F, denoting the restriction phi. A vertex of I is called locked when its eleven F neighbours have eleven distinct colours. Exactly v is locked: every other member of I was coloured in G-v. Since I is independent, the whole graph can be coloured iff every member of I has an available colour in some proper F colouring.

For a colour pair p={i,j}, take the connected components of F induced by those two colours (including isolated vertices of either colour). Swapping i,j on any selection of these components preserves properness. A formerly unlocked w in I can become locked under such a swap iff:
* every colour except i,j occurs exactly once in N(w);
* one of i,j occurs twice, the other is absent;
* the two doubled-colour neighbours lie on opposite sides of the swap cut.

Let W_p be the low vertices with the first two properties, called p-vulnerable. The W_p for distinct p are pairwise disjoint: each such vertex has precisely one doubled and one missing colour. Form the multigraph E_p on the bichromatic components of F with one edge per w in W_p between the components of its doubled neighbours (loops allowed). Equivalently form a literal subgraph K_p(F) of G-v by adding to the F bichromatic subgraph every w in W_p, coloured its missing colour, with its two edges to the doubled neighbours. These are precisely its neighbours of the relevant colours. The component graph is obtained by contracting the F components and suppressing the length-two paths through w to edges. Multiplicity is essential; edges are labelled by actual distinct low vertices.

Let a_i,a_j be v's unique neighbours of colours i,j. If their F components are different, they MUST be connected in E_p: otherwise flip the whole E_p component of one of them. This unlocks v and locks no other low, hence extends G. When the two F components coincide, set lambda_p=0. Otherwise let lambda_p be the minimum edge cut separating them in E_p, counting parallel copies and ignoring loops. By the preceding argument lambda_p>=1. Any such minimum cut, when flipped, unlocks v and locks exactly lambda_p vertices formerly in W_p, with all other members of I still unlocked. Thus

    sum_p lambda_p <= sum_p |W_p| <= |I|-1.                 (1)

In particular at most |I|-1 pairs have their v endpoints separated in the F bichromatic components, and at least max(0,56-|I|) pairs connect entirely in F. This is an overlap-safe shared budget across all 55 pairs, independent of D,Q,n and page ownership. If D=Q=0 and I=L is independent, |I|=24, at least 32 such connections avoid every low vertex. For arbitrary independent I only the selected I is avoided. No assertion that all 55 paths avoid I.

The same formulation uses edge-criticality: take an actual edge xy of F, colour G-xy by eleven colours (its endpoints necessarily have one common colour c). Restrict to F-xy; all members of I are unlocked. For each j!=c, the components of x and y in the {c,j} bichromatic subgraph of F-xy must be joined by the corresponding vulnerable edges, or one cut swap repairs xy and extends I. This is the edge-defect analogue, with the total vulnerable budget at most |I|; it does not use the same exterior colouring as the vertex-defect argument, so its inequalities cannot be added to (1).

## 2. Successive disjoint pair swaps and exact matching model

If lambda_p=1, a minimum cut transports the sole locked vertex from v to one other w. The operation is reversible: the reverse cut transfers the lock back, and the new p minimum cut for w is also one.

More generally perform a minimum p cut, and let U be the resulting lambda_p locked lows. In the NEW exterior colouring phi', recompute the vulnerable sets W'_q. In particular

    W'_p = (W_p minus U) union {v}.

This follows since only p colours changed, and all vertices with the required other ten-minus-one colour counts were originally v or W_p. For a pair q disjoint from p, its F bichromatic components have not changed. Contract all equality edges for W'_q, and put one demand edge between the components of each locked w in U's two q-neighbours. There is a q swap unlocking ALL of U without locking any further low iff the demand multigraph is loopless and bipartite. Indeed flip bits must be constant on equality components and different across each demand; this is exactly graph two-colourability. In the critical G this is impossible, so the demand graph has a loop or odd cycle.

If lambda_p<=2, every one of the 36 disjoint q pairs MUST give at least one loop. If no member of U already has its two q-neighbours joined in F, that loop uses at least one W'_q. The W'_q are disjoint and exclude the locked U and W'_p, hence their total for q disjoint from p is at most |I|-1-|W_p|. Consequently at least

    max(0,37+|W_p|-|I|)                                   (2)

of the 36 disjoint q pairs have at least one w in U with its two q-neighbours connected entirely in F. For lambda_p=1 these are all requirements on the same transferred low w. For lambda_p=2 they may be on different members of U; do not add them independently to (1). In particular with |I|=24 a one-edge transport forces at least 14 of those 36 connections at w to avoid I.

Important adversarial control: a low with TWO doubled/missing pairs can become singly vulnerable after the first swap. It would be unsound to use W_q from the original colouring instead of W'_q. For an explicit control take three disjoint 11-leaf stars v,w,u, centre set I, leaf colours at v 1..11; at w two 1, no 2, one each 3..11; at u two 1, no 2, two 3, no 4, one each 5..11. The leaves form independent F. Swap one 1-leaf at each centre to 2. Now w is locked and u is {3,4}-vulnerable. A further swap of the 3-leaf at w and one of the two 3-leaves at u to 4 unlocks w but locks u. This planar forest is a control for the exchange logic, not a critical graph or a counterexample to (1).

Exact simultaneous model: let M be any matching of colour pairs, at most five pairs for eleven colours. One independent bit for each original F bichromatic component of each pair determines all disjoint pair flips; no edge of F becomes improper. For a low w to become rainbow it is NECESSARY that every unpaired colour occurs once, and each selected pair has total occurrence count two at its neighbours. If not, w stays unlocked under every choice of bits. If these conditions hold, denote the two neighbours of pair p by a,b. To unlock w requires at least one p in M to satisfy

    bit(component(a)) XOR bit(component(b))
       = 1 if the initial colours differ, 0 if they agree.

This condition is necessary AND sufficient: each pair contributes two distinct colours precisely when the opposite relation holds, and the unpaired colours are fixed. Same-component bits cancel. Thus simultaneous extension by these swaps is exactly the conjunction of these disjunctive parity clauses for all compatible w. In particular an initially singly vulnerable w can be rescued by a different pair while a doubly vulnerable w can become locked through two swaps. In the critical graph every such matching instance is unsatisfiable; this is not a claim that these exchanges enumerate all proper F colourings.

An independent direct-recolouring check on a fixed ten-vertex properly 5-coloured F with six edges, all 252 possible five-neighbour sets, all ten one-pair and fifteen two-pair matchings, and all 2376 component bit assignments across the matchings compared actual rainbow status to the exact parity predicate. 598752 profile/swap tests, 168192 compatible tests (including 18048 with two initially missing colours), zero mismatches. All swapped F edges were checked proper. This is a small exact test of the formula only; the all-order result is the hand proof above. See kempe_matching_control.js.

## 3. Geometric noncrossing of same-page Kempe demands

Fix any actual layer P and any independent completion to a simple spherical triangulation on the full vertex set. Consider its r actual P-neighbours of the locked v, in the cyclic order inherited from the completed link. All belong to F, with distinct colours. For every pair of these r neighbours, its K_p(F) subgraph is connected between the two terminals by section 1.

Call a pair page-connected if such a path can be chosen using ONLY edges of P. Each chosen path avoids v and therefore lies in the closed disk complementary to the open star of v in the completed triangulation. It cannot pass through any other actual neighbour of v, since those have distinct colours outside its pair. Added spokes or rim edges used to define the star do not invalidate the disk containment: paths use actual page edges, and the completed star has no non-spoke interior edges. If two pairs have alternating endpoints in cyclic order, their colours are disjoint, so their bichromatic paths are vertex-disjoint (vulnerable low vertices participate in only their own pair). Two vertex-disjoint paths between alternating boundary endpoints in a disk are impossible. Hence the page-connected pairs are a noncrossing set of chords on the r cyclic positions. For r>=3 they comprise at most r boundary pairs and r-3 diagonals (triangulate any noncrossing chord set); for r<=2 there is no lower bound on missing pairs beyond zero.

Therefore at least c(r) pairs of actual P-neighbours, where c(r)=(r-2)(r-3)/2 for r>=3 and zero otherwise, require at least one edge of the OTHER page in every K_p(F) connecting path. Apply independently on the two pages, with r_1+r_2=11; actual neighbour sets are disjoint. Thus

    b(v) >= c(r_1)+c(r_2) >= 9,                           (3)

where b(v) is the number of same-page neighbour pairs not page-connected. This holds even at arbitrary geometric damage; for t<=1 the possible splits 2+9,3+8,4+7,5+6 give lower bounds 21,15,11,9 respectively. For any selection of one simple K_p(F) path for each of the 55 pairs, the paths for distinct pairs use disjoint EDGES: actual F edges have one colour pair, and the extra low paths are unique to their vulnerable pair. At least b(v) distinct edge occurrences must be on the other page relative to the terminal spokes of those pairs. More strongly, if a pair is a nonedge of G[N(v)], its path has length at least three (bichromatic distinct-colour endpoints, odd length), while a pair that is an edge needs at least one. Thus the selected network has >=165-2e(G[N(v)]) edges. It is a strong edge-disjoint immersion of K11, with the eleven terminal vertices each of degree exactly ten in the network and all other vertices of even degree. No other terminal can occur internally on a pair path, by the distinct rainbow colours. This is an immersion, NOT a topological minor or ordinary K11 subgraph; it does not contradict thickness two.

Equations (1) and (3) interact: at most sum lambda_p of these foreign-page demands can require low mediation (different F components), so at least max(0,b(v)-sum lambda_p) are foreign-page demands with a connecting bichromatic path entirely in F. The same-page and cross-page counts never assume a common embedding of the two layers. Foreign edges on different pair paths are distinct, but summing over different choices of locked v would not be justified; their colourings differ.

## 4. Use the new Agent 3 clean-star structure

Assume now that v is clean in the precise sense of Agent 3: G[N(v)] is triangle-free of minimum internal degree at least two and all its neighbours have total degree <=12. Let C=N(v). Agent 3's rainbow-lock theorem proves that C is a disjoint union of cycles, every a in C has degree exactly12, and in EVERY proper eleven-colouring of G-v each a has nine exterior neighbours (outside C and v) with nine distinct colours. Label the eleven colours by the original vertices of C, so the missing two colours at a among its exterior neighbours are a and s(a), where s is a permutation and s(a) is one of its two cycle neighbours. The proof uses the exact rainbow-lock arc criterion and its zero-omission charge, not any unproved degree-list assumption. In particular s has no fixed points and its cycles are directed rim cycles or digons along rim edges. Rotating the colours along ANY chosen subset of cycles of s leaves a proper G-v colouring: the exterior colours stay fixed, each moved vertex uses its successor's allowed colour, and all C colours are still distinct. Cycles of s in distinct components of C can rotate independently.

For the remainder require only that I is independent, contains v, and N(w) intersect C is empty for every other w in I. This is exactly disjoint open supports relative to v; no assumption that all other stars are mutually anticomplete. All nine exterior neighbours of each a belong to J=F-C. The W_p profiles of other lows, and their virtual edges, are unchanged when C colours rotate, because those lows have no neighbour in C. J and its colouring are fixed. This is the previously problematic separated-low regime.

## 5. Ten simultaneous exterior demands per cross-rim colour pair

First, for ANY p={i,j}, and any a in C whose exterior palette contains both i and j, denote its unique exterior neighbours of those colours by z_(a,i), z_(a,j). These two neighbours MUST lie in the same K_p(F) component. If not, flip the F bichromatic components in one entire K_p(F) component. No vulnerable equality edge is cut, so all I-v remain extendable, giving a proper G-v colouring. Since a has no neighbour in I-v, both exterior neighbours are still neighbours in its fixed exterior, and now have equal colours. This violates Agent 3's universal nine-colour exterior-rainbow theorem for clean v. The proof does not require v to become unlocked under that flip.

Now choose colours i,j labelled by vertices in DIFFERENT connected components of G[C] (for a clean double wheel these are different rims). Their two possible positions under independent rotations are

    i: i, s^{-1}(i);       j: j, s^{-1}(j).

There are four possible combined positions, all attainable with the same coloured J, and the two terminal positions are nonadjacent in C in all four cases. Each possible i-position has a unique exterior neighbour coloured j, and each possible j-position has a unique exterior neighbour coloured i. This is because its exterior palette omits only the two colours belonging to its own component of C. Let A_p be these four exterior attachment sites (two of each colour, allowing coincident sites of the same colour).

For each of the four rotations, apply section 1 to the new proper G-v colouring. The two terminals of the chosen pair in C are pendant in K_p(F): no edge between them, exactly one exterior neighbour of the other colour, no contact with I-v. Removing them preserves connectivity between vertices of J+W_p, whose p-graph is fixed by the disjoint-support assumption. Therefore all four sites of A_p lie in ONE connected component of K_p(J) (the literal J bichromatic graph plus the two-edge paths through W_p).

Exactly SEVEN vertices a in C have both colours i,j in their exterior palette: only the four positions i,s^{-1}(i),j,s^{-1}(j) are missing one of the two. At each of those seven a, the first paragraph requires its two corresponding exterior sites to be connected. The same pendant-vertex argument places this connectivity in K_p(J). Thus a cross-component pair imposes the following ten simultaneous pairwise connectivity demands on the FIXED coloured J:
* three edges joining the four special sites to one chosen special site;
* seven edges joining the two unique exterior sites of the remaining seven a.

The demand edges are abstract constraints, NOT asserted actual edges. Sites may coincide and many demands can share paths. To avoid double counting, contract the actual (i,j)-components of J, form the multigraph D_p of these ten demand edges on those components, and define rho_p to be its graphic rank: number of vertices minus number of connected components, including isolates if desired and ignoring loops. Form also the graph of W_p edges on the same J components. Each demand edge has its endpoints in one connected component of the W_p graph by the preceding proof. Therefore the connected-component partition of D_p refines that of the W_p graph, and

    rho_p <= rank(W_p graph) <= |W_p|.                    (4)

This handles shared exterior sites, shared Kempe paths, and reuse of the same vulnerable low within one colour pair without multiplying its budget.

For a pair p whose labels are in the SAME component of C, form instead the demand graph on F's bichromatic components: demand the original connection between v's two neighbours and every connection required by the first paragraph of section 5. Its rank rho_p^F also obeys rho_p^F<=|W_p|. The minimum cut lambda_p from section 1 obeys the same bound. These facts are separate charges, so take their MAX, not their sum. The global clean-star theorem is

    sum_(cross-component p) rho_p
      + sum_(same-component p) max(rho_p^F,lambda_p)
      <= |I|-1.                                          (5)

It is stronger than treating each exterior rainbow condition as an independent count. In particular for full clean double wheels of rim lengths 5 and 6, there are 30 cross-component pairs. If D=Q=0 and I=L consists of 24 independent lows with disjoint support relative to v, (5) forces at least SEVEN of the 30 pairs to have rho_p=0. For each such pair, all four special sites are connected in the actual J bichromatic graph, and all seven additional pairs are individually connected there, without any low vertex or any vertex of C. For rim lengths 4 and 7, the analogous number is at least five. A rank-zero demand is not a claim that all ten demands belong to one common J component; only the four special sites necessarily do.

A geometric-palette tradeoff follows when C is the disjoint pair of actual full rims: let b(v) be the foreign-page demand count in (3), and b_F(v) the number among these b(v) pairs already connected in F. Every other foreign demand contributes at least one to the same-rim lambda sum. Equation (5) gives

    sum_cross rho_p + b(v)-b_F(v) <= |I|-1.               (6)

Thus if the cross-rim exterior rank exhausts most of the low budget, most of the necessary foreign-page Kempe traffic must pass exclusively through F. Conversely if that traffic relies on other low vertices, the exterior rank must be small. This is a common criticality/geometric accounting system, without double counting pair paths or vulnerable low vertices.

## 6. Another clean-star consequence: rotation boundary capacity

Let z outside C union {v} have at least one C-neighbour and put S=N(z) intersect C, J0=G-(C union {v}). Use the same proper G-v colouring and all independent successor-cycle rotations. By Agent 3's frozen two-hop theorem, z is frozen in EVERY resulting colouring: every other colour must appear among its neighbours. Its J0-neighbour colours do not change. The colours guaranteed by its C neighbours over every rotation are exactly the original labels in S intersect s(S) (rotating the cycle containing a label tests its presence at the predecessor). Consequently

    d_(J0)(z) >= 10-|S intersect s(S)|,
    |S minus s(S)| <= d_G(z)-10.                         (7)

The left side of the second inequality is the number of non-full runs of S along the directed cycles of s. This works also when z is low; no disjoint-support premise is needed in this section. In particular a degree-12 exterior z can have at most two runs. If its C neighbours form an independent set, S intersect s(S) is empty and all ten other colours already occur on its J0 neighbours. For a degree-12 z with exactly two nonadjacent C neighbours, the ten J0 neighbours are rainbow in every proper G-v colouring, so each is frozen against a single recolouring: changing a unique colour would violate (7) in the resulting colouring. The same conclusion holds for a degree-11 z with one C neighbour. This pushes the two-hop condition one layer farther in these precise cases; it does not assert universal freezing at arbitrary distances.

## 7. Limits and follow-up

The earlier isolated-defect construction has full triangle-free double wheels, independent separated lows, D=Q=0 and small clique number. It is nevertheless colourable and fails actual criticality; Agent 4's subsequent batch and clean-fan results already give explicit reductions for that family. Our new constraints are universal in actual critical graphs and apply to that structural regime, but no claim is made that an arbitrary colouring of that noncritical family violates (5), nor that every colourable graph must do so. In particular a colouring of G-v with the unique lock may not exist for a colourable control.

The main remaining obstacle is to force sufficiently large exterior rank for SOME clean low seed in SOME proper G-v colouring, or a direct contradiction from the small-rank alternative. Low degree and planarity alone do not bound lengths of bichromatic paths in J, and the two pages do not share a planar embedding. We have not proved clean full-wheel seeds unavoidable at arbitrary D,Q. The (3,8) split has a triangular rim and is not clean; t=1 and dirty rims require other reductions. Equation (5) is conditional on actual clean v and disjoint support relative to I; (1)-(3) and the general matching model do not need those extra hypotheses.

Agent 3 can implement the exact parity and rank checks, including recomputation after a first swap; Agent 4 can compare low-seed free closure packing with rank-zero exterior demands. A possible next step is to use Agent 3's local arc/triangle-excess theorem to cover dirty rims and derive a common budget for clean-star rank. No finite search or unchecked solver outcome is claimed as a proof of universal 11-colourability. No heavy computation was launched.
