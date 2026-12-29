# Terminal triples through overlap eight: only one common all-low K7

29 Dec 2026, 04:40 UTC. Further all-order refinement of OVERLAP_EIGHT_TERMINAL using its heavy-neighbour lemma. No small-order assumption in the triple classification. All pair intersections <=8, terminal greedy reserved-colour process. The eight-overlap note already excludes every triple touching an eight-pair. We now classify every remaining terminal triple, including the previously open large-large seven-overlap patterns.

Write A,B,C for three unhit members sharing a vertex. All their pair intersections are literal K6 or K7, by the earlier terminal-six and terminal-seven classification. In any triple common vertex v, inclusion-exclusion gives
    d_{A union B union C}(v)=d_A+d_B+d_C−d_AB−d_AC−d_BC+d_T <=9
because three non-j colours already seen outside all unhit members.

## 1. Mixed triple types impossible

All K6: previous argument (Gallai and neighbourhood union) excludes it.

Two K6 and one K7: name A intersect B and A intersect C the K6s, B intersect C=Q a K7. In A both K6s all degree7, so common size t>=4 and their union is a clique by Gallai; t4 gives forbidden K8. At v triple member degrees7, common neighbour counts 5,5,6 and triple t−1. Thus union=4+t<=9 ⇒ t=5. Denote common core T5, A/B exclusive vertex a, A/C exclusive b, B/C exclusive c,d. In B, T5∪{a} is K6 all low. If either c or d is low in B, the K6 on T5 plus that vertex (within Q) is also all low. Gallai forces union to be a K7, giving edge a to that vertex. Then a has six neighbours in Q, and Q plus a forms K8 minus an edge (the seventh Q neighbour would make K8). Its K6 universal core must all have degree8 in B (forced common-list proof DISJOINT_K7_SMALL_F section2, or K5 join I2 core lemma on each five-set of the six), contradicting T5 all low. Therefore c,d both high in B. Same argument with b in C forces c,d both high in C. Terminal K7 pair B,C cannot have any shared vertex high in both. Contradiction.

Two K7 and one K6: take A intersect B and A intersect C the K7s. They cannot coincide, else B,C share >=7. By the heavy-neighbour lemma of OVERLAP_EIGHT_TERMINAL, two intersecting K7s in A share exactly6, union K8 minus edge, universal K6 core all degree8 in A. Triple T6 equals B intersect C, all degree7 in B,C. At v∈T union degree=8+7+7−6−6−5+5=10, contradiction.

## 2. All three pair intersections K7

As above, if A's two K7s differ, they share six, universal core degree8 in A. The six common vertices must all be degree7 in B and C (terminal K7 pairs with A). But in B its K7s from A/B and B/C intersect in these six, hence are different overlapping K7s with universal core forced degree8, contradiction. Thus A's two K7s coincide, all three pair intersections equal Q=K7. For every v in Q,
    union degree = d_A+d_B+d_C−12 = 9 + number of its high member flags.
Hence all seven vertices degree7 in all three members, union degree9. Each has one neighbour outside Q in each member; those three neighbours are distinct because pair intersections equal Q. Exactly three G neighbours outside member union, all already precoloured non-j. Every vertex of Q is j-open with no uncoloured exterior neighbour.

No fourth membership at any v in Q: any triple including fourth member would again have all pair intersections the same common K7 (by this classification), forcing four distinct exterior neighbours at v in addition to six clique neighbours, union degree>=10. Thus Q is contained in exactly three unhit members, with no extra membership at any of its seven vertices.

## 3. Hyperedge cover (pairs plus safe triples)

Terminal member overlap structure may now include these special triple hyperedges. Use one hyperedge for a common K7 of exactly three members, not three separate pair edges. All other overlaps have pairwise membership. The underlying candidate sets are disjoint: a shared vertex of two hyperedges would imply a triple membership not equal to its unique common K7, or fourth membership, impossible.

For each triple edge all seven Q vertices are safe candidates, at most one neighbour in ANY of the three members outside Q, no uncoloured exterior neighbour. For pair edges K6/K8, six safe candidates from older notes. For terminal pair K7, every shared vertex high in at least one member is a safe candidate (union degree9, no uncoloured exterior neighbour, at most2 neighbours in either member outside overlap). Thus if at least FOUR of its seven vertices are high in either member, it has >=4 safe candidates. This condition automatically holds whenever one member has order<=29, but also for larger members when the shared K7 has <=3 vertices degree7 in both.

Choose an inclusion-minimal hyperedge cover of nonisolated terminal members: each selected edge has a private member, otherwise remove it. For a pair edge, every candidate can conflict with other classes only inside its non-private member (at most2 external neighbours). For triple, at most one per two non-private members, so <=2 as well. A candidate has no uncoloured exterior neighbour for its member union. Thus common conflict degree<=2; all classes size>=4, Haxell gives independent reserved-colour transversal for selected edges. No conflicts with any isolated terminal parts, same isolated j-open budgets as before.

**Improved scope:** for overlaps<=8 the only obstructive terminal shared-edge shape is a pair-only literal K7 with at least FOUR vertices degree7 in both members (and hence both order>=30). The earlier triple or large K7-pair exception has narrowed; the triple common all-low K7 is now completely covered, even for large members. If no such bad pair, H3 excluded, and the earlier H4 / T_j<2n0−10 with no fully H-supported member reduction applies (H=K4 all high d>=39). This is all-order structural progress, no universal 11-colour proof. General pair-only low-heavy K7 and intersection >=9 remain.
