# Macro-Gallai structure without assuming uniform interface weights

30 Dec 2026, 07:44 UTC. **Unconditional all-order extension of MACRO_GALLAI_INTERFACES to arbitrary signed actual profiles**, including opposite-weight neutral edges. Uniformity is now a consequence of an actual nonextendible 2-connected interface at every degree>=3 vertex, not an assumption. This is a new structural global interaction mechanism for arbitrary-size affine free regions, not only clean wheels.

## Setup

Pairwise disjoint induced regions A_i, each with a partial-payment profile space (PARTIAL_PAYMENT_AFFINE_BOOTSTRAP), every physical contact port active in some profile. At most ONE actual edge per pair of regions, simple interaction graph M on region labels. No other chosen cross edges. Full payment at every contact port guaranteed by activity (inactive internal vertices permitted). Fix proper exterior coloring of union. Whenever a region has at least one still-uncolored neighbor region, its contact port has a list-size bonus versus baseline, hence it can be properly colored greedily; if one color pruned and two uncolored neighbor contacts remain, at least one bonus remains, even if both contacts touch one physical vertex. 

At each region i choose a generic linear combination of its actual profiles so coefficient at every contact port nonzero (possible because each port active; avoid finitely many proper linear hyperplanes). Weights h_ij at ports into i from neighbor j are these nonzero INTERNAL p_i coefficients, because single actual contact edge. In a nonextendible patch, for EVERY proper partial coloring of M−i (all other regions colored) the incoming color labels must meet exact affine indicator-vector identity

    sum_(j~i) h_ij e_(color sent j→i) = C_i,

where C_i from actual original augmented lists at active positions of A_i. This follows by partial-payment lock tightness, just as AFFINE_CONNECTOR_CONSTRAINTS; no polynomial coefficient required. Sum of entries of C_i equals sum h_ij (since at least one partial coloring exists by greedy toward i; or sum both sides). Actual extra list at active port beyond contact bonuses already pays whole connected component greedily toward it. Constants interpreted in free real vector space of color indicator vectors; no numeric-label cancellation.

## 1. Nonzero C forces uniform weights, without sign assumption

Assume M 2-connected and entire patch nonextendible. Fix i and any color label c with C_i(c)!=0. For arbitrary neighbor j of i, forbid c on each OTHER neighbor region k at its physical port into i. Color M−i greedily toward j, possible since M−i connected. Pruned region sees both i and a later parent uncolored, so one deletion still leaves a bonus. Last j has i bonus unpruned.

Only j can send c to i. The invariant at i forces j to send c, and h_ij=C_i(c). Since j arbitrary, ALL incident weights equal the same nonzero number a_i. Then the lock is fixed multiset of actual incoming colors of size d_M(i), each coordinate C_i(c)/a_i. The same isolation argument forces it to be rainbow (exactly one of each color). All conclusions of MACRO_GALLAI_INTERFACES §1 concerning uniform neighborhood palette and attainable colors at neighbor ports now hold.

If total sum_j h_ij !=0 then C_i !=0 automatically, hence uniform. Conversely if total sum0, C_i must be identically0 (nonzero coordinate would force equal nonzero weights). A nonzero-total-contact profile at i, if one exists, forces **whole evaluation-row equality** across contact ports: add arbitrary small multiple of any other profile, keeping total and all physical port coefficients nonzero. Result must have equal weights; subtract original uniform profile. Thus for every profile the contact weights equal across ports. If no nonzero-contact-sum profile exists, generic all-nonzero profile is neutral with C_i=0.

## 2. Neutral nonzero ports impossible at macro degree>=3

Suppose i with sum h=0 and C_i=0. In a 2-connected graph M of size>=3, there exist TWO distinct neighbors j1,j2 of i for which deletion of {i,j_k} leaves connected graph: M−i is connected; if it has cutvertices, each endblock must have a neighbor of i in its private interior by 2-connectivity. Two endblocks yield two noncut neighbors j_k. If it has no cutvertex every neighbor qualifies (including the two-vertex case). This elementary fact is all connectivity needed.

Fix such j, choose ANY k≠j among i's neighbors. Precolor region j from its augmented lists (has uncolored contact bonus), and let c be its color sent into i. Forbid c at the port into i of every other neighbor EXCEPT k. Now M−{i,j} connected. Color it greedily toward k leaving i uncolored. Pruned vertices have both i and a later parent uncolored, final k has i bonus unpruned. Therefore incoming c at i occurs at j and at most k. The zero-vector lock forces k also send c and h_ik=−h_ij, because h_ij≠0. This holds for EVERY k≠j.

