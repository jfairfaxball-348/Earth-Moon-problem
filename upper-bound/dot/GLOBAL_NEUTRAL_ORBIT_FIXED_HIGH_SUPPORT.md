# Neutral orbit fixes every surviving high and localizes disjoint core escape

1 Jan 2027, 21:25 UK cycle. **Universal bound remains12.** Direct all-order target: use genuinely reversible neutral swaps in the joint optimum to force first return while charging disjoint escapes to fixed high support. Arbitrary G,H, no graph-order search. Invariance and exchange accounting unconditional. BK9-dependent statements that every actual residual 9-critical core meets T labelled.

## 1. Neutral moves preserve the ENTIRE high-excess profile, and are reversible as unguarded moves

Use joint optimum S=A union low J_i as before. High A fixed, q'(h)=(q+3-d_S(h))_+ for every h outside A, T={q'>0}, E=sum q'. D={h outside A: d_S(h)<=q+3}, guarded low selected B=N(D) intersect (S-A). Swap any exterior original low x with its sole owner y in palette S_i, where y low and UNGUARDED. Removing y cannot increase any q' individually. Adding x cannot increase any q' either. Thus secondary optimum E forces equality at EVERY h, not just the sum. In particular x and y both miss T, and t_S(h) for h in T is unchanged. A fixed, all three optimum objectives unchanged.

Moreover x becomes an UNGUARDED selected low in the new state: if h adjacent x and originally deficient, impossible because x misses T. If h exactly saturated originally, y misses h (unguarded), so adding x makes it oversupplied. If h originally oversupplied, its coverage does not decrease when x adjacent (t change either0 or+1). Thus no neighbour of newly selected x is in the new D. And y outside has x as sole neighbour in S_i, so the reverse swap is again a neutral unguarded swap.

Define the neutral orbit as all joint-optimal states reachable by such swaps. This is an undirected finite exchange graph, and A, T, individual q'(h), each t_S(h) on T, and |S| constant throughout. No claim the entire D or guard set remains fixed. Multiple simultaneously removed unguarded vertices still not automatically neutral.

## 2. Under BK, every critical core in every orbit state must meet the SAME T

Each residual R=G-S has 9-critical induced cores by assumed non11-colourability. Every vertex of R outside T has degree<=9 in R (all low vertices hit all three colours). Under BK9/noK9, **every actual 9-critical residual core in EVERY state of this neutral orbit intersects the fixed T**. Otherwise that core has maximum degree<=9 and is 8-colourable, contradiction.

Consequently any family of pairwise vertex-disjoint actual critical cores selected from arbitrary different states along the orbit has at most |T|<=E members. This is not a finite graph-order enumeration: it is an original excess budget on disjoint escapes through the entire history. A new core disjoint from the entire union of all previously used cores must consume a distinct original surviving high vertex.

## 3. Lexicographic support extremum: disjoint escape requires actually sacrificing old high support

Among all joint-optimal states, choose one maximizing |T intersect U|, where U is the union of ALL actual induced residual 9-critical cores; tie maximize |U|. The T set may vary between arbitrary optimum states, but is FIXED under the neutral moves now examined.

For each t in T intersect U define
    P_t = intersection of V(K) over ALL actual old residual 9-critical cores K containing t.
For every v in U define
    P_v = intersection of V(K) over ALL actual old residual 9-critical cores K containing v.
These families are nonempty; P_v includes v, may be large or even colorable (not assumed critical). For a neutral singleton move x in, y out, any old core missing x remains entirely in new residual. Hence actual supported t can disappear ONLY if x belongs to P_t. More generally define L_x={v in U:x in P_v}. The new core union U' contains U-L_x.

