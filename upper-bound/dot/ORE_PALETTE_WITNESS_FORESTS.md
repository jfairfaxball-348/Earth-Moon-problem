# Ore palette witness forests at arbitrary original order

30 Dec 2026, 14:24 UTC. All-order refinement of HARMONIC_WEIGHTED_PALETTE_BOUND. Uses published Kostochka–Yancey extremal characterization and proper-subset potential, not BK. The unresolved issue is eliminating all witnesses (not bounding the order of the original graph).

## 1. Quotas and exact classification

For positive harmonic weights c_v as in HARMONIC_WEIGHTED_PALETTE_BOUND, minimize the same three-palette potential with quotas

    q_3=13/8, q_4=q_4'=35/16,  q_3+q_4+q_4'=6.

All vertices satisfy their own normalized palette load L_i(v)<q_i. Thus every nonempty vertex subset W in its palette has e(W)<q_i|W|.

Let W be inclusion-minimal not colorable with the palette's 3 or 4 colors. Its chromatic number is k=4 or 5, and there is a spanning k-critical subgraph F of G[W] (edge-minimize without losing chromatic number). Set

    a=(k+1)(k-2)/(2(k-1)), b=k(k-3)/(2(k-1)),
    d=a-q_i.

Published source: Kostochka and Yancey, *A Brooks-type result for sparse critical graphs*, https://arxiv.org/pdf/1408.0846, Theorem 6 (equivalently Theorem 10), and Claim 16. Every k-critical F has e(F)>=a n-b; equality holds precisely for k-Ore graphs. Non-Ore graphs have e(F)>=( (k+1)(k-2)n-y_k )/(2(k-1)), with y_4=2, y_5=4. Every proper nonempty subset I of a k-Ore graph has e(I)<=a(|I|-1).

For k=4, a=5/3, b=2/3, d=1/24. Non-Ore would imply n<8 by the strict quota; n=4 is K4, n=5 impossible (minimum degree3 implies complement matching, which either permits 3 colors or leaves K4), n=6 needs >=10 edges and n=7 needs >=12, both violate strict quota. For k=5, a=9/4,b=5/4,d=1/16. Non-Ore needs e>=9n/4-1/2 (Theorem 6, y_5=4); strict quota gives n<8. At n=5 it is K5; n=6 requires >=13 edges, quota <13.125 permits 13, but min degree4 forces complement matching with two edges at 13, hence 4-colorable. At n=7 non-Ore requires >=16 edges, quota <15.3125 impossible. Therefore F must be Ore in both palettes. (The non-Ore bound for k=5 is 9n/4-1/2, NOT (9n-1)/4.)

For Ore F, d n<b, and n=1 mod(k-1). The only orders and slack s=q_i n-e(F)=b-d n are

    k=4: n=4,7,10,13; s=1/2,3/8,1/4,1/8.
    k=5: n=5,9,13,17; s=15/16,11/16,7/16,3/16.

All s<1, so the induced graph G[W] cannot have even one further edge. It equals F. This is a forced local witness classification for an unbounded graph, not an order search.

## 2. Distinct same-palette witnesses disjoint, sparse inter-witness links

If distinct witnesses X,Y overlap on I, inclusion-minimality makes I proper in each, and Claim 16 gives s(I)=q_i|I|-e(I)>=a-d|I|. But

    0<s(X union Y)<=s(X)+s(Y)-s(I)<=2b-a-d|X union Y|.

For k=4, 2b-a=-1/3. For k=5, 2b-a=1/4, while |X union Y|>=6 and d=1/16. Contradiction in both. Thus all witnesses in any palette are pairwise disjoint.

For any nonempty collection of m witnesses, the number of edges between distinct witnesses is strictly less than their summed s. In the 3-palette, even two witnesses have s sum<=1, so all are anticomplete. In either 4-palette, s<1 so this edge count is <m for every collection; the inter-witness multigraph has no parallel edges or cycle (a cycle has as many edges as nodes). It is an actual forest at arbitrary order. Even if each witness prescribes just TWO possible representatives, an independent representative set exists within that palette: root each tree, choose a root representative, greedily choose each child's representative avoiding the at most one parent edge. Deleting one vertex from every witness makes that palette colorable, because every inclusion-minimal witness is in the classified family. This does not yet allow simultaneous reinsertion into 11 colors.

## 3. Exterior load and proper-cut constraints

Write delta(v)=q_i-L_i(v)>0 for a vertex in palette i. For every witness W, exact edge-load conservation yields

    sum_{v in W} delta(v) + sum_{v in W,u outside W same palette,uv edge} c_u/(c_u+c_v) = s(W).

Consequently each same-palette external edge toward a vertex of at least its inside endpoint's weight costs at least 1/2. No such contact for any 3-palette witness or k=5 witnesses n>=13; at most one for smaller 5-Ore witnesses. The least-weight vertex of any witness has degree internally exactly k-1: each internal neighbor costs at least 1/2, own load<q_i<k/2, and criticality supplies the minimum degree. It cannot have extra same-palette neighbors at equal or higher weight.

For any proper nonempty X subset W, the total internal-W boundary load at X is strictly greater than

    q_i|X|-e(X)-s(W) >= a-b+d(|W|-|X|) = 1+d(|W|-|X|).

Here strictness follows because delta outside X is positive; external palette edges only reduce the possible budget for deficit, and summing the internal W deficits on X uses strictly less than s(W). In particular no cut of a witness can carry normalized load <=1 on either side. For an ordered gap where every weight in X is >=R times every weight outside X, boundary edges each contribute <=1/(1+R), so cut count >1+R. These are bounds on actual rank disparity in a forced local witness.

## 4. Joint optimum additionally restricts cross-palette contact

Define delta_j(v)=q_j-L_j(v) for all palettes j, so delta_i(v)=delta(v)>0 at the assigned palette i. By single exchanges delta_j(v)<=delta(v) for all j. Also sum_j delta_j(v)=6-L(v)>0; with three palettes, delta_j(v)>-2delta(v). Thus moving v to any other palette costs

    M(v,j)=c_v (delta(v)-delta_j(v)) in [0,3 c_v delta(v)).

For an edge uv joining distinct palettes i,j, swapping u and v has change M(u,j)+M(v,i)-2w(uv), because both isolated moves would count that edge while the swap leaves it cross-palette. Optimality implies

    2 c_u c_v/(c_u+c_v) <= M(u,j)+M(v,i) <3(c_u delta(u)+c_v delta(v)).

In particular if u,v are equal weight, delta(u)+delta(v)>1/3. More generally for weights with ratio between 1/R and R, min normalized payment 2/(1+R) gives delta(u)+delta(v)>2/[3(1+R)] (divide by max c, then bound). In the equal-weight subgraph of cross-palette edges among witnesses there can be no edge between two witnesses of summed slack <=1/3, e.g. two 13-vertex 4-Ore witnesses or a 13-vertex 4-Ore and a 17-vertex 5-Ore. For a disjoint matching of such comparable contacts, summing gives an upper bound from the total deficits of the witnesses involved. Arbitrary unequal weights and shared endpoints remain a genuine obstacle.

## Status

The classification, forests, deficit and exchange inequalities are unconditional given hereditary e(X)<6|X|; they hold for arbitrarily large biplanar G. They do not prove the existence of a palette partition with zero witnesses. The next goal is a simultaneous cross-palette exchange or a reinsertion criterion using witness small slack, forest degree, and biplanar constraints. Classification/forest refinement originated in the 14:13 research heartbeat and was independently checked against the primary paper (including correction of the 5-critical non-Ore coefficient).
