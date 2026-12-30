# Saturated reserved-color orbit forces a high clique (new all-order Δ13 result)

30 Dec 2026 12:27 UTC. This is a structural theorem for arbitrary graph order and arbitrary maximum degree. **In particular every biplanar graph of maximum degree at most 13 whose vertices of degree 13 contain no K4 is 11-colorable, conditional on the owner's BK9 assumption.** Unlike the earlier H-three-colorable criterion, H can have arbitrary chromatic number subject to being K4-free. No finite graph-order search, no no-low-K8 theorem needed. This is a restricted but unbounded family, not the full Earth–Moon bound. We give the argument directly; it may overlap known generalized partition results.

## 1. Global seed choice and exact swap

Fix s>=1 and positive vertex weights w. Choose a proper s-colorable induced set S with labeled independent classes I_1,...,I_s maximizing total selected weight, breaking ties by MINIMIZING e(G[S]). R=V−S. This is GLOBAL s-colorable set optimization, not successive independent-set optimization. Every R vertex sees every I_j, since otherwise it can be inserted. For any v∈R and j, replacing N(v)∩I_j by v proves sum of those neighbors' weights >=w(v).

Call v saturated if |N(v)∩S|=s. There is exactly one neighbor u_j in each selected class; each w(u_j)>=w(v). If w(u_j)=w(v), swap v into I_j and u_j out. Before the swap, u_j sees EVERY other selected color: otherwise move u_j to a missing color and add v to I_j, increasing selected weight (u_j is v's only I_j-neighbor). Let m=|N(u_j)∩(S−I_j)|≥s−1. Change in selected internal edges is exactly (s−1)−m (v has s−1 selected neighbors after removal of u_j). The optimum requires m≤s−1, hence m=s−1. New state is another global optimum, and u_j is saturated (one neighbor in each other selected class plus v in I_j). This uses e(S), not e(R), so original degrees of v,u_j need NOT agree.

## 2. Reachable orbit

Start with a saturated v of weight a. Allow arbitrary-length sequences of equal-weight swaps from §1, with the vacancy initially v and moving to u_j. Only one initially unselected vertex changes membership: at any step all initially selected vertices stay selected except the current vacancy (if it differs from initial v). Other initially unselected vertices never move.

Let O be ALL vertices that can become this moving vacancy. O is connected, all weights equal a, and O−{current vacancy} is selected in every reachable state. All originally selected vertices outside O remain selected, colors fixed. For x∈O, choose any state where x vacant. Any neighbor of x in the fixed exterior selected set has weight STRICTLY GREATER than a, since equal weight would allow movement to that neighbor (and smaller violates weight optimum). These b(x) exterior selected neighbors have distinct colors since x saturated. Every other selected neighbor of x belongs to O, and every O neighbor is selected now. Thus

    d_{G[O]}(x)=s−b(x),
    available list L(x) = [s] minus colors of fixed exterior selected neighbors,
    |L(x)|=s−b(x)=d_{G[O]}(x).

This list assignment is FIXED throughout the orbit, even though colors within O change. G[O]−x is L-colorable for every x, because x is reachable. G[O] is NOT L-colorable: such a coloring would insert all O with no conflict to selected exterior, increasing total selected weight by a. In particular the standard degree-choosability theorem forces G[O] to be a Gallai tree (each block complete or odd cycle), with the usual canonical degree-list obstruction (singleton zero-list allowed). This is an arbitrary-size exact obstruction, not a guess based on orbit sampling.

## 3. Maximum weight tier: clique/odd cycle, no external selected neighbors

If a is the largest vertex weight, b(x)=0 throughout O. Then G[O] is connected s-regular, (s+1)-chromatic (remove any vertex then add one color), and it has NO neighbor in S−O. By Brooks:
- s=1: O is K2;
- s=2: O is an odd cycle (incl K3);
- s>=3: O is K_(s+1).

In particular choose all original high vertices weight 1+epsilon and all original lows weight 1, 0<epsilon<1. EVERY high vertex of R with exactly s seed neighbors lies in an actual all-high K_(s+1) for s>=3, with all other s members selected, no other selected neighbor incident to ANY clique member. No restriction on overall degree, H cardinality, or connectedness. In any optimum with H K4-free and s=3, EVERY residual high loses at least FOUR neighbors, and EVERY residual low at least THREE.

It is even possible to optimize S only inside H (uniform positive weights) and then extend the seed classes maximally in G, preserving all high losses. In that version every unselected high outside a saturated K4 orbit loses at least four **high** neighbors, not merely four arbitrary neighbors. If H K4-free all unselected highs have that property. High-only version and joint G version are alternative choices: the joint G orbit gives cleaner low contact restrictions.

## 4. New arbitrary-order biplanar result

Suppose G biplanar, maxdegree<=13, and degree-13 vertices induce a K4-free graph. With s=3 above, every survivor degree<=12 has residual degree<=9; every survivor degree13 has residual degree<=9 because it loses>=4. So G−S has maxdegree<=9 and no K9. Owner-assumed BK9 (or Brooks for maxdegree<=8) gives <=8 colors. Add reserved three: 11 colors. **Conditional only on BK9; no graph order or bound on |H|, no H 3-colorability assumption.** This excludes all Δ13 counterexamples with K4-free H, including ones with arbitrary many degree13 vertices.

More generally for arbitrary maxdegree D, uniform high weight and all D-vertices in that tier (or simply working with top-tier weights), if top-degree induced graph K_(s+1)-free for s>=3, a suitable s-colorable S leaves maxdegree<=D−s−1: a survivor of degree D can lose exactly s only if its entire orbit is in top tier and contains a K_(s+1). The maximum-degree result here uses weights largest exactly on degree-D vertices. For arbitrary Δ>=14 this still does not necessarily achieve the final cap9 when s=3. The high-only all-high bound above can be combined with actual variable excess quota q(h)+3.

## 5. Degree-weight tiers and anchors (arbitrary Δ)

More generally assign weight by original degree, strictly increasing on highs. A surviving degree13 vertex with exactly three seed neighbors (the only bad case for degree13) has the orbit in §2, with ALL fixed exterior selected neighbors of higher original degree. If no such anchor, it forces a K4 of degree13 vertices. Thus if degree13 K4-free, every saturated degree13 has a path in its degree13 Gallai orbit to a higher-degree selected anchor. This is a structural reduction, not a proof that higher-degree anchors are sparse enough. It applies also to any weight tier, using the exact list-size equals degree characterization.

## 6. Non-saturated extension at one extra selected neighbor

Assume uniform high weight M>2 (lows weight1), s=3, H K4-free, and use the joint optimum. Every surviving high with exactly four seed neighbors has multiplicities (2,1,1); each singleton is a high and the double contains >=1 high by weight exchange. Swap through any singleton high u. As before u sees both other classes; change in e(S) is 3−m, so m<=3 would NOT follow from min e(S) alone unless comparing properly: v has L−1=3 selected neighbors after swap, so optimum enforces m<=3. If m=2 the new u would have exactly three selected neighbors, impossible by §3. Thus m=3, exchange preserves optimality and vacancy remains a high with four selected neighbors.

Let O be the vacancy orbit via singleton swaps. All exterior selected neighbors are in the one doubly represented class at every vacancy, hence b(x)≤2 and if b>0, their common color is fixed. The induced O is connected, d_O(x)=4−b(x), |L(x)|=3−[b(x)>0], so d_O∈{2,3,4} and |L| equals degree if b=2, degree−1 otherwise. O is L-vertex-critical by reachability and maximum weight exactly as in §2. In high-only uniform optimum both double neighbors are high; same conclusion, no M needed. The degree-list obstruction is now at deficiency one on part of O; Brooks/Gallai alone do NOT classify it. This is a concrete all-order residual graph on the next degree tier, not an instruction to enumerate orders. If b=2 everywhere, O is a cycle and obstruction requires odd length and common 2-list. General degree3/4 vertices with two-/three-lists remain open.

## Status

This proves a new restricted all-order 11-colorability case at maxdegree13, and forces clique/Gallai orbit constraints at arbitrary degrees. The remaining global gap is K4 of highs (even with Δ13) and richer higher-degree cases, especially >1 extra deletion requirement. Universal Earth–Moon upper bound remains12.
