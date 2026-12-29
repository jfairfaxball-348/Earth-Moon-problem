# Terminal overlap eight: exact shapes, and a general clique-heavy-neighbour reduction

29 Dec 2026, 04:31 UTC. **New restricted all-order hitting theorem.** For the residual family and reserved-colour procedure of OVERLAP_SIX_RESERVED and OVERLAP_SEVEN_TERMINAL, assume all pair intersections <=8. This note classifies every terminal pair of size8 by exact small list proofs, proves no terminal triple can involve an eight-overlap, and extends the earlier hitting theorem. The remaining size7 large-large K7 obstacle is NOT resolved.

## 1. Any K7 has at most one heavy exterior neighbour

Claim: in any vertex-8-critical graph F of maximum degree8 and no K8, every K7 Q has at most one exterior vertex adjacent to at least five vertices of Q.

Suppose x,y are two such vertices. Each has five or six Q neighbours since no K8. Colour F−(Q union {x,y}) with seven colours, possible by vertex-criticality. If they have distinct nonneighbours a,b respectively in Q, merge x with a and y with b into independent pairs (the pairs will receive different colours). Each pair's list has >=2 colours since its Q vertex has at most two exterior neighbours, its exterior vertex at most three, so total at most five forbidden. Each remaining Q singleton has list>=5. At least three Q vertices are adjacent to BOTH x and y by inclusion-exclusion (5+5−7); these are saturated degree8 and have full seven-colour lists, and none is a merged representative. Hall on seven classes holds: sizes1 and2 from pair lists>=2, sizes3..5 have an unmerged singleton list>=5, sizes6..7 contain a saturated full-list class. This gives a 7-colouring.

The only way distinct representatives do not exist is if x and y both miss the same sole Q vertex a. Then x,y are nonadjacent (otherwise Q−a plus x,y forms K8). Merge {a,x,y} into one colour class; its list is nonempty since each of the three has <=2 exterior neighbours. The other six Q vertices are saturated with full lists. Again Hall. Contradiction.

Consequences at every order: two intersecting K7s must overlap in six vertices (intersection at least5 by degree8; exactly5 would give two heavy exterior neighbours), and their union is K8 minus one edge. Each K7 in the overlapping pair has no other heavy exterior neighbour. More generally a subgraph on eight vertices consisting of a K7 plus a vertex seeing >=5 of it is uniquely determined by that K7 inside any such F. These conclusions do NOT alone exclude the overlapping K8-minus-edge component (forced-equality argument of DISJOINT_K7_SMALL_F needed for small F).

## 2. Complete list-based terminal eight-pair classification

For S=A intersect B of size8, every shared vertex sees three precoloured non-j colours outside A union B; thus d_A(v)+d_B(v)−d_S(v)<=9, d_S>=5. The complement D of S has max degree2, hence disjoint paths/cycles. Flags h_A,h_B∈{0,1} (degree8 in member) obey
    h_A(v)+h_B(v)<=2−d_D(v).
Furthermore degree7 induced subgraph in either member is Gallai forest, and every core of an induced K5 join I2 must be high by the direct Hall lemma in OVERLAP_SEVEN_TERMINAL.

[terminal8.py](terminal8.py) enumerates all partitions into path/cycle components (nonempty D, because no K8); then all labelled flags and compatible flag pairs using these constraints. Flag vector H of each member gives list sizes exactly d_S(v)−h_v as lower bounds after colouring that member's exterior in seven colours. For any flag in a compatible pair, test ALL such lists by exact CEGAR, proper partitions and full injective palette permutations. 87 relevant flags across 12 complement shapes, 79 all-list-colourable, 8 bad-list assignments. In every pair where neither flag is reducible, D is either a single edge (six isolates plus P2), or a two-edge path (five isolates plus P3).
[terminal8verify.py](terminal8verify.py) independently regenerates all 46 unlabelled maxdegree2 graphs from nauty geng -D2 8, canonicalizes path/cycle descriptors, independently tests flags via recursive Gallai blocks and scans induced K7-minus-edge, checks exact same 87 flags, verifies 79 independent CNFs with exact subset-cardinality clauses and all palette permutations using CaDiCaL/drat-trim. All79 VERIFIED; exact compatibility pairs agree. Complete logs and source committed.
The resulting two shapes are:
- S=K8 minus one edge: the six universal core vertices are degree8 in BOTH members. For each, d_S=7 and union degree9. Candidate class size6.
- S=K8 minus an induced P3's two edges: five universal core vertices are degree8 in BOTH, d_S=7, union degree9. The center of missing P3 is degree7 in both and d_S=5, also union degree9. Candidate class size>=6. This graph is K5 join (K2 plus isolated vertex), hence contains a literal K7.
In both cases there are at least six j-open shared vertices with union degree9, exactly three precoloured exterior non-j neighbours, no uncoloured exterior neighbour. Each has at most two neighbours in either member outside S. Call these pairs safe. This classification has no small-order assumption.

