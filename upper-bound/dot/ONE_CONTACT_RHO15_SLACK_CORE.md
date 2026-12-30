# One-contact deficit15: nonbipartite positive-slack core is necessary

30 Dec 2026, 14:34 UTC. Extends the all-order structural method of ONE_CONTACT_DENSE_CORE_RHO14_EXTENSION without claiming full rho15 extension. Same setup: any properly precolored P with rho<=15, every outside vertex has at least one P contact, and X inclusion-minimal list-uncolorable exterior subgraph. Define e_v=r_v-1, E=sum e_v; s_v=d_X(v)-(10-e_v), S=sum s_v; H=vertices with positive s_v, s=|H|; T=X-H. Euler gives E+S<=6, hence n>=11 (n<=10 would require E>=10). T is a Gallai forest with clique block size<=8.

**Theorem:** In such a minimal obstruction H is nonbipartite. Each T component has an end clique block with >=5 vertices; some noncut vertex has e_v=0. In fact every end block is such a clique and contains a regular noncut vertex. These conclusions hold at arbitrary original order and with no precolored boundary palette assumption.

Proof: as in rho14, cross bound gives 10(n-2s)-2g(n-s)<=6. If s<=1 the coarse bound using g(t)<=4(t-1) fails immediately. If s=2, it gives n<=11, but n11 gives 70-2g(9)=12>6. Thus 3<=s<=6, E<=3, T nonempty.

An end block of a component of T is a block containing at most one cut vertex (or the sole block). A noncut vertex in an odd cycle or isolated edge has internal degree<=2; its d_X=10-e_v<=2+s would imply e_v+s>=8>6, impossible because e_v+s<=E+S<=6. A singleton component is even less possible. Therefore every end block is clique K_b, b>=3; a noncut vertex has internal degree b-1 and <=s other neighbors, so b>=11-e_v-s>=11-6=5. Such a block has at least b-1>=4 noncut vertices. Since E<=3, one has e_v=0, hence d_X=10 and at least 11-b>=3 neighbors in H.

Now if H bipartite, precolor it with two labels which are allowed on every H vertex. Such labels exist: the total number of P-color exclusions over H is at most sum_{v in H}r_v=s+E_H<=6, so at least5 colors are common to all its lists. On T the updated list size at each vertex stays >=d_T(v). In each T component, pick a regular noncut vertex from an end clique as above. It has >=3 H contacts but these use only two colors, so its updated list size is strictly >d_T(v). A connected graph with list sizes >=degrees and one strict inequality is greedily list-colorable (root a spanning tree at the surplus vertex, color toward root). Extend each component and contradict minimal X. QED.

The same argument applies when H is h-colorable and each T component has a regular noncut vertex in an end block of size b<=10-h (so its H-contact count 11-b exceeds h), provided h colors are common in H's lists. Here s+E_H<=6 gives a common palette of size>=5. In particular if H is 3-colorable, every T component has an end clique K8 OR else it extends under any such 3-coloring. A minimal obstruction with H 3-colorable must have K8 end block in EVERY T component that remains uncolorable; if all end blocks size<=7, no obstruction.

Further exact bound keeping H's real internal edges:

    10(n-2s)-2g(n-s)+2e(H) <=6.

Proof: cross edges are at least 10|T|-E_T-2e(T) and at most 10s-E_H+S-2e(H). Nonbipartite H implies e(H)>=3. Combining with g(t)<=4(t-1) gives n<=6s-4<=32; exact g arithmetic rules out n>=30 (for s=6 the only larger feasible scalar n was35 with e(H)=0). This uses only scalar counts of a local interface already forced by arbitrary-order reduction. For n<=29 still possible, need actual list constraints on H size3..6. It is not valid to infer no obstruction from bipartite case alone.

This suggests replacing original graph-order searches by analysis of the bounded genuine obstruction core H and its Gallai end-clique neighbors. In particular positive-slack core H needs an odd cycle. Universal 11-color bound still12.
