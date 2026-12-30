# Boundary-supported exact color classes via three-set BK extension

30 Dec 2026, 03:41 UTC. A global arbitrary-order bridge from actual affine invariant space to exterior high graph, avoiding any need to assume exterior 10-colorable. Builds on [FREE_REGION_EULER_POTENTIAL.md](FREE_REGION_EULER_POTENTIAL.md), [PRODUCT_REGION_TERMINALS.md](PRODUCT_REGION_TERMINALS.md), and the original maximal-independent-set BK9 reduction. Conditional on owner-assumed BK9.

## Exact class forcing theorem

Let H be induced exterior of a hypothetical minimum Earth–Moon graph G. Ordinary vertices are original degree<=12. Let W be ANY selected set of ordinary vertices of current degree <=11 in H (e.g. ordinary support of all profiles from deleted regions, since any boundary vertex lost at least one neighbor). Suppose original-high vertices remaining in H have a proper partition C1,C2,C3 into independent classes (some empty allowed). For ANY independent I⊆W with no edge to C1, there is a proper 11-coloring of H in which one color class intersects W EXACTLY in I and the high set EXACTLY in C1.

Proof: Seed S1 by C1∪I and extend to maximal independent set in allowed induced subgraph excluding W−I and C2∪C3. Then extend C2,C3 successively to maximal independent sets of what remains, preserving other high seeds. Ordinary residual vertices outside W lose a neighbor in each of the three sets, so current degree <=9. Those in W−I may lose none to first, but began degree<=11 and lose one to each of next two, also <=9. All highs removed; no K9. BK9 gives eight colors on residual, reserve one per S_j. S1's intersection is exactly prescribed. No restrictions on order or original high degrees.

If exterior high graph is 2-colorable, we can instead seed ANY independent high subset J in first, partition remaining highs into two classes in second/third, and same conclusion with C1=J. Thus can realize empty J,I or any singleton high or ordinary W vertex as EXACT weighted-support portion of one color class.

## Consequences for actual linear invariant profiles

Let w∈I_11(H) supported on W and the high vertices, with equal class weight s. In ANY coloring, each color class weight s. The theorem forces

    sum_{h∈C1} w_h + sum_{u∈I} w_u = s

for every compatible independent I. Compare empty I to singleton {u}: nonzero-weight ordinary u must have a neighbor in C1. Since C1 arbitrary high class and proper 3-coloring arbitrary, EVERY ordinary nonzero boundary weight vertex must see ALL THREE HIGH COLORS in every 3-coloring of exterior highs. Also each high class weight exact s. Total high weight=3s, total ordinary weight=8s.

If exterior highs 2-colorable, take exact empty support class to get s=0, then each singleton to get all ordinary and high weights zero. Thus **no nonzero linear invariant supported on boundary ordinary vertices and arbitrary highs can survive in an exterior whose high graph is bipartite**, even if exterior is 11-chromatic. This improves FREE_REGION_EULER_POTENTIAL's boundary-clique criterion: any full-payment affine region with some nonzero boundary profile reduces if the remaining highs are bipartite, independent of internal average degree / Euler potential. Since any nonzero total s of a lock profile guarantees nonzero boundary aggregate, that suffices. Still need force region occurrence and profile activity.

For a FULL-PAYMENT AFFINE region D in original counterexample, exterior profiles w_u=sum_{v∈D~u}p_v belong to I_11 by actual lock identity. Ordinary support W automatically current degree<=11. This theorem therefore applies SIMULTANEOUSLY to all profiles retained under arbitrary merges/growth, not merely one selected polynomial.

**Four-high K4 special.** If D contains one high and leaves other three highs K3, every ordinary exterior vertex with nonzero aggregate in ANY retained profile must be adjacent to ALL THREE remaining highs. At each of those highs separately, aggregate profile weight exactly equals total profile sum s. Thus each such boundary region forces a rigid threefold high-neighbor coverage, much stronger than the earlier pair-cover condition. For example for a clean wheel with parity profiles, each remaining high has aggregate center−#even rims=1−ell/2 and center−#odd rims=1−ell/2, so at least ell−2 rim contacts (and more with center). For a saturated fan macro, each of its f local parity profiles requires every remaining high to have at least (r_i−1)/2 even-rim contacts in fan i. Ordinary nonneutral outside connector touches all three highs; a fully neutral one still needs center balances in all profiles. These are genuine constraints on arbitrary-size exterior, potentially charge root families to high excess.

For PRODUCT_REGION_TERMINALS, exact class forcing also gives a combinatorial necessary condition EVEN WITHOUT global spare colors: for every proper high 3-coloring, class C_j and compatible independent I⊆W, at least one component's weight sum on C_j∪I equals its s (otherwise all affine factors fail at that single class and product nonzero). If we can choose an independent I hitting every zero-total factor with a noncancelling sum, this may force simultaneous extension of many anticomplete regions. No finite n bound; actual combinatorial occurrence remains.

This uses BK9, not list-BK. A critical correction: first maximal independent set is taken in graph excluding other support ordinary vertices; they need only the next two maximal-set losses because each already has current degree<=11. Do not mistakenly exclude arbitrary current-degree12 vertices from first class. 
