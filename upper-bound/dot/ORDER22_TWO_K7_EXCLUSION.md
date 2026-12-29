# Order22: two or more K7s impossible

29 Dec 2026, 03:27 UTC. **Complete finite capacity reduction, independently replayed.** Only exactly one K7 remains at order22, by ORDER22_NO_K7_FINAL. No universal theorem.

By DISJOINT_K7_SMALL_F and K7_AT_MOST_ONE_LOW, all K7s disjoint and each has six or seven degree-eight vertices. Outside vertex sees at most five vertices of a K7, else overlapping K7.

## Three K7s
If P,Q,S three K7s, one vertex v remains. Give v colour p. In each clique choose p representative missing v with all three mutually nonadjacent. Their candidate sets sizes>=2, total>=13 as d(v)<=8. Sorted sizes a<=b<=c have b>=3 (two size2 would give ten neighbours of v) and c>=5. Greedy choose first, next avoids <=2, last <=4 neighbours because clique vertices have <=2 exterior neighbours. Colour the three cliques in order, each p representative fixed. Remaining six rows have lists>=4 among six other colours; each colour forbidden on <=4 rows by earlier cliques (at most2 exterior neighbours of each colour in each prior clique). Hall k<=4 trivial; k5/6 all six colours in union. Contradiction.

## Exactly two K7s: capacity profiles
For disjoint P,Q and R remaining eight, E=e(F), hP,hQ∈{6,7}, hR=2E−154−hP−hQ (0..8), r=e(P,Q). K=complement F[R], q=e(K). Counting gives e(F[R])=98−E+hR+r, q=E−70−hR−r; 1<=q<=14, and K no independent7 (third K7). cP_v+cQ_v=d_K(v)+epsilon_v, each capacity<=5; sum epsilon=hR, sums cP=7+hP−r, cQ=7+hQ−r. Swap P,Q if needed for hP<=hQ. Enumerate all such profiles and possible cross-degree row histograms b2 (#rows with cross-degree2), b1=r−2b2, b0=7−r+b2, each nonnegative. Allow infeasible histogram pairs, a safe superset.

K-edge xy means nonadjacent F[R] pair; give xy one colour, six others distinct. For each of seven colours j let alpha_j total cP of its group, beta_j total cQ. Test pair alpha,beta<=6 (only sufficient). To colour P then Q, choose zero or one exceptional colour e. A row of P with b cross neighbours may use j only if b<=5+[j=e]−beta_j, besides actual R list. Then Q has lists>=5, each colour forbidden on <=5 rows except at most one <=6, so Hall Q succeeds.

Guarantee P Hall for ANY row attachment with given capacities: t_j=min(2,5+[j=e]−beta_j); skip if negative. A deficient subset of k P rows with s0,s1,s2 rows of cross-degree0,1,2 must have >=8−k colours completely forbidden. For any such colour j required R incidences are sum_{b<=t_j}s_b<=alpha_j. For any occupied row type b, number of chosen forbidden colours with t_j>=b must be <=2−b (its remaining R slots). Primary twoK7cap.cpp tests all s0,s1,s2, counts eligible colours by threshold and applies row bounds. Alternate twoK7capalt.cpp tests each forbidden-colour subset J of size8−k, keeps permissible row types, greedily chooses k rows largest b first (minimizes all prefix sums simultaneously), tests alpha bounds. Independent equivalent calculations. Both try all exceptions and either order of P,Q. If some R pair works for every actual possible b histogram pair, profile excluded.

Fast prune: r0, any K-edge pair with alpha,beta<=6 gives separate clique Hall colourings (lists>=5, only paired colour possibly forbidden on6 rows). r1/2, pair alpha,beta<=5 works using pair as exception. For singleton beta<=3 no extra P exclusions; beta4 alpha<=4 and at most one b2 row; beta5 alpha<=3 and at most two b>=1 rows (because cP+cQ<=8). Thus each singleton forbidden on<=5 P rows, exceptional pair <=6 (threshold>=1, at most one b2). P b0 list>=5, b1 at most1 R exclusion plus <=2 singleton beta5 extras, b2 at most floor((14−r)/4)<=3 extras, all lists>=4, at most two shorter than5. Hall P holds (k<=4 obvious; k5 has some size5 list; k6/7 by column bounds). Q as above. Prune independent of unassigned other capacities.

## Complete runs and exceptions
nauty2.8.9 geng -q 8 1:14, eight residue shards i/8. Both implementations agree per-shard counts and residual lines:
    6995 K graphs, 1,224,445 (E,hP,hQ,epsilon) configurations
    457,491,258 completed capacity splits
    457,491,256 Hall-safe, 2 residual
    175,251,773 early-pruned PARTIAL branches (not completed splits).
Only two residual lines differ by P/Q swap:
    G?ouPg 88 7 7 255 0 0 0 0:3 0:3 3:0 3:0 0:4 4:0 0:4 4:0
    G?ouPg 88 7 7 255 0 0 0 3:0 3:0 0:3 0:3 4:0 0:4 4:0 0:4
K consists of two disjoint diamonds K4−e, each group of four R vertices attached exclusively to one P/Q. F[R] within each group has only one edge between its c3 vertices, and complete join between groups. r0. Select a nonadjacent pair in each group whose union of clique-neighbour sets has size<=6: if a c3,c4 pair has intersecting sets then union<=6; otherwise all four such cross pairs disjoint, forcing two c3 sets equal, two c4 sets equal complement, so c4,c4 pair union4. Colour selected pair together, remaining two vertices distinct, three colours per group with disjoint palettes. Each P,Q clique now independently has lists>=5, only paired colour may forbidden on6 rows, others<=4. Hall extends. Contradiction.

Reproduce g++ -O3 -std=c++17 each script; geng -q 8 1:14 i/8 | executable for i0..7. Exact per-shard counts and residual lines twoK7cap_replay.txt. The proofs need outside review; unique K7 remains.