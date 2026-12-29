# Optimal residual: neighbours outside a witness must duplicate a colour

29 Dec 2026, 05:13 UTC. New elementary neighbour-count from Lemma20(b,c) on main, complementing RESIDUAL_FIRST_RETURN_CUT. This is a structural restriction for optimal four-set partition, not an upper-bound closure.

Let Y=union of four independent sets I_j containing all high vertices, chosen to minimize e(R) and then |R| (R=V(G)−Y, maxdegree8). Let F be an induced vertex-8-critical subgraph of R, and let X be its degree-eight vertices (inside F). Then every x∈X has d_R(x)=8 (all R neighbours are inside F), ambient degree12 and one neighbour in each I_j. Let T_j be low vertices of I_j that see at least one x∈X, and T=union T_j.

**Duplication lemma.** If u∈T_j and z∈R−F is adjacent to u, then z has ANOTHER neighbour in I_j distinct from u. Indeed choose x∈X adjacent u. If u were the only neighbour of z in I_j, both x,z have u as unique I_j neighbour and d_R(x)+d_R(z)>=8>=7. Lemma20(c) says xz is an edge. But x is saturated in F relative to R, so z∈F, contradiction.

Consequently for any z outside F with neighbours in k>=1 distinct T_j sets, it has neighbours in every colour set (optimality) and at least TWO in each of those k sets. Therefore
    d_R(z) <= d_G(z)−4−k <= 8−k.
In particular:
- if k>=2, z cannot belong to ANY induced 8-critical member in R (minimum degree7);
- if k>=1 and d_G(z)=11, again cannot belong to any such member;
- if z belongs to another member F', then k can only be1, d_G(z)=12, d_R(z)=d_F'(z)=7, and exactly two coloured neighbours in the duplicated set, one in each other set. It is a non-slack low vertex of F'.

Also if u∈T_j, its neighbours among **all tight F vertices** (d_R=d_F and d_G=d_F+4, so unique neighbour in each colour) form a clique by Lemma20(c), at most6 (else low K8 with u). This includes every F-degree-eight or ambient-degree-eleven F vertex that u sees. Thus any outside-F contribution to the dense Θ components of Lemma20 must use low R-degree vertices with duplicate colours; if a low degree11 vertex sees such a u it is not on a residual witness at all for this position.

The open point: maximal independent-set optimization does not currently imply every R vertex lies on a critical member, nor does a degree11 vertex lying on some (different-position) witness contradict this. A possible next move is to track a slack/duplicated-colour incidence under exchanges and use the first-return cut bound. The present statement gives a concrete obstacle-count to charge (outside-F Θ contacts cannot be arbitrary high-degree R vertices). No assumption about F order or pair overlap necessary.