If degree i>=3, use other qualifying j' and third neighbor k. First j implies h_ij'=h_ik=−h_ij. Then j' implies h_ik=−h_ij'=h_ij, contradiction. Thus **neutral generic nonzero contact possible only for degree2 vertex**, with its two weights opposite and C_i=0. In combination with §1, at every macro degree>=3 the whole contact profile rows must be uniform (since if all profiles summed to zero, generic nonzero profile impossible).

## 3. Every 2-connected nonextendible interface is a clique OR cycle

Use the same Brooks/Lovasz structural fact in MACRO_GALLAI_INTERFACES: if 2-connected M neither clique nor cycle, there are nonadjacent j,k sharing neighbor i with M−{j,k} connected. 
- If i uniform, §1 isolation/rainbow palette guarantees j,k each can independently attain some SAME desired color at their ports to i. Precolor them (anticomplete), then greedy remaining towards i. Duplicate incoming color violates rainbow lock, extends i.
- If i neutral, its degree=2 by §2. Each neighbor j,k can attain >=2 colors at its port into i in proper augmented internal coloring: forbid one prescribed label there, still at least one bonus because each macro vertex has degree>=2. Choose j,k independently sending DIFFERENT colors. Greedy remaining toward i as before. Neutral zero equation requires same color for the two opposite weights, violated. Extends i.

Thus clique or cycle, with cliques of order>=4 automatically uniform rows. For clique blocks apply MACRO_GALLAI_INTERFACES common-palette/state theorem: all ports in each region must always equal, so adjacent physical ports refute. Triangle clique covered by cycle analysis below.

## 4. Complete mixed-cycle parity classification

Let M cycle. Every region has exactly two physical ports (possibly same vertex), full payment there. Choose generic nonzero weights. If nonneutral (uniform) its affine forbidden incoming pairs are at most the two orders of a fixed rainbow pair {c,d}; if neutral, C_i=0 and opposite weights, forbidden incoming colors must be equal. Here 'forbidden' means actual region cannot extend after deleting incoming labels, not merely affine necessary equation.

For nonextendible cycle, each region must have at least TWO actual forbidden incoming ordered pairs. If zero/one, precolor one neighbor to send a different label from the one bad coordinate (port attains>=2), then greedily color remaining path toward i, i pays. All actual forbidden pairs form a matching (each coordinate determines other by nonzero weight). Each proper internal port tuple of the region (augmented lists) must conflict with every forbidden pair: if avoids both coordinates of a pair, it colors region after those incoming labels forbidden. A tuple can conflict with at most two pairs of a matching. Hence EXACTLY two actual forbidden pairs (a1,b1),(a2,b2), distinct first and second coordinates, and internal port domain contained in the two crossed tuples (a1,b2),(a2,b1). Both attained because each coordinate projection>=2.

Consequences:
* uniform region: the two forbidden orders are (c,d),(d,c), c!=d, so its two internal states send (c,c) or (d,d). Same-color ports.
* neutral region: bad pairs (c,c),(d,d); internal states (c,d) or (d,c). **Opposite-color ports.** If both physical ports coincide, such neutral already impossible (also their weights would be identical, not opposite).

At any interface edge, if palettes of its two endpoints differ, precolor a state at one sending color absent from other's projection, color remaining path toward latter, which retains at least one state because only other neighbor forbids at most one. Thus all two-color palettes coincide across cycle (within each region the two projections are same pair by above). Index left-port colors as bits. A uniform region has right=left, so next left must flip; neutral has right opposite left, so next left same. A consistent cycle assignment exists iff NUMBER OF UNIFORM REGIONS is EVEN. Hence nonextendible cycle necessarily has ODD number of uniform regions, and exact two-state palette locks everywhere. This recovers even-uniform-cycle payment and generalizes it to signed mixtures; do NOT claim all even mixed cycles reducible, an odd count of uniform regions can obstruct. All-neutral cycles reduce.

## 5. All-order interaction payoff and limits