Let T_new=(T intersect U')-U. Maximality of supported count gives exact shared inequality

    |T_new| <= |{t in T intersect U : t notin U'}|
             <= |{t in T intersect U : x in P_t}|.

Conditional BK, any new core disjoint from ENTIRE U contains some t in T_new. Thus if x misses union_{t in T intersect U} P_t, NO such disjoint escape possible. More generally the number of pairwise vertex-disjoint new cores avoiding U is bounded by how many previously supported high vertices can actually lose ALL supports upon deleting x. This is a genuinely common-state replacement bound, independent of the old W-neighbour test.

If x outside U, all old cores survive and T coverage cannot increase. Then by the |U| tie maximization, U' cannot strictly contain U. Therefore **every neutral swap from outside U preserves the entire actual critical-core union U exactly; the returned y cannot belong to any new core.** This is an exact invariant for neutral exchanges wholly outside critical support at the chosen support extremum. Those swaps preserve both extra objectives, so it holds along ANY path of such swaps. No assumption U fixed for swaps starting inside U.

If T coverage is unchanged in COUNT after inside swap, same |U| tie shows |U'-U|<=|L_x|. Thus any disjoint new K' then requires |L_x|>=|V(K')|. If T count drops, no such bound from this lex objective; record that alternative instead of assuming all neutral moves preserve the extra tie-breakers. Further, whenever a high t remains supported and x in P_t, EVERY new core containing t must contain returned y (a core avoiding y would have been an old core containing t avoiding x). This is a localized mandatory-return lemma even if x does not hit all cores.

For every v in P_t with FULL old residual degree8, EVERY old R neighbour of v belongs to P_t (all old cores containing t must contain v and all its neighbours by min degree8). In particular entire connected residual degree8 region touched plus its boundary is forced into P_t. This is an exact all-size structural statement about essential supports, not a bound on their size.

## 4. Stopped frozen histories in the neutral orbit: one paid budget, not graph order

Consider a sequence of neutral singleton swaps x_i into S and low y_i out, starting at any joint optimum, selecting x_i an old closed singleton-per-three-palettes low candidate of actual core K_i, and freezing removed x_i in later S (never return it). While K_i are pairwise vertex-disjoint, each x_i had all original neighbours in then-R retained in K_i; its neighbours outside K_i therefore consist of its THREE original selected-owner contacts only. Across ALL later disjoint cores, each frozen x_i can have at most THREE total neighbours which could be their later singleton candidates. Thus at any stopped such history with r previous disjoint cores, all neutral low-owner incidences blocked by frozen representatives are charged at most 3r in total. Under BK r<=|T|-1<=E-1 when there is an additional disjoint current core, since each core must meet the same T.

If there is a current disjoint core K and NO neutral singleton move from its closed low candidates can avoid the frozen representatives, each candidate's three owner incidences are either high owner, guarded owner, or frozen neutral low owner. Let c_K denote the closed low singleton-per-three candidate count, l_K,h_K,Q_K as before. Previous proved density c_K>=l_K+3|K|/4-27/4-Q_K-h_K. Single-state high owner bound <=12|A|+Q_A, guard budget <=9(Q_{H-A}-E), and frozen bound 3r now give the actual necessary stopped-history inequality

    **3l_K+9|K|/4-81/4-3Q_K-3h_K
        <=12|A|+Q_A+9(Q_{H-A}-E)+3r.**

This does not force a fresh move, but explicitly charges absence of one, not merely the possibility that a sequence stops. No need to impose the support tie-breakers of section3 on this history; they are a separate useful state selection. If no disjoint current core exists after a move, the first-return overlap must be analyzed (previous vertexwise cut bounds apply with their exact hypotheses). Do not assume a returning core meets the immediately previous one or is wholly tight.

## 5. Remaining universal step

Neutral orbit stability now ties every disjoint history to the SAME actual residual high vertices, and disjoint escape at the support extremum must destroy at least equal existing high support. A stopped disjoint history must pay for all unavailable low candidates via one known budget rather than unlimited independent moves. Need prove one of: stopped-history inequality impossible, neutral choices force a wholly tight returning overlap with insufficient contacts, or essential support P_t can be eliminated by original page geometry. None established. Current upper bound remains12.
