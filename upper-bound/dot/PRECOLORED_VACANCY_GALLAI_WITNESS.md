# Fixed high-color reserves: every bad vacancy moves through a degree-three Gallai witness

30 Dec 2026. Arbitrary-size strengthening of PRECOLORED_HIGH_VACANCY_EXCHANGES (no BK needed for structural part). The 3-colored high SEED SET remains fixed, not the assignment of its three labels; remaining high graph has fixed other eight colors. All original low vertices may be assigned into seed classes. This lets Kempe switches and 4-critical witnesses be used without assuming the original high graph 3- or4-colorable.

Let S be union of three independent color classes in lexicographic optimum (maximum number low vertices assigned, min edges in residual R=G−S). Highs C⊆S fixed as set, each proper 3-coloring of G[C] allowed as part of S; K=other highs has fixed disjoint 8-coloring inherited from any proper 11-coloring of original high graph (minimum-counterexample proper subgraph). A dangerous ordinary low v∈R has d_R(v)=9, original degree12, exactly three S-neighbors one in each class. Ordinary blockers exchange preserving optimum, as previous note.

## 1. A fixed 4-critical witness under all movable vacancy exchanges

For any dangerous v put T=S+v. By maximal assigned count, G[T] is NOT 3-colorable: a 3-coloring whatsoever would give more low seeds while recoloring highs C within their disjoint three-label palette, retaining K outside. Hence choose an induced vertex-4-critical subgraph F of G[T]. It contains v (T−v=S is 3-colorable). v has exactly3 T-neighbors; all three are included in F, d_F(v)=3.

If u is an ORIGINAL LOW neighbor of v in F, swap u and v as in PRECOLORED_HIGH_VACANCY_EXCHANGES. This preserves optimum, u becomes dangerous, and **S_new+u is exactly the SAME vertex set T**. Thus F remains a fixed witness. Since u dangerous, it has exactly3 neighbors in T, and F critical implies d_F(u)=3 and includes every T-neighbor. Repeat along any path of original-low vertices of F: all reachable-by-exchange vertices become dangerous in some optimal partition with SAME T. They were all originally degree12, all have d_T=d_F=3. Whenever at a movable vacancy, all its ordinary T-neighbors included in F and reachable. Therefore in fact:

    L_v = connected component of G[T minus original highs C] containing v
        = connected component of original-low induced F containing v.
    Every vertex of L_v has original degree12 and d_T=d_F=3.

(Proof reachability along any low T edge follows same induction; cannot meet ordinary outside F since all T-neighbors of current vacancy are in F.) This is arbitrary order, no enumeration, and uses only exact optimal exchange. Every low T-component reached this way can be traversed and each vertex used as vacancy with the SAME T witness, not a changing untracked 4critical graph.

By Gallai's low-degree theorem, L_v is a Gallai tree (all its vertices degree3 in 4critical F). If F contains no high boundary of L_v, connectedness gives F=L_v, cubic 4critical ⇒ K4 by Brooks. Otherwise L_v is subcubic Gallai with no K4 block (K4 block saturates all degrees, so whole F). Its nonbridge blocks are disjoint triangles/odd cycles (two cycles sharing a vertex would require degree>=4). If n_v=|L_v|, e(L_v)<=n_v−1+floor(n_v/3); consequently actual high-seed incidence

    e_G(L_v,C) = 3 n_v −2 e(L_v) >= ceil(n_v/3)+2.

All these high edges are INSIDE T, i.e. to one of THREE reserved high-color classes. This converts arbitrary-length movable low vacancy region into a linear high-to-original-degree12 charge, unless a terminal K4 reservoir. No bound on number or degrees of original highs, and not claiming every 4critical witness possesses such mutable component if no dangerous v chosen.

## 2. Entire colored ordinary components and identical ports

Let P be any connected component of G[S minus C] (ordinary assigned graph). If one dangerous v touches P, then ALL P⊆L_v (by reachability). Each u∈P has d_S(u)=2 or3, and

    v adjacent u  iff  d_S(u)=2.