## 3. NO triple membership involving an eight-overlap

Suppose x in unhit A,B,C with |A intersect B|=8. Look at S1=A intersect B, S2=A intersect C. Every pair intersection is K6, K7, or one of the two eight-shapes above.

* S2=K6: all vertices low in A. S1 has at most three low vertices in A (five or six high core vertices). But x has five neighbours in S2 and at least five in S1, with d_A(x)=7, hence the common intersection has size>=4. Contradiction.
* S2=K7: let Q1 be this K7, Q2 a K7 inside S1. They intersect in A even if x lies outside Q2: x has six Q1 neighbours and >=5 Q2 neighbours, at most8 total. If distinct, they overlap six by section1; each uniquely has the other fringe as heavy exterior neighbour. As S1 is Q2 plus a heavy exterior vertex, that vertex must be the other fringe, so Q1 subset S1. If same, of course Q1 subset S1. Choose any universal core v of S1 inside Q1. It is high in A,C? Here S1=A intersect B, so high in A and B, and low in C because S2 terminal K7 with v high in A. Pair common neighbour counts at v: d_AB=7,d_AC=6, triple d_T=6. Union of all three member neighbourhoods <=9 implies d_BC>=7 (8+8+7−7−6−d_BC+6=16−d_BC). Therefore B intersect C size8 with universal core v, forcing v high in C by Section2. Contradiction.
* S2 also size8: pick K7 Q1 in S1 and Q2 in S2; x has >=5 neighbours in each, so Q1,Q2 intersect. If equal, uniqueness of heavy exterior vertex implies S1=S2. If distinct, overlap six, each other's fringe is unique heavy exterior vertex, again S1=S2=Q1 union Q2. All three pair intersections then equal this same eight-set. At a universal core v of S1, all three member degrees8 and d_S=7. Each has one neighbour outside S, all distinct (since pair intersections exactly S). Union degree10, contrary to three precoloured exterior neighbours.

Thus any terminal eight-overlap lies in the pairwise-membership regime locally. Other triples have only smaller pair intersections.

## 4. Reserved-colour hitting consequence

Assume all original overlaps<=8 and **every pair sharing exactly seven vertices includes a member of order<=29**. Size-eight overlaps unrestricted. Every terminal K6/K7/K8 edge now safe: K6 by earlier note; K7 by smallness; K8 by Section2. No terminal triple can include an eight-overlap by Section3. A smaller-overlap triple with a small member is excluded by OVERLAP_SEVEN_TERMINAL; one with all large members has overlaps<=6 and is excluded by OVERLAP_SIX_RESERVED. Thus memberships pairwise.

Choose inclusion-minimal edge cover of nonisolated terminal members. Each selected edge has a leaf member; its class of safe candidates (size>=6) is disjoint from other classes, has conflict degree<=2 (at most two neighbours in the non-leaf member outside intersection, and zero uncoloured outside pair union). Haxell gives independent reserved-colour transversal covering those members, with no edges to any isolated member. Apply older isolated-member budget. H three-colourable excluded; for H four-colourable T_j<n0 sufficient, or T_j<2n0−10 with no fully H-supported member (q(H)<53 at n0=23 suffices). At T_j<=35 the unique closed member prehit step still valid because two members' union size>=2n0−8=38. In H=K4 all high degrees>=39 unless some pair overlaps>=9 or two members of order>=30 share seven vertices. This improves the general overlap threshold by one; previously max overlap7 was required, now size8 allowed without additional large-large exception.

The stronger dangerous-family budget T48 is not transferred. General large-large seven-overlaps, larger intersections, high graphs not four-colourable remain open. No all-order upper bound 11.
