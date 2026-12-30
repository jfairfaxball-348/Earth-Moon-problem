# Board rainbow exterior density forces many low K4-supported boundary positions at large order

30 Dec 2026. H=K4, one-defect board K, any ordinary induced 8critical F⊆K; q=#degree8(F), n=|F|. Every degree8(F) has exactly four exterior R contacts with forced rainbow labels (BOARD_ALL_EIGHT_VERTICES_RAINBOW), all original d12. This is all-order incidence counting, not graph enumeration.

## 1. If degree8 support sees only original highs, bounded critical order

Write l for total number of incidences from degree8(F) to original LOW exterior vertices in R. All other such incidences go to the four original highs H. The induced subgraph F∪H has at least e(F)+(4q-l)+6 edges, biplanar upper 6(n+4)−12. Using 2e(F)=7n+q:

    9q−2l <=5n+12.

Non-Ore Kostochka–Yancey gives 7q>=5n−26, hence

    q <=19+l.

In particular if EVERY degree8 F vertex is complete to the four highs (l=0), then q<=19 and n<=(26+7q)/5<=31. This is a rigorous all-order reduction to a bounded critical support *under that actual high-only boundary condition*, not generic order scanning. If l small, same bound n<=floor((159+7l)/5). For order unbounded, low exterior incidence l>=q−19 must grow.

## 2. Stronger count if K-component itself 8critical

Assume the ENTIRE board K is itself an 8vertex-critical graph. (If only its relevant connected component is critical, the argument below needs the additional condition that every active R vertex's nine K contacts lie within that component; do not count contacts to other K-components.) Then ALL degree8 vertices P are movable deletion candidates. Each original LOW R-vertex z adjacent P has d_K(z)=9, degree_R3, and P-neighbors form CLIQUE of size l_z<=6 (no-low-K8); by forced candidate transfer. Let Z be these active low exterior positions, m=|Z|, l=sum l_z. Add Z to K∪H. Each contributes exactly9 K contacts (including all l_z P contacts); distinct edges. H contributes 4q−l contacts to P and its six internal clique edges (other high contacts ignored). Biplanarity gives

    e(K)+6+4q−l+9m <=6(n+4+m)−12,
    9q+6m−2l <=5n+12,
    q <=19+l−3m =19+sum_(z in Z)(l_z−3).

Any actual edges inside Z or from Z to H would further reduce RHS one per counted edge. We do not assume active Z is independent. Thus if every active low sees at most THREE degree8 K vertices, q<=19, n<=31 EVEN IF large low exterior set exists. If q>19 then sum positive surplus from active lows with >=4 P neighbors is >=q−19 (negatives may make needed surplus greater). Since l_z<=6, there are >=ceil((q−19)/3) distinct active low boundary vertices each complete to a clique of at least4 degree8 K vertices. Each such vertex with its support is a dense original-low patch, forced in arbitrarily large critical boards. This is a genuine structural occurrence dichotomy, not just density of arbitrary graph.

For a board K not itself critical, the active cubic property is only known for low neighbors of common candidates J; the clique-fiber statement also needs common-deletion or pair-hitting condition. Don't automatically substitute degree8 of arbitrary F for P in second count. First count works for ALL F witnesses.

## 3. Next

Exploit dense low boundary cliques K5/K6/K7 using prior geometric/list reductions or show their incidence cannot sustain the required surplus. High-only/small-l regime is now bounded by a theorem rather than an open-ended finite-order sweep. No claim all actual boards are critical or satisfy boundary restriction. Universal bound remains12.
