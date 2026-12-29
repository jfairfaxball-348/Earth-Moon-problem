# Unique K7 at order22: existence of a triangle removable to a perfect matching

29 Dec 2026, 03:34 UTC. **Hand lemma.** Under ORDER22_K7_MATCHING_PARTIAL's assumptions, the compatible graph R on 15 low vertices outside K7 C contains a triangle T such that R−T has a perfect matching of six edges. No claim here that the triangle has a shared available colour, or that Hall assigns seven parts; the follow-on finite local-switch check handles that.

Notation: Q=complement F[S], R retains edges with compatible lists, c_v=C-neighbour count<=5, total csum13/14, each clique colour forbidden at one or two vertices in S. d_Q>=6+c, min R degree>=6, Q no independent7. R has near-perfect matching by earlier note.

## No independent eight vertices in R
For independent X of size>=8 in R, restrict to eight. Q edges within X are incompatible pairs (need csum>=7). Two disjoint such edges consume all14 on four endpoints, with Qdegree<=7+3=10 hence each c<=4. Only pattern4,4,3,3 can have two disjoint bad edges. Each weight4 endpoint needs degree10 so all three other positive vertices must be bad neighbours. Both weight4 lists size3 must then equal complement of a weight3 list size4, hence equal and cannot be mutually incompatible. A triangle of incompatible edges needs three pairwise disjoint lists, total csum>=14, necessarily weights5,5,4 (c<=5). Each weight5 endpoint would need Qdegree>=11 but has <=7+2=9. Thus bad graph matching number<=1 and trianglefree, star plus isolates, leaving independent seven in Q. Contradiction.

A vertex with R degree exactly6 must have c=0: c1 no bad neighbours; c2 needs two c5, c3 three c>=4, c4 four c>=3, c5 five c>=2. The latter three exceed total14, hence c5 impossible, so c2 also impossible.

## Gallai–Edmonds
Use standard Gallai–Edmonds decomposition (D vertices exposable by a maximum matching, A outside-D neighbours of D, C0 remaining). D components odd factor-critical, C0 has perfect matching, A matched into distinct D components by max matching; #D components=|A|+1 since deficiency1. A triangle in any D component leaving perfect matching internally after removal is nice also in entire R: take a max matching exposing a vertex of that component, so no A edge used into it, replace its internal matching and leave rest unchanged.

Write a=|A|, each D comp min internal degree>=6−a. If a=0, D either all15 or a size7 component with C0 size8 (no D−C0 edges, even components of C0 min degree6 size>=8). Size7 D is K7, any triangle nice. If a=1, two size7 D components (odd min size7, total14), each K7 minus a matching by min degree5. Any triangle there leaves K4 minus a matching, admitting perfect matching. For a2,3,4,5, minimum odd comp sizes5,5,3,3 and component counts3,4,5,6 exceed 15−a. For a6, D has seven components among at most9 vertices, either seven singleton or six singleton plus one triple. Singleton R degree exactly6 since no neighbours outside A (other components or C0), so c=0 by prior paragraph. Then seven singleton, or six plus arbitrary triple vertex, form independent7 in Q, impossible. a7 means eight singleton D vertices independent in R, impossible. Larger a not enough vertices. Only case D=R size15 factor-critical remains.

## Factor-critical case if no nice triangle
For each exposed vertex v, a perfect matching of R−v partitions 14 others into seven pairs. If v sees both endpoints of any pair, that is a nice triangle. Thus absence of any nice triangle implies max R degree<=7.

Under this extra bound every weight c>=2 is impossible:
- c5 needs >=4 bad neighbours of weight>=2 (d_Q>=11, d_R<=7). Other total weight<=9, so four such neighbours all weight2 except possibly one weight3. No other c>=4 can occur. Any weight3 needs >=2 bad neighbours of weight>=4, impossible here. Therefore four weight2 bad neighbours of c5 must all have lists complementary to the same size2 list at c5. Each forbids its two colours, violating at most two forbiddances per clique colour. Thus no c5.
- c2 needs one bad neighbour c5 to achieve d_R<=7, impossible.
- c4 needs >=3 bad neighbours weight>=3, total other weight<=10. Patterns are three c3 or one c4 plus two c3. In first case c3 needs two c>=4, impossible. In second both c4 need all three other positive vertices bad, each size3 list disjoint from both size4 lists at c3, hence identical to one complement size3, contradicting their mutual incompatibility.
- c3 needs bad neighbours c>=4, now impossible.
Hence c values 0/1, R=Q, at least13 vertices weight1 have degree7 by min bound and max7. Rest degrees6/7. Handshaking forces exactly fourteen degree7 and one degree6: if thirteen positive, remaining two have degree6+7; if fourteen positive, remaining one degree6.

R now contains triangle (any degree7 vertex in triangle-free R=Q would have independent neighbourhood of seven). Fix any triangle T. If R−T has no perfect matching, Tutte barrier U size s yields >=s+2 odd components after deleting T∪U. Merge components as needed into exactly s+2 odd groups with no edges across (extra odd components in pairs into a chosen odd group, even components likewise). B=T∪U size3+s; 12−s vertices in groups. Each vertex degree7 except one degree6. Cases:
- s0: two odd groups size>=5 (size3 max degree5, impossible), hence5 and7. Need at least14+6 edges into T from groups (each vertex degree>=7 except one, group internal max4/6), exceeds T outside degree capacity15.
- s1: >=3 odd groups among11, at least one size<=3. Size3 gives all vertices degree<=6, contradiction one degree6 only.
- s2: groups odd size>=3 as singleton degree<=5, four groups require12>10.
- s3: five odd groups among9, >=3 singleton, each degree<=6, impossible.
- s4: six odd groups among8, five singleton plus triple. Need >=34+14 incidences to B, but B total degree<=49 minus >=6 for triangle's internal edges leaves<=43.
- s5: B size8, X seven singleton; cross edges total48 or49; degree sum B55 or56 correspondingly, so B has3 or4 edges: exactly triangle T and possibly one extra edge. Each vertex of T has cross-degree>=3, and sum for any two >=8 (at most one T vertex incident to extra edge, only one degree6). Thus any T pair b,b' have common neighbour x among X. Triangle {b,b',x} is nice: remaining bipartite X−x and B−{b,b'} have six vertices each, min degree on X side>=4 (original all neighbours B, degree>=6 subtract2), on B side>=2 (original internal B degree<=3, cross>=3, subtract x). Hall: up to4 X vertices immediate; five cannot miss two B vertices since each B has >=2 neighbours among six, all six cannot miss any. Perfect matching.
- s>=6 impossible since need s+2 groups on 12−s vertices.
Every possibility contradicts no nice triangle, including last via a different triangle. Thus R must contain nice triangle as claimed.

This lemma uses only the established order22 compatible graph hypotheses. It needs no computational assumption beyond earlier critical-member results. Standard Tutte–Berge and Gallai–Edmonds theorems are the imported ingredients. External review pending.