Thus the port set A_P={u∈P:d_S(u)=2} is NONEMPTY, |A_P|<=3, exactly the attachment set of v to P. Every other dangerous w touching P has precisely the SAME attachment set (same d_S condition). A_P vertices in distinct reserved colors, since each dangerous v has just one neighbor per class. All vertices of such P original degree12. P itself induced connected Gallai tree (subgraph of L_v). There is no partial attachment or varying subset among dangerous neighbors.

For each ordinary assigned u, its dangerous residual neighbors form CLIQUE: if v,w both dangerous adjacent u but v,w nonadjacent, swap v with u, then w loses sole S_j-neighbor without gaining v, so can assign w, contradict maximum assigned count. Consequently B_P={dangerous vertices touching P} is clique, all complete to A_P. By no-low-K8, |B_P|<=6, and if A_P contains clique of size a, |B_P|+a<=7. This is a uniform multiplicity cap on arbitrary-sized P; with just global K9-free use <=7 and <=8 respectively.

Each dangerous v either has no ordinary blockers (three high seed contacts), or touches <=3 such P's. Its L_v is exactly v plus entire P's it touches. Two L_v/L_w share only ENTIRE P components, never partial overlap (the roots v,w themselves distinct residual). Each such P serves at most6 dangerous residual vertices under no-low-K8. Thus high incidence in union of nontrivial mutable regions can be charged with multiplicity bounded by6 even if underlying components arbitrarily long.

## 3. K4 reservoir and non-K4 global charge

If L_v=K4, then it consists of v and one ordinary assigned component P=K3, A_P=P, no high contacts. Since P clique and every bad w touching P complete to it, **P∪B_P is a low clique of size |B_P|+3<=7**, all original degree12. All B_P are dangerous roots supported by a single such reservoir; |B_P|<=4. No other ordinary P touched by any v in that reservoir, since three ports already use all three reserved colors; no high seed adjacency. The partition may exchange vacancy through reservoir by rotating 3 assigned vertices, but cannot fit >3 vertices into reserved colors. Does not automatically color residual clique (may have dangerous lists).

Let B* be dangerous ordinary vertices with L_v not K4. For each v∈B*, e(L_v,C)>=3. Each L_v consists of v and full P's; high edges incident v unique to its own region, high edges incident P counted at most6 (or <=7 without no-low-K8). Therefore

    3 |B*| <= sum_(v in B*) e(L_v,C) <= 6 m_C,

m_C number original degree12-to-C incidences; **|B*|<=2 m_C**. Stronger sum of size charges:
    sum_(v∈B*) (ceil(|L_v|/3)+2) <= 6 m_C.

This is a genuine arbitrary-order bound on residual dangerous roots not supported by K4 reservoirs, in terms of actual high-seed contact budget rather than graph size. If m_C=0, every dangerous v sits in low clique reservoir K4..7. For original K4 high graph with small global m, gives small number but here applies to ANY high graph and chosen 3 seed color classes. Need exploit reservoirs/ordinary residual list repair, not claim mere cardinality solves all-order case.

## 4. Kempe constraint

For a dangerous v with one neighbor u_i in each S_i, the two blockers u_i,u_j must be in same component of G[S_i∪S_j]. Otherwise swap colors on one component (highs C may change their reserved labels, no conflict with fixed complementary 8-color K) and v gains a reserved class, contradiction maximal assigned count. This is an actual two-color linkage analogous to critical root Kempe chains. If all blockers original low and form triangle, K4 reservoir above. If not triangle, at least one nontrivial Kempe path in S. The fixed witness already tracks low vertices across the whole path if reachable. High seed vertices may mediate long chains; high incidence charge above controls number of mutable regions in terms of their actual contacts. No claim that Kempe paths all lie in chosen witness; only forced connectivity in S.

Next: use incidence bound and reservoir structure to repair low list-defects simultaneously, or choose high seed classes to minimize m_C and objective to eliminate K4 reservoirs. The high graph itself has free precoloring with 11 from minimality, not assumed 4-colorable. No universal 11 bound yet; remains12.
