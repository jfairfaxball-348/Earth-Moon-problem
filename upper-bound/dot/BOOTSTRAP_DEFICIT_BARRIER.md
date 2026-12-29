# All-order deficit charge for a terminal bootstrap core

29 Dec 2026 22:50 UTC. **No bound on graph order or number/degrees of high vertices.** This gives a sufficient condition weaker than full avalanche or biplanar quotient: swallowing all but two original degree-11 vertices suffices if the deletion region is connected in both layers. It applies even if the terminal quotient is itself nonbiplanar.

## Setting

Let G be an edge-maximal minimum-order biplanar non-11-colorable graph, with two completed spherical triangulations T_0,T_1. Their edge sets may overlap; let b be the number of shared edges, so

    sum_v (12-d_G(v)) = 24+2b.

Take an independent pair a,b' of neighbors of some root x, identify them to port p, and use arbitrary-size greedy and degree-list bootstrap deletions, keeping p pinned. Write D for the deleted originals (assume x is deleted), P={a,b'}, U for the remaining ordinary vertices. More generally, take t nontrivial disjoint independent groups with p_0 original ports, each port adjacent to some vertex of D; write P for their union. The root/group choices and deletion order may be arbitrary. Assume every vertex in the residual quotient Q has degree at least 11. For a single group, this assumption is justified in a counterexample: if the port has degree ≤10, Q−port is a proper original subgraph and is 11-colorable, then restore the port and D. For several groups, either continue peeling (with fewer surviving groups) or apply the inequality only when all group vertices have degree ≥11.

Put R={u in U: d_G(u)≤12}, H={u in U:d_G(u)≥13}, E_H=sum_{h in H}(d_G(h)−12), and l=#{u in U:d_G(u)=11}. Write h_* for the number of high vertices in U with a D neighbor. Every r in R has at most one neighbor in D; if d_G(r)=11 it has none. For every h in H, d_D(h)≤d_G(h)−11. These follow just by counting lost neighbors, with any duplicate port identification reducing degree further.

Let C_i be the number of components of the induced T_i[D]. Let q_i be the number of faces of T_i[D] containing at least one vertex outside D. Define C=C_0+C_1, q=q_0+q_1. Let s_D count shared edges internal to D, s_B shared cut edges from D to H∪P. Let c be the number of **saturated exterior links** among vertices of H∪P, over both layers: a link is saturated when all its layer neighbors belong to D. Let w=e_G(D,R).

## Inequality (all orders)

Under these hypotheses:

    w+h_* ≤ l + 10 p_0 − 11 t + 6(C−2) + 2c − 6q
              −2(b−s_D−s_B).                         (1)

In particular the last term is nonpositive. Since there are at least two exterior vertices (the pair), in each layer 6q_i−2c_i ≥6, where c_i counts its saturated links. Consequently

    w+h_* ≤ l + 10 p_0 − 11 t −12 + 6(C−2).          (2)

For a single pair p_0=2,t=1:

    **w+h_* ≤ l −3 + 6(C−2).**                       (3)

Thus if D is connected in both planar layers (C=2), and at most two original degree-11 vertices survive outside the group (l≤2), the quotient cannot have minimum degree 11. The preceding port argument then proves the original graph 11-colorable. Even if l≥3, (3) requires l≥w+h_*+3. It is a global charge obstruction, not an assumption that all lows were activated.

## Proof

In each layer let n_D=|D|, m_i=e(T_i[D]), and M_i be the number of facial triangles of T_i with exactly two D vertices. Every such face has its outside apex in B=H∪P: an R apex would have two deleted neighbors, impossible.

Let T_i^D be the number of facial triangles of the full layer all of whose vertices are in D. Counting sides of internal edges gives M_i=2m_i−3T_i^D. Euler for the possibly disconnected embedded subgraph gives its number of faces f_i=m_i−n_D+C_i+1. Every all-D face of the full triangulation is an unoccupied face of this subgraph, so T_i^D≤f_i−q_i. Thus

    M_i≥3n_D−m_i−3C_i−3+3q_i.

This remains true for singleton components and repeated boundary walks. Summing, using m_0+m_1=e_G(D)+s_D and delta_D=sum_{v∈D}(12−d_G(v)),

    2(M_0+M_1)≥delta_D + e_G(D,B)+w
                       −2s_D−6C−12+6q.             (4)

For an outside apex v∈B, put j_i(v)=|N_{T_i}(v)∩D|, r(v)=#{i:j_i(v)>0}. In its cyclic link, the number of consecutive D-D edges is at most j_i(v)−1 when 0<j_i(v)<d_{T_i}(v), and at most j_i(v) when the entire link is in D. Hence, writing r=sum_{v∈B}r(v),

    M_0+M_1 ≤ e_G(D,B)+s_B−r+c.                    (5)

Combine (4),(5):

    delta_D+w ≤ e_G(D,B)+2s_B+2s_D−2r+2c+6C+12−6q.

For each h∈H touching D, d_D(h)−2r(h)≤d_G(h)−13=E_h−1. If h does not touch D, 0≤E_h. Thus all highs contribute at most E_H−h_*. For the original ports, there are no loops after grouping, and t quotient group vertices have total degree at least 11t. The total number of exterior-original port incidences (counting edges between original ports twice) retained in the quotient is at least that total quotient degree. Therefore

    e_G(D,P)≤sum_{v∈P}d_G(v)−11t
           =12p_0−delta_P−11t,

