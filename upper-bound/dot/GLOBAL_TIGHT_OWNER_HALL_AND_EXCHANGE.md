# All-tight owner Hall constraint, simultaneous exchange and a planar barrier

1 Jan 2027, 13:25 UK. **Universal bound still 12; no proof of 11.** Direct all-order obligation: force a balanced independent exchange (or a contradiction without exchange) from an arbitrary actual residual critical core after choosing a maximum independent set, now including original d12 and higher degree vertices. Test whether full Gallai tight structure plus maximum-independent-set Hall constraints already allows allocation to private owners. It does NOT, even in a planar example; must use full criticality at palette 11 rather than assume owner-fibre decomposition.

## 1. Exact all-degree common-state Hall structure

Let G be an arbitrary globally order-minimal biplanar non11-colourable graph, with arbitrary high graph H. Let I be any maximum-cardinality independent set and among those minimize
    M(I)=|{v outside I : d_G(v)-|N(v) intersect I|>=10}|.
This is a different extremum from yesterday's original-L-only objective. Fix ANY induced 11-critical K of G-I, which exists since otherwise adding I would colour G with 11. Let
    T={v in K: d_G(v)-t(v)=10}, t(v)=|N(v) intersect I|>=1.
Every v in T has d_K(v)=10 and ALL its original neighbours outside I retained by K. G[T] is a Gallai forest. Define owners P(v)=N_G(v) intersect I, with size d_G(v)-10, not limited to two.

For EVERY independent X subset T, let Y=union_{x in X}P(x). Since I-Y+X is independent, maximum cardinality gives |Y|>=|X|; same holds for any subset of X, so Hall provides a matching assigning DISTINCT owners to X. This holds over all independent X in the SAME I,K. It does NOT directly give an assignment of every vertex in T to an owner with clique fibres (see counterexample below).

## 2. Exact all-degree balanced exchange inequality

When X is independent and |Y|=|X|, I'=I-Y+X is another maximum independent set. For surviving w outside I union X write a(w)=|N(w) intersect Y|, b(w)=|N(w) intersect X|, d'(w)=d_G(w)-t(w). Its new residual degree is d'(w)+a(w)-b(w). As every x in X is tight, b(w)=0 for all w outside K outside I. Thus no originally ineligible vertex outside K can lose residual degree; all gains are outside K (because every vertex of K already has residual degree>=10).

