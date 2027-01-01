# Joint three-colour optimum: actual 9-critical residual, owner saturation and shared escape budget

1 Jan 2027, 19:25 UK. **Universal bound remains12.** Direct arbitrary-order obligation: join the three-palette optimizer to actual residual criticality, not just degree reduction, and use the original two pages to force a shared supply of low exchanges without disjoint critical escape. No BK needed for results below: in an assumed counterexample, deletion of ANY three disjoint independent sets leaves a non8-colourable remainder. Arbitrary H and no size bound.

## 1. Actual 9-critical residual density

Use the global joint optimum of GLOBAL_JOINT_THREE_PALETTE_HIGH_STAR: S_i=A_i union J_i (high/low), i=1,2,3, primary maximize q(A), secondary minimize exterior residual high excess E, tertiary maximize |S|. Every vertex in R=G-S sees every S_i. R cannot be 8-colourable, since restore S_i as three colours. It contains an induced vertex-minimal non8 graph K, hence an actual 9-critical K. Let U be union of ALL such cores of this SAME R, W=R-U, which is 8-colourable.

For v in K put t=d_S(v)>=3, z=d_{R-K}(v), so d_K=d_G-t-z>=8. Every original d11 v in K has t=3,z=0, d_K=8 and exactly one neighbour in each palette. For original d12, either t=3,z=0 gives d_K=9, or d_K=8. In the former case v is closed (all non-S neighbours retained in K) and has one owner per palette. In latter cases t=3,z=1 or t=4,z=0; we ignore the latter possible singleton moves for a conservative budget.

Let p_K count original d12 vertices of the former type; l_K=#original d11 in K; h_K=#original high in K; Q_K=sum original q over its highs. Then
    sum_{v in K}(d_K(v)-8) <= p_K+Q_K+h_K.
Kostochka–Yancey for k=9 gives 2e(K)>= (35/4)|K|-27/4. Thus
    p_K >= (3/4)|K|-27/4-Q_K-h_K.
There are at least l_K+p_K actual CLOSED LOW vertices with precisely three singleton owners, one in each S_i, from every actual K (or original high excess pays the bound). Let C be union of those closed low candidates from ALL cores in this same R. Every x in C has three actual singleton owner incidences. We will not presume all owners are low.

## 2. Exact low-owner saturation in the joint optimum

Let x in C, and let y be its unique owner in S_i, with y original low (d11 or d12). Then y MUST have a neighbour in EACH of the other two classes S_j. Otherwise move y from S_i into the class it misses, place x into S_i. All three independent sets remain independent because x had exactly one neighbour y in S_i. High selection A unchanged (x,y low); S enlarged by x, so exterior high excess E cannot increase. If it decreases, contradict secondary optimum; if unchanged, contradict tertiary max |S|. This holds for EVERY such singleton low-owner incidence, in one common joint optimum. It does not require pretending S_i alone is maximum independent.

Consequently the genuine singleton swap S_i'=S_i-y+x (other S_j unchanged) is a three-colourable deleted set, preserving primary high weight (secondary may worsen, but residual must still contain 9-critical graph). New exterior owner y has at least three original neighbours removed in S': x plus two other-class contacts. Therefore its new residual degree is at most8 for original d11, or9 for original d12. This is actual degree saturation, not a guess based on original degree.

## 3. Two-page budget for disjoint critical returns across ALL low owners

Choose one such singleton low owner y of candidate x and swap. Every 9-critical K' of new residual which is disjoint from ENTIRE U must lie in W union {y}. Since W is 8-colourable, it includes y and needs at least 8 W-neighbours of y. Define unsafe low owners B to be distinct original low y with at least one such C-incidence and d_W(y)>=8; safe owners d_W(y)<=7 genuinely defeat all disjoint-to-U replacement cores upon any of their singleton exchanges. (This does NOT prove a swap reduces E or yields an overlap contradiction.)

For every y in B, section2 forces >=2 contacts in other two S classes. As W,U,S are disjoint and y in S, 
    d_U(y) <= d_G(y)-8-2,
