# Forty-five actual four-critical cores: simultaneous degree and stripping capacities

2 January 2027, 06:25 UK cycle. **Universal upper bound remains 12.** Shift from universal linear rainbow identities to a strictly stronger use of original noncolourability: every pair of labels in the common 10-colouring must support an actual FOUR-critical graph, not merely a pairwise Kempe path. Direct all-order obligation for arbitrary minimum-order edge-maximal biplanar non11 G and unrestricted H: contradict this simultaneous family by original degree/excess, common frozen stripping and terminal geometry. No BK, no graph-order enumeration.

## 1. Every one of the 45 label pairs has a four-critical core through the same edge

Fix the actual minimum-palette P=A+x, x original d11 vacancy, P induces sole edge xy (y=a0), S=G-P. Fix ANY proper 10-colouring f of S. For each unordered pair of distinct labels a,b let
    J_ab=G[P union f^{-1}({a,b})].
This graph is NOT 3-colourable: otherwise combine its 3 colours with the eight unchanged classes of S to colour G with 11. It is 4-colourable (P 2-colourable, pair graph 2-colourable). Choose ANY induced vertex-minimal non3 subgraph K_ab (4-vertex-critical, min degree>=3; a spanning edge-critical subgraph if invoking the standard k-critical density bound). It must contain BOTH x and y and their edge: removing either one leaves P independent and the pair graph bipartite, hence 3-colourable. Further x has precisely three neighbours in J_ab, y and its unique a,b neighbours in S, so ALL are in every K_ab.

This is simultaneously 45 actual four-critical graphs in one actual f, each anchored at the same sole edge. Their overlaps are arbitrary; we do not sum their orders as disjoint vertices or pretend arbitrary Kempe paths are distinct. The construction works for every proper S colouring.

## 2. Pair critical density, and genuine repeat payment even with arbitrary terminal cycles

For one K write p=|K intersect P|, s=|K intersect S|, c=number of connected components of K[S], beta=cycle rank of K[S]. Thus e(K[S])=s-c+beta; c>=1 (x forces its two different-label neighbours). Let
    r_ab(K)=sum_{v in K intersect P}[(d_{K intersect S_a}(v)-1)_+ +(d_{K intersect S_b}(v)-1)_+].
Then e_PS<=2p+r_ab(K). Since every port has degree>=3 in K, with just one internal port edge, e_PS>=3p-2. Hence p<=2+r_ab(K).