For arbitrary chosen family of disjoint partial-payment regions with every cross port active, single contacts, in hypothetical minimum G, every induced 2-connected block of interaction M must be clique or cycle. Cliques >=4 fully uniform and ports monochromatic (thus adjacent port obstruction); mixed cycles need odd uniform count and precise two-state locks. If no neutral degrees (e.g. each region has nonzero interface sum for some profile at every relevant block), ordinary macro-Gallai forest follows, odd cycles only. We need not assume uniform contact coefficients in advance. This can use arbitrary-size free regions grown by AT with inactive internal positions, as long as all INTERFACE contact positions active. Multiple physical edges between a region pair need separate composition theorem; choosing subset of blocks may change contact sums and terminal activity, verify per block.

This is a strict generalization of the previous uniform-macro result. It classifies unavoidable interactions IF a suitable disjoint region family packs densely enough. No proof yet of such occurrence in arbitrary high graph, nor every contact active. Universal upper bound remains12.

## 6. Arbitrary multiplicities and profile-vector subset-sum obstruction

The isolation argument §§1–2 also gives a useful stricter interface criterion WITHOUT single physical edge assumption. Allow arbitrary multiple actual contacts between region labels (M records adjacency, still 2-connected simple underlying graph). Require every physical contact port active. Take the ENTIRE profile space of i, write evaluation row a_v at each internal contact position v (vector in dual space). For neighbor j let S_ij be the finite set of vector subset sums of the rows for ALL physical i-to-j edges, each contact counted once (same internal vertex may occur multiple times; if external ports coincide, true attainable sums are a subset, so using all subsets is safe). Includes 0. Before coloring neighboring regions the affine locked constant C_i is a vector per color in the same dual space, with sum over colors equal total row sum over all i-to-neighbor edges.

For any color c and ANY neighbor j, forbid c at *every physical port into i* of all OTHER neighbor regions k. This removes at most one bonus per affected physical vertex, hence at most the number of k-to-i edges there. Color M−i towards j: pruned regions each also retain an extra physical parent contact, so colorable even after removing all those labels (all contact ports active); final j retains edges into i unpruned. In any nonextendible lock, color c arrives only from j, so its weighted vector contribution must be some subset of j's port rows. Therefore

    C_i(c) ∈ intersection_(j∼i) S_ij        for EVERY palette label c.    (SS)

In particular if the total row sum at i is a nonzero vector and the common subset-sum intersection is {0}, the whole region union extends. This is a sign-independent exact all-order multiedge test; no graph polynomial cancellation. It is stronger than comparing total signs, and exploits dual profile coordinates (e.g. disjoint parity-only wheel ports may have no common nonzero vector subset sum even if scalar aggregate signs agree). Can compute S_ij by finite local contact counts but number/size of regions and macro graph are arbitrary.

If one j has precisely ONE contact with nonzero row a, the intersection contains at most {0,a}. In nonextendible lock each nonzero C_i(c)=a, so total row sum must be integer r*a, 1<=r<=11 if nonzero. Moreover each neighbor must have a subset of port rows summing to a, and j's port attains every one of those r labels by the isolation construction. This relates high-dimensional profile/effective degree budget across arbitrary multi-contact interfaces.

### Neutral multiedge condition

If common intersection zero, or otherwise C_i identically zero, let j be a neighbor such that M−{i,j} connected. Precolor region j using any proper augmented coloring. If sum of its contact rows into i nonzero, at least one color c has nonzero vector contribution b_j(c) (subset sum). For every other k, prune c at all i-ports of neighbors except j,k, then color M−{i,j} towards k. Locked C_i(c)=0 forces −b_j(c)∈S_ik. Thus nonzero total row sum from a nonseparating j at a neutral region requires sign-opposite subset sum available from EVERY other neighbor k. If S_ij ∩ (−S_ik)={0} for some such k, immediate contradiction. This extends the degree>=3 neutral impossibility to many multi-edge patterns, but does not prove it for all multiplicities (neutral tuples can cancel within one neighbor). No general multi-edge macro classification claimed.

## Parity audit

[verify_mixed_macro_cycles.js](verify_mixed_macro_cycles.js) and [mixed_macro_cycle_audit.json](mixed_macro_cycle_audit.json) exhaust all 32,760 uniform/neutral words of lengths 3–14, compose exact Boolean state-transition matrices, check nonzero trace iff number of uniform regions even. Every pattern passed. The parity proof itself applies arbitrary length (two-state permutation composition), no finite order frontier.