Define
    Gain(Y)={w outside I union V(K): d'(w)<10, d'(w)+a(w)>=10};
    Loss(X)={w in K-X: d'(w)+a(w)-b(w)<10};
    BadOwners(X)={y in Y: d_G(y)-|N(y) intersect X|<10}.
All removed X were eligible. All newly inserted exterior owners in Y have residual degree d_G(y)-|N(y) intersect X|, since I was independent. Owners still eligible cancel corresponding removed representatives because |X|=|Y|. Other vertices outside K cannot lose eligibility. Therefore

    M(I')-M(I)=|Gain(Y)|-|Loss(X)|-|BadOwners(X)|,

so in the same I,K, **for EVERY independent Hall-tight X subset T,
    |Gain(N_I(X))| >= |Loss(X)|+|BadOwners(X)|.**

This generalizes the previous private-root exchange exactly to actual degree10 tight vertices from every original degree. It is not a claim for the previous different L-only extremum. Each gain is outside the EXISTING critical core and adjacent to enough removed owners, and anticomplete to ALL X by tight closure. Critically, it is only ONE maximum-set extremum and original incidence count, not adding state counts from different deletion colourings.

## 3. Two-owner elements form a pseudoforest in EVERY independent selection

Restrict T temporarily to vertices with one or two owners (original d11 or d12). Regard each private tight vertex as a marked token on its owner in I, each double-owner tight vertex as an undirected edge joining its distinct two owners in I, allowing parallel edges. For ANY independent X in this tight graph, the selected owner multigraph with marks satisfies on every nonempty edge/mark connected component

    number of edges + number of marks <= number of vertices.

Indeed that connected component itself corresponds to an independent subset of X, so follows directly from Hall. Equivalently all components are trees with at most one private mark, or unicyclic components with no private marks (isolated marked owners allowed). Hall-tight equality holds for X iff EVERY component is either a tree with exactly one mark or an unmarked unicyclic component. Since each subset obeys the same inequality, this is also characterized by the pseudoforest/mark rule without other constraints.

Hence in the ORIGINAL tight Gallai graph, any path of double-owner vertices joining two distinct private-owner marks CANNOT have all its represented tight vertices and two marked tight vertices independent. Any two cycles joined by a path likewise must have a conflict edge between represented tight vertices; a cycle with a private mark and connecting path must have such a conflict. These restrictions hold for ALL paths/cycles irrespective of length, in the SAME actual core, including parallel-edge cycles length2. They do not assert the full owner graph itself is a pseudoforest.

For arbitrary owner sizes, take X inclusion-maximal among independent Hall-tight subfamilies of T (empty is allowed). For every z in T-X anticomplete to X, maximality of I forces |P(z)-Y|>=1; if exactly one new owner, X+z remains Hall-tight and independent, contradicting maximality of X. Thus any untouched tight vertex has >=2 distinct owners outside Y. In particular every private tight vertex is in or adjacent to X, and any double-owner tight vertex with an owner in Y must be in or adjacent to X. This is simultaneous saturation of an actual balanced exchange, not separate choices. It may still leave a large residual core of double-owner or higher vertices and does not force Gain smaller than Loss.

## 4. Explicit planar barrier to owner-clique assignment

A tempting universal bridge was: tight Gallai forest + owner lists of size 1 or2 + Hall for every independent tight subset + planarity of owner incidence imply a choice of an owner for EVERY tight vertex such that the fibres are cliques. If so there would be convenient disjoint clique-owned regions for global exchange accounting. This is FALSE.

Take three mutually nonadjacent owner vertices I={a,b,c}. Take two vertex-disjoint triangles U={u_ab,u_bc,u_ca} and V={v_ab,v_bc,v_ca}, anticomplete to each other. For every subscript ij, the tight vertex is adjacent to exactly owners i,j. No additional edges. Each triangle is a Gallai block and each tight vertex has exactly two owners. Independent subsets of U union V have size at most two (at most one from each); every such nonempty subset has at least two owners, so Hall holds. In fact I is a maximum independent set of the entire graph: if select one triangle vertex, at most one owner can coexist; if select two, at most one owner can coexist; if select none, at most three; hence alpha=3.

The whole graph is PLANAR. For one triangle U, adding the three owner-owner edges gives the octahedron graph (two triangles with cross edges forming K3,3 minus matching). The owner triangle is a face in an octahedral embedding. Glue two octahedron embeddings at the same owner triangle, on opposite sides of it, then delete the three owner-owner edges. This is the described graph. It has 9 vertices, 18 edges. Neither maximum-cardinality nor Gallai structure nor even a single original planar page defeats it.

But each triangle needs at least TWO distinct owners in any assignment from its given pairs (their triple intersection is empty). Since the two triangles are anticomplete, no owner may serve vertices of both if its fibre is a clique. At least four owners required but there are three. Contradiction.

This is a targeted explicit counterexample to the universal owner-clique assignment proposition, not a search for a lower-bound graph. The vertices of U,V have original degree4 and residual degree2, analogous to tight palette2 not palette10. The example is not a minimum 12-critical biplanar graph; it does NOT refute a proposition using full 11-critical residual structure and original degree11..12/Euler. It explains exactly why the Hall constraints and Gallai decomposition alone cannot license a clique-fibre allocation, even when the incidence is planar. Avoid assuming that stronger assignment or replacing shared owner capacities by independent private ones.

## 5. Next universal obligation

Use full criticality, original page links, and the simultaneous expansion in Section2 to rule out arbitrary-size Hall-tight exchange obstructions, or derive a contradiction without an owner assignment. In particular the planar barrier has *two whole anticomplete tight blocks sharing all three owners*, despite every independent selection satisfying Hall; an argument to charge such overlaps to original low or high budgets needs genuinely new input. The new exchange formula includes tight original d12 and arbitrary high degrees, and the pseudoforest rule handles arbitrary-length overlap cycles, but there is no proof a chosen X creates net deficit. Do not report a full repair or upper-bound improvement. Universal bound remains12.