The Kostochka–Yancey lower bound for 4-critical graphs (primary source https://arxiv.org/abs/1209.1173, k=4 case) gives 5(p+s)-2<=3e(K)=3+3 e_PS+3(s-c+beta). Therefore
    **2s <= p+3r_ab(K)+5-3c+3beta**
    **|K|<=4+3r_ab(K)+(3/2)beta.**
The second follows p<=2+r, c>=1. By the preceding iterative frozen-strip theorem, ALL cycles of the actual S[a,b] lie in terminal R_*, so beta<=beta(R_*[a,b]). This is an arbitrary-order restriction without enumerating core sizes.

**Even arbitrary pair cycles cannot replace ALL actual repeat-port payment for a non-K4 core.** If r_ab(K)=0, p<=2 so p=2 (x,y) and min degree3 forces each exactly one neighbour of each of a,b. If their two neighbour sets differ, one neighbour of y misses x; recolour that neighbour to third colour3, set x=3, set y to the neighbour's old label, leaving the remaining pair bipartite colouring. This colours K. If they have the same two neighbours u,z and u,z nonadjacent, recolour u,z to3, give x,y colours1,2, leave the other pair vertices in the initial bipartite colouring. Thus K cannot be 4chromatic in either case; the only remaining possibility is K4 (xy and their two adjacent common neighbours), which is the entire vertex-critical K.

Slight further exact refinement, independent of beta: if p=2 and r_ab(K)<=1, then K4 is the only possible K. x already has its two distinct neighbours, so any repeat at y gives at most three S neighbours. If y misses a label, assign that label to y and x=3. If all neighbours of some label at y miss x, recolour them to3, x=3, y that label. Otherwise both root neighbours are common. If they are adjacent K4; if nonadjacent, choose y's colour to be the label it has only ONCE among S (exists by r<=1); recolour both common neighbours to3, use other original label at x, and leave every other pair vertex in its original bipartite colour. This is proper (the possible third y-neighbour has the other label). Hence non-K4 with r=1 necessarily p=3 and the extra port carries the repeat.

In particular let M_x=G[N_S(x) intersect N_S(y)], with k common neighbours. Exactly e(M_x) of the 45 label pairs can admit a K4 core at all; every other pair requires at least one actual repeated port incidence. The biplanar bound on induced {x,y}+common neighbours gives 1+2k+e(M_x)<=6(k+2)-12=6k for k>=1 (for k=0 trivial), so e(M_x)<=4k-1<=39, yielding at least six pair obligations even at maximum overlap. Stronger use actual adjacency/nonedges, not this coarse floor. A fixed repeated label at a port contributes to at most nine distinct pair repeat budgets.

Summing for SAME f, all cores, with r(v)=d_S(v)-10,
    **sum_{a<b} r_ab(K_ab) <= 9 sum_{v in P} r(v),**
    **sum_{a<b}|K_ab| <= 180+27 sum_{v in P}r(v)+(3/2)sum_{a<b} beta(R_*[a,b]).**
Here beta sums actual terminal cycle ranks, not guessed carrier lengths. Pair membership is not disjoint in G but each colour-label contribution is capped by its nine pairs.

## 3. Forced 3-degree strips and mandatory root-neighbour propagation

Use the entire frozen stripping sequence R_i with clique vertices of degree9, and terminal R_*; proper colouring f restricts to all. For v in S with f(v)=b, write t(v)=d_P(v), e_a(v)=# earlier-stripped neighbours of colour a (if v is terminal, all stripped are earlier), and d^{cur}_a(v)=# neighbours of label a in the graph at v's stripping, or final R_* if terminal. For any a!=b,
    d_{J_ab}(v)= t(v)+e_a(v)+d^{cur}_a(v).
If v was stripped, d^{cur}_a(v)=1 for EVERY a!=b (universally frozen d9), and t+sum_a e_a=d_G(v)-9 exactly. To be in actual K_ab it therefore needs t+e_a>=2.

Consequences throughout arbitrary stripping depth:
* Original d11 stripped vertices have exactly two earlier contacts in total (including P). Any included in any pair core have degree exactly3 in J_ab; **BOTH earlier contacts and the unique current opposite-label neighbour must be included in that core**. For t=2 they may occur in nine pairs; t=1, only the one pair determined by their earlier S neighbour's colour; t=0, at most one pair, and none if the two earlier labels differ.
* Original d12 stripped vertices have three earlier contacts. If t=1, they are eligible in at most two pairs (one per earlier S label); if t=0 at most one pair (two repeated earlier S labels needed); t>=2 no pair-count restriction. General t<2 total eligibility <=min(9,floor((d_G-9-t)/(2-t))). This is an actual necessary condition on EVERY selected 4critical core and never assumes all eligible vertices occur.
* For an actual global root, define W= N_S(x) intersect B_0 intersect {original degree11}. Each w in W has exactly two P contacts (one x), all nine S neighbours distinct other labels and degree3 in each J_{f(w),a}. Since x forces w into all nine relevant pair cores, it forces **ALL nine S neighbours of w into their corresponding actual pair cores**, including the unique current neighbour from each label. This is mandatory original-vertex inclusion, not only a two-colour path.

In particular let z in a LATER stripped layer adjacent to k vertices of W. Their colours are all distinct (x rainbow). Each imposes z in a distinct pair K_{f(w),f(z)}. Since they are earlier S contacts, the common eligibility condition gives
    **max(1,2-t(z))*k <= d_G(z)-9-t(z).**
For original d11 later vertices at most ONE W contact whatever t; for original d12 with t=0 at most ONE, with t=1 at most TWO. Later terminal vertices have analogous exact mandatory inequalities t+e_a+d^{R_*}_a>=3 for each required W label a. This charges actual separate channels at the same original vertex, not a presumed independent family of paths. There is no assumption W nonempty.

## 4. Common high-in-pair budget with exact repeat dependence

For any 4critical K, the same KY inequality gives
    sum_{v in K}(d_K(v)-3) >= (|K|-4)/3.
Sum upper capacities across all pairs for SAME f: use d_K<=d_J and only positive part, no duplicate accounting across five different states. For a port v with original repeats delta_a=d_{S_a}(v)-1>=0, r=sum delta, indicator epsilon=1 for endpoints x,y, else0,
    d_{J_ab}(v)-3=delta_a+delta_b+epsilon-1.
Let k(v) be #labels with positive delta. The exact total positive capacity over 45 pairs is
    Pcost(v)=9r(v) for endpoints,
    Pcost(v)=9r(v)-[45-binom(10-k(v),2)] for isolated ports.
Every isolated port has r>=1 (original min degree11); hence Pcost(v)<=9(d_G(v)-11). For isolated original d11 it is ZERO (all included degrees exactly3). For isolated original d12 it is at most9 (one triple label) or exactly1 (two repeated labels). x has zero.

For v in S of label b, with t and e_a as above define
    Ucost(v)=sum_{a!=b}(t(v)+e_a(v)-2)_+.
At a stripped vertex, this is EXACT total positive degree surplus over3 in all pair graphs containing it. Original d11 stripped has Ucost=0. Original d12 stripped with t<=2 has Ucost<=1; if t=3 it may be9. More generally for t<=2, Ucost<=max(0,t+sum_a e_a-2) (if any positive term, at least one copy of threshold 2-t is subtracted), and for t>2 Ucost=9(t-2)+sum e_a. This is a real original-incidence capacity, not charging every colour separately.

At terminal R_* vertex v, r_a^*=(d_a^{R_*}(v)-1)_+, whose sum equals rep_*(v) (actual repeated contacts across neighbour colours). Since d_a^{R_*}<=1+r_a^*, total positive pair surplus <=Ucost(v)+rep_*(v). If a terminal original d11 vertex is universally frozen in R_* then d_R*>=10 and t+sum e<=1, so its Ucost=0 (any surplus paid only by repeats in terminal).

Therefore the entire family necessarily satisfies
    **sum_{a<b} (|K_ab|-4)/3
       <= sum_{v in P} Pcost(v) + sum_{v in S} Ucost(v)
          + sum_{v in R_*} rep_*(v).**
All high-degree surplus within the 45 actual cores is paid by one exact original vertex budget plus terminal repeated-colour incidence. No original d11 stripped vertex or original d11 port can pay a high-in-pair surplus. Many degree12 vertices and terminal repeats may still be available; no direct bound by Q alone is proved.

## 5. Remaining all-order contradiction

This is a stronger global target than universal rainbow or pair-connectivity alone: EVERY pair must have an actual 4critical graph anchored to xy, with mandatory propagation at all originally tight stripped vertices, exact repeated-port requirements for every non-K4, and a common high-surplus budget after stripping. Need use both planar pages and original L-Q>=24 to violate these simultaneous constraints, or derive a different direct global contradiction. Do not assume the residual pair graph is a forest, that the 45 cores are disjoint, or that many W contacts are unavoidable. Original colourable structural controls that only force pairwise Kempe connections do not establish the actual 4critical-family requirement. Universal upper bound unchanged.