so <=1 if d11 and <=2 if d12. All C incidences of y are actual U-neighbours. In particular original d11 unsafe y can pay only ONE candidate (whether or not it would actually generate a disjoint return).

The set B can span all THREE palettes; it need not itself be independent. Nevertheless the graph consisting ONLY of B-W edges is bipartite and biplanar on disjoint sides, so in each page its edge count <=2(|B|+|W|)-4 for B nonempty (|W|>=8). Hence

    8|B| <= e_G(B,W) <= 4(|B|+|W|)-8,
    |B| <= |W|-2.

Summing original low unsafe-owner incidences over ALL C and all palettes, without double counting owners across multiple cores, yields

    **#unsafe low owner incidences <= 2|W|-4-|B intersect L| if B nonempty, <=2|W| always.**

Thus any singleton low owner incidence outside this concrete single budget is guaranteed to have a swap with no disjoint-to-U return. This is stronger than the earlier two-palette-style 10-neighbour threshold in a different one-independent-set residual: here eight neighbours are necessary, AND owner saturation has already reserved two distinct coloured contacts, giving the same original 1/2 low-vertex incidence capacities and a whole-three-palette joint budget.

## 4. Actual safe-incidence supply or explicit global opposing inequality

All candidates C have exactly three owner incidences. Those whose owner is high are paid at most sum_{a in A} d_G(a)=12|A|+Q_A (all A disjoint original high; this is crude but unconditional). Hence if F counts safe singleton LOW OWNER incidences over the original C (could be multiple per candidate), then
    F >= 3|C| - 12|A| - Q_A - 2|W|.
For EVERY actual K,
    F >=3l_K+(9/4)|K|-81/4-3Q_K-3h_K-12|A|-Q_A-2|W|.
Original A,K disjoint, so 3Q_K+Q_A<=3Q; Euler |L|=Q+D,D>=24, gives

    **F >= (9/4)|K| - 3h_K - 12|A| -3|L minus K|-2|W|+3D-81/4.**

For any family of mutually vertex-disjoint actual old cores, sum k,l,h,Q over that family and multiply 81/4 by number of cores. The original high owner and unsafe low owner budgets stay single, do not get multiplied by number of cores. No assumed coverage of U by disjoint family. This inequality may be nonpositive and is not asserted to force a safe incidence in every hypothetical G. It is an all-order concrete pressure on original full joint optimizer; high-owner baseline and outside vertices are the explicit unpaid obstacles.

## 5. Return cut rigidity when a low swap has wholly tight overlap

For exact singleton exchange at x,y above, let S0=V(K') intersect (V(K)-{x}), where original K contains x and new K' any actual 9-critical. If nonempty, S0 proper both, each critical cut has at least eight edges by the 8! relative-colour-permutation argument. If every v in S0 was full residual-tight at old K (d_R(v)=d_K(v)=8), then ALL old neighbours in R in K and the only new exterior vertex is y. At every v, min degree8 of K' requires number of neighbours newly supplied by y >= number lost into K-S0. Thus
    8 <= e_K(S0,K-S0) <= e_G(S0,{y} intersect K').
If y original d11, its residual degree after swap <=8 by section2; equality throughout. All eight surviving neighbours of y lie in S0, y in K', and by connectedness K'=S0+y. Therefore |K'|<=|K|, equality iff S0=K-x. The old/new eight cuts have same boundaries, per-vertex exact replacement, and the fixed orientation argument from earlier ten cuts applies at eight colors. S0 rainbow boundary, opposite side mono (y singleton in new cut). More generally same if y d12 but has >=3 original neighbours in other two S classes (residual degree <=8).

This locates the exact wholly-tight return regime for the NEW actual residual 9critical core, not the old 11critical one-independent-set setting. Not every overlap wholly tight, and a return to U may use a different old core instead of K; these are real missing global steps.

## 6. Next obligation

Derive positive F or an alternative global contradiction from the opposing inequality, then show one safe incidence cannot generate any returning 9critical support, including different existing old cores and surplus vertices. Equivalently seek a maximal exchange sequence in the joint optimum with common original budgets, handle secondary E if it changes. No claim that deleting three sets lowers the unrestricted Earth–Moon bound. Universal bound remains12.
