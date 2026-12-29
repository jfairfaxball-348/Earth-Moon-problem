# Order22: excluding all K7-free graphs with independence number at most3

29 Dec 2026, 02:31 UTC. **Finite computer-assisted theorem, independently replayed.** A vertex-8-critical F of order22 with maximum degree8, no K7 and alpha(F)<=3 cannot exist. The other order22 cases remain open.

Let Q=complement F. Its degrees are 13 or14 by critical min degree7. Q is K4-free and has no independent seven-set. It has a triangle (for instance a seven-colouring of F−v partitions 21 vertices into seven independent triples). For any triangle, let h be number of its degree14 vertices; let z,a,b be number of outside vertices seeing zero, one, two triangle vertices. These are the only types since Q K4-free. Incidence counts give
    z+a+b=19, a+2b=33+h,
    b=14+h+z, a=5−h−2z.
Write B_i for vertices seeing just the opposite pair of triangle vertices, A_i for those seeing only triangle vertex i. Each B_i is independent since any edge within it would form a K4 with the opposite pair. B_i together with triangle vertex i independent, so |B_i|<=5 (no independent7). Hence b<=15 gives h+z<=1. In particular any triangle contains at most one degree14 vertex. Any two adjacent degree14 vertices have a common neighbour by degree sum (both degree14 on 22 vertices), hence form a triangle. Thus all degree14 vertices are independent, at most six.

For an irregular graph choose a triangle containing a degree14 vertex (it lies in a triangle: any incident edge has degree-sum>=27>22, so common neighbour). Put h=1, z=0. The regular case has h=0, z=0 or1. For each i its degree equation gives
    |A_i| = degree(t_i)−2−b+|B_i|.
Thus exactly three type distributions up to permutation:
1. h1,z0: B=(5,5,5), A=(2,1,1), t0 degree14, others13;
2. all degree13,z0: B=(5,5,4), A=(2,2,1);
3. all degree13,z1: B=(5,5,5), A=(1,1,1).

Encode fixed edges and nonedges within triangle and its incidence types, and B_i independence. Other edges are free variables. For each vertex degree in 13..14; a boolean flag determines whether its degree is14; degree14 independent and at most six; in regular cases no flags true. Forbid K4 and independent7 on every candidate subset. No Gallai or criticality constraints needed. [q22alpha3.py](q22alpha3.py) generates all three and solves via PySAT CaDiCaL195: UNSAT in all, CNF variables/clauses 1963/55366,2051/55864,1851/55136. It took under one second per case on cloud. [q22alpha3cert.py](q22alpha3cert.py) is a standalone independent generation: different outside label order, no PySAT, transparent one-way unary prefix indicators for degree bounds, direct all subsets and pinned CaDiCaL1.7.4 + drat-trim. All three DRAT VERIFIED. Replay hashes in q22alpha3_certificates.txt. The elementary count also analytically excludes E83/84 whenever alpha<=3 since those cases have 10 or8 degree14 vertices (both >6).

This gives alpha(F)>=4 for any K7-free unknown order22 member. The opposite inequality, or K7 exclusion, is not yet proved. No universal bound change.