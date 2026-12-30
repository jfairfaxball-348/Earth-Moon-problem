# Quadratic frontier cancellation of the two-source defect

29 Dec 2026, 23:58 UTC. Algebraic follow-up to [TWO_SOURCE_DEFECT_FLOW.md](TWO_SOURCE_DEFECT_FLOW.md). The state recurrence has only two units, so its no-sink pending coefficients form a quadratic polynomial on unprocessed vertices. This gives necessary local identities at EVERY reachable prefix/order in a minimum counterexample of arbitrary size.

Force adjacent x11,y12, and let A=N(x)−{y}, B=N(y)−{x}. After processing these two sources and no sinks, the pending polynomial on remaining vertices is

    F = (sum_{u∈A} X_u)(sum_{v∈B} X_v) − e_2({X_v:v∈B}).

Indeed either x's unit goes to y, which must emit two distinct edges (negative sign), or the two sources each emit one (positive). Write F=sum alpha_v X_v² + sum_{u<v} beta_uv X_u X_v.

At a greedily eligible vertex v (current degree≤10), let F=alpha X_v²+X_v L+R and C=N(v) among still unprocessed vertices. If we process without a sink, exact update is
    F' = R − L*(sum_{u∈C}X_u) + alpha*e_2({X_u:u∈C}).
In coefficient notation for w,z≠v:
    alpha'_w = alpha_w − [vw∈E] beta_vw,
    beta'_{wz} = beta_wz − [vw∈E] beta_vz − [vz∈E] beta_vw
                                   + [vw,vz∈E] alpha_v.
The e_2 term, not half a square or ordinary squared substitution, enforces distinct outgoing edges.

If v has current degree≤9 (slack≥1), terminate one unit at v: the remaining linear pending vector is L−alpha sum_C X_u. If v has degree≤8 (slack≥2), terminate both; the coefficient is alpha. Therefore in a minimum counterexample:
* alpha_v=0 at every slack≥2 vertex at any reachable prefix.
* If v eligible slack≥1 and w becomes eligible slack≥1 after deleting v, then beta_vw=alpha_v*[vw∈E]. This follows by choosing sinks v,w.
* For three distinct currently eligible vertices u,v,z with z adjacent to both, process u,v without sinks and then both units at z (which has gained two slack). If uv nonedge, alpha_z−beta_uz−beta_vz+beta_uv=0. If uv edge, alpha_z−beta_vz+beta_uv−alpha_u=0.
* For an induced matching uv,wz of four eligible vertices, process u,w first without sinks, then terminate one at v and one at z. Exact condition beta_vz−beta_uz−beta_vw+beta_uw=0.

For an induced C4 of eligible vertices labeled 0,1,2,3 cyclically, these constraints give beta_02=beta_13=0 and alpha_0+alpha_2=alpha_1+alpha_3. Proof: process opposite vertices 0,2 without sinks; vertices 1,3 then have slack≥2. The two diagonal zero conditions are alpha_1−beta_01−beta_21+beta_02=0 and corresponding for 3. Off-diagonal (terminate one at 1 and 3) becomes beta_13+alpha_0+alpha_2−alpha_1−alpha_3=0. Reverse opposite pairs to get beta_02+alpha_1+alpha_3−alpha_0−alpha_2=0. Sum the wedge conditions centered at 1,3 and centered at 0,2; the edge sums agree, giving 3(alpha_0+alpha_2−alpha_1−alpha_3)=0. Hence the result over integers.

In particular four eligible original low12 common neighbors of x,y that induce C4 would have initial alpha=1, beta=1 on every pair, violating beta_02=0. So that induced common-neighbor pattern cannot occur around the guaranteed low11-low12 weighted-minimum edge. These are necessary cancellation equations on arbitrary large evolving frontiers, not a finite graph order classification.

## Wider induced common-neighbor reductions from unique-palette formula

If two adjacent original low vertices x,y (at least one degree11, both ≤12) have an induced even cycle of original low vertices among their common neighbors, the patch K2 joined to that cycle is uniquely 4-colorable. The two hubs are singleton classes 0,1 and the alternating rim classes are 2,3. The only extra-color pair over the unique4 baseline is m_23=1. In [UNIQUE_PALETTE_PATCH.md](UNIQUE_PALETTE_PATCH.md), choose class reduction counts T=(0,1,2,2), allowed even for both hubs d12 (mark y once and two vertices per rim class once). The exact four-color coefficient table gives K=−2. Hence this is reducible, for **any even cycle length**, without requiring the whole common-neighbor set small.

If the common low neighbor graph contains an induced diamond K4−e and x has original degree11, patch K2∨diamond is uniquely 5-colorable, with class sizes (1,1,1,1,2) (x first, y second, diamond nonadjacent pair last). Every pair-color graph is a tree, so M=0 for r=5. Available class reduction capacities are at least (3,2,2,2,4). Choose the permutation of (0,1,2,3,4) that gives 3 to x, 4 to the double class, 2/1/0 to the other three. Its alternant is nonzero ±1, proving extension by the general unique-palette formula. Thus the low common-neighbor graph of the weighted edge has no induced even cycle or diamond. This does not exclude all odd-cycle/chorded structures or high common neighbors.

These recurrence identities and local consequences can be pursued on the unavoidable weighted edge, combining triangle propagation and criticality. The fixed controls' nonzero certificates do not themselves establish global unavoidability.

## Common-low graph is a P5-free Gallai forest

A direct seven-vertex certificate also excludes K2 joined to an induced P5 of common low vertices when the hubs are x11,y12. Label in order x,y,p0,p1,p2,p3,p4. The graph polynomial oriented earlier→later has coefficient +1 at exponents (5,4,1,1,2,1,1), computed by the exact two-source recurrence with unit sinks p2,p4. Independent edge-subset verification is just a 15-edge product. All exponent caps hold (hub lists at least6,5; endpoint rim lists≥2, internal path lists≥3). This extends by induced subpatch to any common-low graph containing P5. For y11 the same lists are only larger. Hence the low common-neighbor graph of every edge x11-y≤12 in a minimum counterexample has no induced P5, C4 (above), or diamond (above).

By Rubin's standard block lemma (used in proofs of degree-choosability), each 2-connected graph other than a clique or an odd cycle contains an induced even cycle with at most one chord. A cycle of length 4 is C4 or diamond. For length≥6 with at most one chord, exclude one chord endpoint and take five consecutive remaining vertices, giving an induced P5. Therefore the common-low graph is a **Gallai forest**; its only possible odd-cycle blocks beyond triangles are C5 (longer cycles contain P5). A C5 cannot have another block attached, since any adjacent external vertex at a cut vertex followed by three consecutive cycle edges gives an induced P5. Any clique-block component has diameter≤3 (a shortest path of length4 is an induced P5). These are all-order local restrictions on the unavoidable weighted defect, including arbitrary configurations elsewhere. No claim that such restricted common neighbors force a nonadjacent pair or a full repair.
