# Minimum quadratic invariant carriers: low-degree vertices are concentrated

30 Dec 2026, 02:29 UTC. An all-order structural consequence of the exact descent operators in [GENERAL_INVARIANT_DESCENT.md](GENERAL_INVARIANT_DESCENT.md). Let k≥5, and H a minimum-order induced carrier of a nonzero polynomial invariant of total degree at most 2 on k colors (i.e. no proper induced subgraph has any such nonzero polynomial). H is k-colorable. We analyze the degree k−2 and k−1 vertices without any assumptions on higher degrees, graph order or BK.

## Degree floor and low-degree-(k−2) carriers

Write P(t)=α t²+L t+R at vertex v, with h_j as in the earlier descent. Set q=k−1−d_H(v). If q≥2, shifted moments m=q−2,q−1,q yield successively α=0,L=0,R=0: descendants have total degree≤2 and hence are identically zero by minimality. Thus δ(H)≥k−2.

If d_H(v)=k−2 (q=1), m=0,1 imply

    L=−α h1, R=α(h1²−h2),
    P=α[t²−h1 t+h1²−h2].

Here α≠0, and h1,h2 come from its neighbor multiset. In actual exterior colorings this forces N(v) rainbow with exactly two missing colors; P is their monic quadratic times α (as earlier quadratic elimination). More importantly the top homogeneous part is

    Q=α h_2({X_z:z∈N[v]}),

where h_2 is complete homogeneous symmetric polynomial (all square and pair coefficients 1). In particular all invariant support is within N[v]. All degree-(k−2) vertices have the same N[v] (true twins), by comparing their top closed-neighborhood support. If w has degree k−1 then T_w,0(P)=0 as polynomial, forcing w in the top support N[v] (otherwise T=P), and the diagonal equations below require every vertex of N[v]−w adjacent to w. Thus ALL vertices of degree≤k−1 lie in this one closed neighborhood of size k−1. This is a precise arbitrary-order concentration restriction.

## Degree-(k−1) zero-transfer equations

For d_H(v)=k−1, T_v,0(P) identically zero, because it is a quadratic invariant in the proper induced exterior. Write top P=Q=sum α_z X_z²+sum β_zw X_z X_w. Then identity

    R_top − L_top(sum_{z∈N(v)} X_z)+α_v e_2(X_N(v)) = 0

gives for w,z≠v

    α_w = β_vw [vw∈E],
    β_wz = β_vw[vz∈E]+β_vz[vw∈E]−α_v[vw,vz∈E].             (Z)

## Two nonadjacent degree-(k−1) vertices

Suppose u,v nonadjacent, both degree k−1. Then α_u=α_v=0 by (Z). Applying (Z) at v to pair u,z shows β_uz=β_uv [vz∈E] for z≠u,v; similarly row v. If β_uv=0 the entire row u vanishes, and zero-transfer at u would force Q=0. If P has degree one rather than two, the same argument uses linear zero-transfer directly: a nonzero linear invariant on a minimum carrier of this type cannot have two nonadjacent degree-(k−1) vertices because it must be proportional to full closed-neighborhood indicator. For genuine quadratic Q, therefore b=β_uv≠0, and zero-transfer at u implies

    Q=b (sum_{N[u]} X)(sum_{N[v]} X).
    P=b F_u F_v, F_x = sum_{z∈N[x]} X_z − sum_{c∈palette} c.                 (F)

For the full identity, zero-transfer at u with α_u=0 gives factor F_u times an affine L_u; likewise F_v divides P, and these two nonproportional linear factors have degree2. Their common leading coefficient is b. For algebraically independent numeric palette labels, (F) means in every k-coloring at least one of the two k-vertex closed neighborhoods is rainbow. (Using such labels is an admissible choice in the descent framework.)

If some further degree-(k−1) vertex w is nonadjacent to u, unique factorization of the full P forces F_w=F_v (hence N[w]=N[v]); likewise if nonadjacent to v it is a true twin of u. There cannot be a degree-(k−1) vertex w adjacent to BOTH u,v: write F_u=X_w+A,F_v=X_w+B. Then T_w(P)=0 would imply

    (A+h1)(B+h1)=h1²−h2.

The top quadratic on RHS is the complete homogeneous h_2 of the k−1 neighbor variables, with symmetric matrix (I+J)/2 of rank k−1≥4. LHS is a product of two linear polynomials with top matrix rank≤2, impossible. Neither can a degree-(k−1) vertex be nonadjacent to both u,v (factorization would force it true twin of both, or T_w=P). Thus ALL degree-(k−1) vertices partition into two cliques of true twins, no edges between cliques. If there is no nonadjacent pair, they instead form one clique. In a biplanar graph there are at most 16 vertices in the two-clique case and ≤8 in the one-clique case. Together with degree-(k−2) case, for k=11 every minimum quadratic carrier has δ≥9 and at most 16 vertices of degree≤10 (at most10 if some degree9).

This is not yet a contradiction because degree11 vertices may be arbitrarily numerous; degree11 descent produces cubics rather than staying within the minimal quadratic carrier hypothesis. It gives a strong global target: exploit the bounded set of very-low vertices and actual low-color cubic exclusion, or improve degree11 elimination to preserve nonzero degree≤2 by using a different profile. No finite order assumption.
