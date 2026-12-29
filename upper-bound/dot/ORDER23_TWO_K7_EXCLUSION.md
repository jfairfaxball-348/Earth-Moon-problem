# Order23 E87/88: two K7s excluded by complete primary capacity sweep

29 Dec 2026, 04:44 UTC. **Complete primary exact enumeration, independent replay partially complete (125/128 matching shards at time of writing).** Three K7s were already excluded in ORDER23_THREE_K7. This result is only for the two E87/88 profiles remaining for carrier12, not all order23 edge counts.

Let C,D be two different K7s in vertex-8-critical F, order23, maxdegree8. Earlier disjointness theorem (through30) and at-most-one-low (through29) apply. Let R=F−(C union D), |R|=9. Let Q=complement F[R], q=e(Q), h_C,h_D in{6,7}, h_R=2E−161−h_C−h_D. Let r=e(C,D). Counting gives
    e(F[R])=105−E+h_R+r,
    q=E−69−h_R−r.
For each v∈R, its neighbour capacities x_v,y_v in C,D are each <=5 (otherwise overlapping K7), with
    x_v+y_v=d_Q(v)−1+epsilon_v,
    sum x=7+h_C−r, sum y=7+h_D−r,
where epsilon_v is degree-eight flag. h_R is in 0..3. Q has no independent7 (third K7 excluded). Its complement induced on low R vertices is a Gallai forest. q>=3: if q<=2, a vertex cover of size<=2 gives independent7; q<=19 from formula. We enumerate a safe superset by allowing arbitrary nonnegative row cross-degree histograms for the two cliques (rows with cross-degree b=0,1,2, total7 rows and sum r).

## Capacity coloring

F[R] is 7-colourable by criticality, so Q has a partition into seven independent-set colours of F[R], i.e. exactly a Q triangle plus six singletons or two disjoint Q edges plus five singletons (any smaller colour count split classes). Each part is a clique in Q. For such partition use the same capacity Hall filter as ORDER22_TWO_K7_EXCLUSION: for each of seven colours j define alpha_j total x on its class, beta_j total y. Choose at most one exceptional colour e. In first clique C, permit a row of cross-degree b to use j only if b<=t_j=min(2,5+[j=e]−beta_j), besides R lists. Then second clique D has lists>=5; each colour forbidden on <=5 rows except at most one <=6, so Hall. First-clique universal Hall test identical to preceding theorem: a deficient subset of k rows with s_b counts of types 0,1,2 needs 8−k entirely forbidden colours; a colour j must have sum_{b<=t_j}s_b<=alpha_j, and for any occupied row type b, <=2−b of the deficient colours with t_j>=b. Primary checks counts by thresholds, alternate enumerates forbidden colour subsets and chooses highest admissible row types first, minimizing all prefixes simultaneously. Try both clique orientations and all exceptions. A capacity profile is safe if for every possible pair of cross histograms some partition works. This checks ALL actual attachment matrices without constructing them.

Fast partial-split prune:
- r0: one Q triangle with both merged capacities<=6, or two disjoint Q pairs with each merged capacity<=5, guarantees independent clique Hall (all singleton capacities<=5, at most one exceptional colour can be forbidden on6 rows).
- r1/2: one Q triangle with merged capacities<=5 works by exactly the earlier single-merge proof, treating merged colour as exception, other singleton total capacities<=8. For two pairs each merged capacity<=4, take no exceptional colour: each merged colour beta<=4, alpha<=4, so at most one extra row b2 excluded, column forbidden on <=5 rows. Singleton beta4 similarly alpha<=4, singleton beta5 has alpha<=3 and at most two cross-active rows. beta<=3 requires no extra. First-clique b0 rows list>=5; b1 rows lose <=1 actual R colour plus <=2 extra beta5 colours (total beta<=14−r), b2 lose <=3 extra beta>=4 colours. Thus all lists>=4, at most two short lists. Hall by k<=4, k5 includes size>=5; k6/7 from column bounds. Second clique as above. These tests depend only on completed merged-part capacities, safe to prune a partial split without counting its descendants as completed leaves.

## Reproduction and results

[twoK7o23.cpp](twoK7o23.cpp) and [twoK7o23alt.cpp](twoK7o23alt.cpp) use the above filters, with independent recursive/Tarjan Gallai checks and independent threshold/forbidden-subset Hall tests. Primary preprune scans actual missing-graph edges/triangles; alternate scans already constructed seven-part partitions. Run nauty2.8.9 geng -q 9 3:19 i/128, for ALL i=0..127, pipe each shard to compiled executable.
Complete primary totals:
    Q graphs 186,753
    admissible E,h_C,h_D,epsilon configs 555,708
    completed capacity splits 101,286,113
    Hall-safe completed splits 101,286,113
    residual splits 0
    early-pruned PARTIAL branches 611,339,429
Thus no two-K7 member in the target profiles by primary finite proof. The independent replay has 125/128 complete shards exactly matching primary counts and zero residuals; 3 long shards currently still underway. [twoK7o23replay.txt](twoK7o23replay.txt) has every primary final line and independent checkpoint lines. No claim of independent FULL completion yet, and no lower-bound search or construction.

Combined with three-K7 hand proof and no-K7 J-order computations, remaining target carrier profiles require **exactly one K7** (subject to independent audit of the primary finite computations). Order23 at other edge counts and all-order problem remain open.
