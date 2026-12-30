# All-order simultaneous repair for distance-separated representatives

30 Dec 2026. H4-colorable original high graph; use full true Gallai locks and arbitrary representative mobility from DEGREE_LIST_GALLAI_REPRESENTATIVE_MOBILITY. **New arbitrary-length composition even when S is ONE connected component, not relying on component-incidence forests or two-port limits.** Uses no-low-K8 plus published critical density/degree arguments, no finite order search.

## 1. A useful analytical connectivity fact

Every vertex-8-critical graph F of maxdegree<=8 is 3-connected. It is connected and has no cutvertex by standard criticality/gluing color permutations. Suppose a 2-separator {x,y} splits F into two proper induced sides A,B sharing x,y, both 7colorable. If xy edge their colorings glue, impossible. Otherwise the possible equality relations on colors at x,y in A and B must be disjoint (permutation glues any agreeing relation). Thus wlog A forces equality and B forces difference in every 7coloring.

A+xy is non-7colorable; take 8-critical subgraph containing added edge (A already 7colorable). Minimum degree7 implies x,y each have >=6 original neighbors in A. B with x,y identified is also non-7colorable; an 8-critical subgraph must include merged vertex (B−{x,y} 7colorable), whose degree would have to be >=7. But each x,y has at most2 neighbors in B since total degree<=8. Merged degree<=4, contradiction. Hence 3connected. No assertion about 4connectivity.

## 2. Distance-separated batch theorem

Choose I one arbitrary representative from every full bad Gallai component, activate them independently. Suppose representatives are pairwise distance at least SEVEN in G[S+I] (infinite distance allowed). Then S+I is 7colorable, hence full G 11colorable.

Proof: no S vertex has two I neighbors (distance<=2 otherwise), so Delta(S+I)<=8. Suppose not 7colorable and take vertex-8-critical F. Every degree8 vertex in F is either a chosen representative in F or a saturated S vertex adjacent to one chosen representative in F (because baseline d_S<=7). Each representative has <=6 saturated S neighbors, hence with t=|V(F) intersect I| and q=#degree8(F),

    q <= 7t.

Necessarily t>=1 (S proper7colorable). F is not K8 (all original low, no-low-K8), nor 8-Ore (nontrivial 8-Ore Delta>=10). Gallai joins exclude all n<=14 just as in LOVASZ_SINGLE_DEFECT_REPAIR. Strong non-Ore Kostochka–Yancey bound gives

    5 n <= 26 + 7q <= 26+49t.

By §1, F 3connected. A closed radius3 ball in F contains at least14 vertices: radius1 contains >=8 (min degree7); each of spheres 2 and 3, unless ball is already entire graph, has >=3 vertices when there are vertices beyond it, because it is a separator. If ball reaches entire F it contains n>=15. Hence each ball size>=14 (the only potential last sphere smaller would mean whole graph and n>=15).

Distinct chosen representatives in F have distance>=7 (F subgraph of S+I), so their closed radius3 balls are disjoint. Therefore n>=14t. Combining with KY,

    70t <= 26+49t, i.e. 21t<=26.

Thus t=1; analytical single insertion S+v is 7colorable, contradiction. QED. In particular ANY failure with Delta<=8 must have two selected vertices at distance<=6 in the critical support. Arbitrarily distant local repairs cannot interact through long S paths in a non-7colorable way.

## 3. A sufficient selection theorem if all lock orders large

Define conflict graph on candidate vertices of true bad D: distinct D candidates v,w conflict if distance<=6 along a path whose internal vertices are all in S. If a transversal I avoids these conflicts, any shortest path in S+I between distinct chosen vertices of length<=6 would have consecutive I vertices connected by such a path, impossible.

Every candidate has exactly8 S neighbors, S maxdegree7, and each S vertex has at most12 candidate neighbors (loose bound). Counting nonbacktracking walks through S of length up to6 gives maximum conflict degree at most

    Dmax = 8*12*(1+7+7*6+7*6^2+7*6^3) = 174144.

This gross but finite bound is independent of |G|, high degrees and number of locks. By Haxell's independent transversal theorem (parts size at least 2 Delta), if EVERY bad component has at least348288 vertices, there exists independent transversal I in the conflict graph, and §2 repairs ALL of them simultaneously. The same applies with the much smaller actual conflict degree instead of this pessimistic maximum. [King's note on independent transversals](https://arxiv.org/abs/0911.1741) is one source for Haxell's theorem. No graph-order search implied; this excludes a whole arbitrary-size regime and proves any hypothetical H4 counterexample has at least one true bad Gallai lock smaller than that threshold (often actual conflict graph gives far smaller bound).

If small components exist, one may first choose reps there and delete all nearby candidates in other components, then apply Haxell to the remaining sufficiently large parts; resulting repairs of large locks cannot couple to each other or small reps at distance<=6. Need still address interactions within small clusters if their own insertion graph fails. Do not assume suitable transversal universally.

## 4. Next target

Use geometry and Gallai block structure to lower actual conflict capacities, or repair all local clusters of mutually nearby chosen vertices without generic order enumeration. This proof provides a real locality threshold: whenever selected reps are separated by only six S-edges, simultaneous repair is guaranteed at arbitrary total graph order. Prior component incidence forest/two-port theorems are complementary, often much stronger for dense local neighborhoods. Universal upper bound remains12.
