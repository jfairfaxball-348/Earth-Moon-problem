# Mixed terminal edge cover via star-constellation domination

29 Dec 2026, 04:58 UTC. **New all-order hitting theorem** removing the low-heavy K7 exception for a reserved colour absent from H. Also gives a smaller but unconditional-on-shared-degree H4 budget when terminal K7 classes have enough open vertices. It uses the exact star structure of the stronger obstruction in [Graf–Haxell, Theorem 2 and Definition 3](https://arxiv.org/abs/1811.02687), not merely the total domination count. Source rechecked: the constellation is an induced disjoint collection of stars, each centre has >=1 leaf, its leaves form a partial independent transversal of exactly m−1 of the m witness parts. Distinct centres have disjoint leaf sets.

Assume max original pair overlap<=9 and prior structural results OVERLAP_EIGHT_TRIPLES, OVERLAP_NINE_TERMINAL. Terminal intersections K6/K7/K8 as before, triples uniquely common all-low K7, no triple touches eight, no nine terminal intersection. Select inclusion-minimal hyperedge cover of all nonisolated terminal members. Three kinds of candidate classes:
- S safe: any K6/K8 pair, triple K7, or pair-only K7 with at least4 shared vertices high in either member. Use the safe candidates (>=4), each union degree9 and no uncoloured exterior neighbour. Because of the private member in selected hyperedge, at most2 conflicts to other selected classes, and **no edge to any isolated member's candidate**.
- A other pair-only K7: use ALL its reserved-j-open shared vertices, no assumption about degrees in either member. Underlying part size7. Every shared vertex high in one member is safe; a both-low vertex has union degree8 (six clique neighbours and one outside within each member, those two distinct). At least3 exterior neighbours already coloured non-j; thus at most ONE additional uncoloured neighbour outside the pair union. It has at most one neighbour in the non-private member outside Q. Hence any candidate has at most TWO conflicts, including at most one to isolated members. The high safe candidates also have at most2. Earlier edge-cover reasoning applies because these parts have exactly two memberships. The underlying candidate sets stay disjoint.
- I isolated member: all j-open vertices; at least n0−#its vertices in N_j. Conflict degree<=5.
No j used by low preselection, so open status determined only by high colour class j. All conflicts are equal-colour adjacency. Edges from S to I impossible.

Suppose there is no independent transversal. Use Graf–Haxell's constellation for a subset of m=a+b+i classes where a=#A, b=#S, i=#I. Its m−1 leaves occupy different classes. Every leaf has degree<=2 except I where <=5. Thus sum of leaf degrees <=2(a+b)+5i−2 (we may drop 2 because at least one class omitted, all degree bounds>=2). Every centre in an I-class MUST have a leaf in an A or I class, because S-I edges absent. Distinct centres require different leaves. Therefore number of such centres <=a+i. There are <=m−1 centres in all, and other centres degree<=2, so their total degree <=2(m−1)+3(a+i). The constellation totally dominates all vertices in these classes. Combining:
    total candidate count <=7a+4b+10i−4.
This is strictly sharper than multiplying all dominating vertices by max degree5.

## Reserved colour absent from H (H three-colourable)

All seven candidates of every A part open (no high/low selected j-neighbours), every S has >=4, every I has >=n0>=10 candidates. Hence total candidate count >=7a+4b+10i, contradiction. This **fully removes the large-large low-heavy K7 exception for H3 for all pair overlaps<=9**. It is independent of the BK preprint (still conditional on low-critical K8/Catlin exclusion and structural lemmas); H3 was independently excluded under BK in main.

## H four-colourable with small reserved-colour neighbourhood

Let T_j=|N_j| distinct low vertices adjacent to H colour j. Candidate sets disjoint, and only A and I lose vertices to N_j, so total candidate count >=7a+4b+n0 i−T_j. A witness with i>=1 would require
    T_j >= (n0−10)i+4,
currently >=17 at n0=23. If i=0, all conflict degrees<=2, so Haxell gives IT whenever all A classes have >=4 j-open vertices (S already >=4). Thus T_j<=16 and this simple terminal-open condition suffices. More generally any witness with i>=1 obeys the displayed budget; with T_j<=35 it has i<=2. For i=0 a multi-part witness obeys T_j>=3a+4; an empty A class requires all7 blocked and T_j>=7. This localizes the next issue for H=K4 (low high degree would imply T_j small).

Do not claim the full H4 <=9 closure: a bad terminal K7 pair with >=4 shared vertices in N_j can have fewer than4 j-open candidates, and the old dangerous seed method does not apply automatically to max overlap9. For H4 the larger T48 budget from overlap<=6 is separate. The refined constellation bound suggests prehitting precisely poorly open K7 pairs and the at most two isolated witness classes, rather than all larger overlaps. No universal bound improvement yet.