where delta_P=sum_P(12−d_G); this does NOT require the original ports to be low. Each port has a D neighbor, so sum_P r(v)≥p_0. Thus all ports contribute at most 10p_0−delta_P−11t.

Finally delta_D=24+2b+E_H−l−delta_P. Substitution and cancellation gives (1). To check the occupied-face bound: a saturated exterior vertex's link cycle lies in T_i[D], and the open disk consisting of its incident triangular faces contains only that exterior vertex; this is a distinct occupied face of T_i[D]. So c_i≤q_i. If q_i=1, c_i cannot be 1, since P has at least two exterior vertices and the unique occupied face would contain exactly one. Thus 6q_i−2c_i≥6 for q_i=1, and ≥8 for q_i≥2. This proves (2) and (3).

## Scope and next target

The charge is the main new payoff of unbounded bootstrap: it cancels **all** surviving high excess and all shared-edge budget, rather than making a fixed-high or fixed-order assumption. Need prove an appropriate grouping and deletion region D exists in a genuine minimal counterexample. Connectivity in both layers is essential to the strongest form; if it fails, (1) retains an explicit price of six per additional layer component. A possible next approach is to combine many seed roots without multiplying the number of original ports, or prove the terminal low Gallai boundary forces C or l down. No universal occurrence theorem yet. The earlier fixed controls all swallow essentially the whole graph and are calibration, not evidence of global unavoidability by themselves.

## Weighted version: link to globally lightest defect

Use positive weights c_v with normalized load sum_{u in N(v)} c_u/(c_u+c_v)<6, as in [WEIGHTED_DEFECT_DEGREE11.md](WEIGHTED_DEFECT_DEGREE11.md). Define W_R=sum_{uv, u∈D,v∈R} c_v/(c_u+c_v) and I_B=sum_{uv,u∈D,v∈B} c_u/(c_u+c_v). Summing loads over D, internal edges contribute one and B cut edges contribute e_G(D,B)−I_B. Hence 6|D|−e_G(D)>W_R+e_G(D,B)−I_B. Insert this strict bound into the same facial inequality (before multiplying by 2) and combine the upper bound (5):

    W_R < I_B + s_D+s_B − r + c + 3C+6−3q.

If D is connected in both layers, 3q−c≥6 (as above), giving W_R < I_B−r+6+s_D+s_B. This bounds each contacted high's contribution I_h−r(h) by less than 5 irrespective of its degree, rather than d(h)−13. It may strengthen the raw deficit inequality for very high hubs. If D is a weight sublevel set, W_R≥e_G(D,R)/2. No assertion that an activation necessarily forms a sublevel set.

## Fixed-control algebra audit

`probe_deficit_barrier.py` independently checks simplified (3) on every single-pair ordinary threshold closure of the six existing adversarial inputs. For tbA and p78bar, 1056 terminal minimum-degree-11 quotients each, of which 792 each have D connected both layers; smallest computed margin 9 in both. In adv_s11, 1540 low-port terminals, 7 min-degree-11 terminals (all connected in both), min margin25; adv_s17 1522 low-port, 11 min-degree-11 (all connected in both), min margin23; m89c 2244 low-port terminals, no min-degree-11; m89d 2151 low-port, no min-degree-11. Every tested applicable inequality agreed. This checks the algebra on the fixed controls, not the occurrence theorem or arbitrary-order proof.

## Critical core density version (one group)

Instead of the entire terminal quotient, take an induced vertex-minimal non-11-colorable subgraph F of it, and update D to be ALL original vertices omitted from F (excluding the two ports if merged port p belongs to F). In a minimum counterexample p must belong to F; otherwise proper original subgraph colorable. Thus F is 12-chromatic (F−p is original biplanar and 11-colorable). One may take a spanning edge-critical subgraph to apply critical density. Let W=V(G)−D be its ordinary vertices plus both original ports, N=|F|, rho(W)=6|W|−e_G(W), w=cut(D,R) as above, r=number of outside barrier vertex/layer contacts, and u=b−s_D−s_B≥0. This is only a counting argument, so the enlarged D need not have a restoration order for the following inequality.

The same mixed-face count before using degree-excess cancellation gives
    w+r ≤ rho(W)+3C−6−3q+c−u.
Indeed rho(D)+rho(W)=12+b+cut(D,W), substitute in (4)/(5).

For C=2, 3q−c≥6, hence w+r+6≤rho(W). A 12-Ore graph contains K11 avoiding any prescribed vertex (standard Ore induction, see [rStation paper57](https://rstation.ai/problems/earth_moon/papers/57/v1)); impossible for an edge-critical spanning F' of F, since F'−p is an original biplanar graph and K9-free. Thus by the [Kostochka–Yancey non-Ore bound](https://arxiv.org/abs/1408.0846), e(F')≥(65N−43)/11. If dupl denotes the number of duplicated original incidences when a,b are merged within G[W], e_G(W)=e(F)+dupl≥e(F')+dupl and |W|=N+1. Therefore when D is connected in both layers,
    w + r + dupl ≤ (N+43)/11.
Equivalently N≥11(w+r+dupl)−43. This constrains a robust core's low boundary relative to its order (and preserves arbitrary high vertices). It is not by itself a small-cut or expansion contradiction; the next step may use it in a shrinking sequence of abstract cores with tracked ports.
