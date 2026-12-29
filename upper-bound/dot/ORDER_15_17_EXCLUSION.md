# Extending the unknown-member minimum order to eighteen

29 December 2026, 00:10 UTC. **Restricted finite theorem, elementary proofs plus exhaustive computation; no independent external referee.** Extends ORDER17_64_65.md to *all* edge counts and independently replays the old orders 15 and 16. The present result concerns 8-critical graphs, not the full Earth–Moon bound. No BK9 and no biplanarity assumption needed in the graph theorem.

## Theorem

Every vertex-8-critical simple graph of maximum degree ≤8 on at most 17 vertices is either K8 or C5[K3] (Catlin's graph). Consequently, given the repository's no-low-K8 and no-low-Catlin results, every residual unknown 8-critical member F has at least **18 vertices**. This replaces the previous unreviewed order-15/16 exhaustive exclusion by a different argument and adds the new order 17.

As in ORDER17_64_65.md choose an edge-minimal 8-chromatic spanning subgraph; it remains vertex-critical with maximum degree ≤8. If it is Catlin it is 8-regular, so no edges were deleted. If it is K8 the order is eight and nothing can have been deleted. We can thus assume edge-critical F, non-K8. A nontrivial 8-Ore graph has max degree≥10 by last composition, and the non-Ore KY theorem gives e≥ceil((27n−13)/7). For n=15,16,17 the ranges are 56–60, 60–64, 64–68.

At most 14 vertices: Gallai implies a nontrivial join unless complete. For a p-critical factor and the other q-critical part, p+q=8; maximum degree eight implies the other part has ≤q+1 vertices. Criticality excludes order q+1, so it is Kq; symmetrically the first is Kp. Hence only K8.

## 1. Hand reduction when there is no K7

For n=16 or 17, there is an independent triple T by 7-colouring F−v (n−1>14). For n=15, consider also the possibility of independence number ≤2. In that case the complement Q is triangle-free. Since F has no K7, every neighbourhood in Q is an independent set in Q of size≤6, so deg_F≥8 and F is 8-regular. Thus Q is 6-regular on 15 vertices, and cannot be bipartite (one side would yield a K8 in F). Let C be its shortest odd cycle of length l≥5. It is induced; any outside vertex has at most two neighbours on C, since three or more yield an odd gap of length at most l−4 between consecutive neighbours around C (all gaps≥2 by triangle-freeness), hence a shorter odd cycle. The sum of Q-degrees on C is therefore at most 2l+2(15−l)=30. Since it is 6l, l=5 and every outside vertex has exactly two cycle neighbours. Label each vertex by the cycle vertex whose two neighbours it sees (the cycle vertices themselves receive their own label). Same-type and distance-two-type vertices share a cycle neighbour, so no edge joins those types in the triangle-free Q. Edges are possible only between consecutive types. The five neighbourhood size bounds give |V_{i−1}|+|V_{i+1}|≥6 for every i; their sum is 30 exactly. All five equalities force each type to have size three and all consecutive cross edges present, giving a balanced blow-up of C5. The complement is C5[K3]. This establishes the exceptional n=15 case.

Otherwise choose independent T of size three and an edge- and vertex-7-critical J⊆F−T. Now |J|≤14. We use the total available degree slack of J in F, namely at most 8|J|−2e(J) edges from J to its complement, even if F[J] has additional edges.

- If |J|=14 (requires n=17), J is not 7-Ore: such orders are 1 mod 6. Kostochka–Yancey Theorem 6 gives e(J)≥ceil((40*14−16)/12)=46, hence slack≤20. But exterior T consists of three independent vertices each of degree≥7, requiring 21 cross edges. Impossible.
- If |J|=13, n=16 or 17. In n=16 the exterior T requires ≥21 cross edges; in n=17 the four exterior vertices contain T and have at most three internal edges, so require ≥28−6=22 cross edges. KY gives e(J)≥41; slack≤104−2e(J) forces e(J)=41. This is the exact 7-critical extremal edge count, hence J is 7-Ore by Theorem 6 of [Kostochka–Yancey](https://arxiv.org/abs/1408.0846). Since its order is 13, it is one Ore composition of two K7. In the last split the 6 neighbours of the split vertex are distributed onto two endpoints each already of degree five, so max degree eight forces a 3+3 split. Both endpoints have degree eight in J and no exterior neighbours. Also F induces J: one additional edge within J would use two units of slack, leaving at most 20 cross edges, impossible. Properly 7-colour J with the two nonadjacent split endpoints sharing a colour p: colour the K6 from the split-side copy with the six other colours, and the five vertices of the deleted-edge-side K7 with any five of those. If n=16, give the independent exterior T colour p. If n=17, equality in slack/cross bounds forces the exterior four vertices to induce a star with T its leaves and all four of degree seven. Give T colour p and colour the centre with a different colour absent from its four J neighbours. This colours F with seven, contradiction.
- If |J|≤12, the Gallai join argument from ORDER17_64_65.md applies verbatim: if no complete factor, only 3+4 noncomplete factors are possible with excess order≤2, contrary to indecomposability of the 4-critical factor at order six. Otherwise a universal vertex forces |J|≤9, and no K7 forces exactly K4∨C5. F induces this subgraph (a chord yields K7), the four apexes have degree eight and no outside neighbours. Exterior has ≤8 vertices and no K7, hence is 6-colourable; using its unused seventh colour on two independent cycle vertices, two other colours on the remaining edge+isolate, then the remaining four on the apexes, 7-colours F (full detail in earlier note).

Thus any non-Catlin F in the stated orders must contain K7.

## 2. Complete finite check with K7

Let S be the complement of vertex set of the K7, of size m=n−7∈{8,9,10}; Q=complement F[S], q=e(Q). Each clique row has exactly one or two neighbours in S. If e=e(F) and D is the degree-eight set in S, write

    base=21+binom(m,2),
    Csum=e−base+q,
    c_i=d_Q(i)+8−m+1_{i∈D},
    |D|=e−base−q−m(8−m).

Necessarily 7≤Csum≤14, 0≤c_i≤6. For n15 generate Q (m8) with q≤7 and d_Q≤6; for n16 Q (m9) with q≤11, d_Q≤7; for n17 Q (m10) with 9≤q≤16 and 1≤d_Q≤8. These bounds follow directly from the edge range, Csum range and D cardinality. All other variables are tested exhaustively. For graph labels Q and every admissible subset D:
1. Exclude K8 entirely in S.
2. Require F[S−D] to be a Gallai forest, necessary from the induced least-degree graph of F.
3. Test possible partitions of S into exactly seven nonempty cliques of Q (i.e., independent sets in F[S]). There is one pair for m8; either two pairs or one triangle for m9; and three pairs, a triangle+pair or one K4 for m10. Hall's failure needs one part with sum c_i≥7, or two parts with sum c_i≥6 each and Csum≥13, because each clique row has at most two cells. If a partition has no such possibility, reject the degree profile independently of the actual assignment.
4. Enumerate all remaining sorted multisets of seven row masks of size one/two, with the prescribed column counts c_i. Try exact list-colouring of S with clique colours fixed. Reject if colourable; otherwise check K8 in the full graph. Sorted rows only quotient label permutations of the K7. No structural pruning or heuristic search is used at this final step.

The primary exact scripts are [k7_capacity15_all.cpp](k7_capacity15_all.cpp), [k7_capacity16_all.cpp](k7_capacity16_all.cpp), [k7_capacity17_all.cpp](k7_capacity17_all.cpp), with [k7_attachments15.cpp](k7_attachments15.cpp), [k7_attachments16.cpp](k7_attachments16.cpp), [k7_attachments.cpp](k7_attachments.cpp) for respective orders. Results:

| F order | Q graphs | valid degree profiles | Gallai rejected | Hall safe | unresolved degree profiles | row multisets | 7-coloured | K8 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 15 | 214 | 9,166 | 5,582 | 3,488 | 96 | 1,705 | 1,705 | 0 |
| 16 | 6,252 | 436,924 | 312,307 | 124,569 | 48 | 1,033 | 1,033 | 0 |
| 17 | 422,828 | 45,495,475 | 33,874,558 | 11,620,698 | 219 | 621 | 597 | 24 |

No unresolved row multiset in any order. The graph generation uses nauty geng 2.8.9. This is an exhaustive finite proof with unreviewed code and hand derivations, not a proof of unrestricted maximum-degree-eight case.

## Replay

Compile C++ with g++ -O3 -std=c++17. With official nauty geng built as before, use:

    ./geng -q -D6 8 0:7 | /tmp/k7_capacity15_all > survivors15.txt
    ./geng -q -D7 9 0:11 | /tmp/k7_capacity16_all > survivors16.txt
    ./geng -q -d1 -D8 10 9:16 | /tmp/k7_capacity17_all > survivors17.txt
    /tmp/k7_attachments15 < survivors15.txt > unresolved15.txt
    /tmp/k7_attachments16 < survivors16.txt > unresolved16.txt
    /tmp/k7_attachments < survivors17.txt > unresolved17.txt

All three unresolved files are empty. The corresponding survivor lists contain 96, 48, 219 rows and are stored in the branch. Note the initial restricted 64/65 computation has 164 rows, not the full 219.

## Implications for the current Earth–Moon route

- Subject to Theorem 16 and the Catlin exclusion, unknown residual F now has order at least **18**, rather than 17. In the fixed supported F* route, q(B)≥12+ceil((27*18−13)/7)−2*18=44, and q(T)≥12+ceil((27*18−13)/7)−3*18=26 for union of any three carrier colour classes.
- In combination with SMALL_CARRIER_ENUMERATION, **every carrier of order at most ten is excluded from the fixed fully-supported obstruction**. The earlier finite filter said all order-10 carriers force F* order 17; now impossible. The small carrier geometry and aggregate models need not be rerun for these orders.
- In the triple-singleton overlap reduction, plug n≥18 into the existing bounds: integral e(F)−2n≥32, a type-A two-member witness then requires q≥76−(P_A−r_A). The previous proof gives P_A−r_A≤1 for b=0 and rules out b=1 by the saturation argument, while 151a+42b≤7(q−22) implies a≤2 at q≤74. Hence the previous q≤70 threshold can be raised to **74** with no other change. This improves the large-overlap-or-fixed-obstruction theorem, not the universal bound.

**Independent replay completed:** [k7_capacity_independent_all.cpp](k7_capacity_independent_all.cpp) uses articulation deletion to decompose blocks (rather than Tarjan), and recursive weighted clique-cover DP rather than enumerated edge/triangle/K4 patterns. Compile with `-DORDER=15`, `16`, or `17` and pass the same geng input. All three output lists were byte-for-byte identical to the primary lists (diff exit 0). [k7_attachment_independent_all.py](k7_attachment_independent_all.py) enumerates row multiplicities independently and checks colouring via DP over independent colour classes rather than vertex DSATUR. Run `python k7_attachment_independent_all.py < survivors17.txt` (and similarly for 15/16). It independently reproduced all counts: 1,705/1,705 and 1,033/1,033 coloured at orders 15/16, and 597 coloured plus 24 K8 at order 17 (621 total). Zero unresolved. This is independent algorithm replay within the project, not external peer review. No external novelty claim. It remains possible that larger unknown 8-critical graphs exist, and large intersections, carriers >10, non-4-colourable H, and full Theorem 16 audit remain open.
