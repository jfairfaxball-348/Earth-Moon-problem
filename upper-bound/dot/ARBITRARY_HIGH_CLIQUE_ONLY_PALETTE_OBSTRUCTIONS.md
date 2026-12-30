# All-order clique-only degree-list obstructions for ARBITRARY high graph

30 Dec 2026. **Substantial generalization of TWO_SMALL_PALETTE_GALLAI_TERMINATION: four or more palettes, arbitrary original high set / high degrees, no BK and no-low-K8 required.** Uses minimum potential plus Rabern/Catlin-style first return, with a new choice avoiding the sole adjacent return marker. This is a structural reduction, not full 11-colorability.

Prior art for unrestricted bounded-degree partition methods: [Rabern, A note on vertex partitions](https://landon.github.io/graphdata/Papers/partition_note.pdf), and [Partitioning and coloring graphs with degree constraints](https://landon.github.io/graphdata/Papers/partitioning_coloring.pdf). We prove the fixed-high adaptation, including its special return-avoidance mechanism.

## Theorem

Let original L vertices have total degree 11 or12; fix a proper 11-coloring of the complementary high set H (no degree restriction on H). Partition the labels into k>=4 nonempty palettes of sizes summing11. There exists an assignment of all L vertices to palettes, preserving fixed H palette memberships, such that:

1. Every low vertex has total same-palette degree <= palette size, so its list after fixing high colors is at least its degree in its same-palette low component.
2. Every uncolorable such connected low component is a **clique**, not a multiclique Gallai tree or long odd cycle.
3. The partition simultaneously globally minimizes Lovasz potential Phi and total number b of bad low components among Phi minima.

This applies for example to palette sizes (3,3,3,2) or (3,2,2,2,2) for arbitrary high coloring (even if H requires many colors). In a hypothetical Earth–Moon counterexample at least one clique defect remains.

## 1. Variational facts

Phi=sum_i[e(P_i)-r_i |P_i intersect L|], minimize, then b, then h=#bad NONCLIQUE low components, then c=#connected same-palette low components. As in MULTIPALETTE_LOVASZ_DEFECT_MOBILITY, own excess d_i(v)-r_i <=0 at Phi minimum. For saturated low x, all palette excesses nonnegative, sum0 for d11 or1 for d12. Thus it has **at least k−2>=2 zero-cost destinations** distinct from its own palette (every destination except possible unique +1).

If two saturated lows x,y in different palettes are adjacent, each must have the other's palette as its UNIQUE forbidden destination: moving either at zero cost otherwise exceeds the other's cap. In particular both d12. Moreover saturated cross-palette neighbors of any saturated x form a clique, all in the same forbidden part. Proof: if two nonadjacent y,z such neighbors, flipping x to their part and y,z to x's part costs 3−4<0 (each single costs1, two initially-cross edges counted twice, y,z nonadjacent). Contradiction. This uses only low switches, fixed highs harmless.

If a marked bad nonclique component A exists, any noncut x in it can move to any zero destination. Removing x repairs A−x by degree-list surplus. Every destination low component touched was previously good (zero move cannot add neighbor to a saturated low). By minimal b,h the new merged component must be bad nonclique. By minimal c it must involve EXACTLY ONE preexisting low component D (at least one because new bad nonclique, at most one since source A−x remains connected). Thus all chosen zero switches preserve Phi,b,h,c. The moved x is noncut in new A'=D+x, so there is another noncut y not adjacent x (Gallai tree fact: if one odd-cycle block nonclique choose nonneighbor; if multiple blocks choose private vertex of another leaf block). This selection needs no arbitrary order bound.

## 2. Construct a nonadjacent-return sequence

Let P_t be partition before move t, A_t its marked bad nonclique component in part i_t, x_t its chosen noncut mover. When x_t moves, its leftover B_t=A_t−x_t is a connected good component. New A_{t+1}=D_t+x_t, where D_t is exactly one low component of destination part existing before move. Choose x_{t+1} noncut and NONADJACENT to x_t.

Until a return D_t=B_s for some s<t, every move goes into a fresh previously untouched low component. At P_t, each earlier mover x_s (s<t−1) remains in B_{s+1}, because next mover x_{s+1} was nonadjacent it and no later return has occurred. It is still saturated: it had saturated degree immediately after its own move, and removing its nonneighbor successor did not change that degree. These B_{s+1} are distinct connected low components. The immediately prior mover x_{t−1} is in A_t and nonadjacent x_t by selection. Hence:
- prior movers in x_t's own part are nonadjacent x_t (distinct components or marker nonadjacency);
- prior movers adjacent x_t in DIFFERENT parts are saturated cross neighbors, so all in one forbidden palette and form a clique by §1;
- but any two such earlier movers are in distinct low components of that same palette, thus nonadjacent, contradiction.

Therefore x_t is adjacent to AT MOST ONE earlier mover. A destination containing an earlier leftover B_s is 'bad return' only if x_t adjacent x_s. There can be at most one such candidate destination (each zero destination touches exactly one component). Since >=2 zero destinations exist, choose one avoiding the sole possible bad return. It either visits a fresh original component or returns to B_s with **x_t NONADJACENT x_s**. Finite number of original components forces a first return eventually. We now show any such nonadjacent return contradicts Phi minimality, independent of which palettes were involved. There is no assumption the wandering magically terminates.

## 3. General first-return contradiction (different departure/arrival palettes allowed)

At P_s before x_s departed, A_s=B_s+x_s is bad in part i=i_s. At P_t before return, x_t is in part j=i_t != i and touches exactly B_s in i. Both A_s and B_s+x_t are bad low components with the same fixed high labels in part i. For z in B_s, its degree within B_s plus the fixed same-part highs has deficit from r_i exactly1 if z adjacent the added vertex, else0, because bad component is saturated. Thus x_s and x_t have **identical nonempty neighbor sets in B_s**. Choose z in their common set.

Define X={x_l: s<l<t, i_l=i}, all intermediate movers OUT OF i. At P_s they occupy distinct untouched low components of i, none A_s; hence independent. For each x_l, its own same-part degree at P_s is r_i: at move time it was saturated and nonadjacent the carried marker x_{l−1}, so the neighbor degree inside its originally untouched component plus fixed highs was already r_i. At minimum P_s a saturated low has >=k−2 zero-cost destinations. **We do NOT need to replay its original destination.** Move each x_l in X out of i to ANY zero-cost destination at P_s. Since X is independent, their degrees in all palettes unaffected by one another's moves, so each move remains zero. Let P* be resulting Phi minimum.

At P_s original x_t lies in an untouched low component of part j, possibly same original component that later receives x_{t−1} marker; it was saturated at move time and nonadjacent marker. Thus its j-degree at P_s was r_j. Moving X (all initially from i) cannot lower j-degree, and P* is Phi-minimum so cannot raise it beyond r_j; degree remains exactly r_j.

At P_t the i-neighbors of x_t consist ONLY of vertices in B_s and fixed highs of i, because its move touches exactly B_s low component. Between P_s and P_t, i lost x_s and X and gained other earlier moved vertices, except any later moved markers which were not selected (every x_l comes from fresh original component, each moves once before return). All gained vertices remaining in i at P_t are in components other than B_s, so nonadjacent x_t. By return choice x_s is nonadjacent x_t. Consequently x_t's i-degree at P* is exactly its i-degree at P_t, namely r_i (zero return move). Move it j->i from P* at cost0.

The resulting partition is another Phi minimum, but low z in B_s was saturated in P_s, none of X belonged to A_s, and both x_s and x_t are now in its part i. Thus z has degree at least r_i+1 in i, contradicting the variational bound. QED.

## 4. Result for Earth–Moon and outstanding target

Every hypothetical arbitrary-order counterexample has a chosen optimal low partition in which residual list obstructions are only cliques, even if original high graph has unbounded order/degrees and chromatic number >4. Taking sizes (3,2,2,2,2) limits them to at most K4 low (with uniformly missing high-color labels inside each clique by canonical bad-list criterion). Taking (3,3,3,2) gives at most K4 likewise. For a palette of size r, a bad low clique of order a<=r+1 has each vertex adjacent to exactly r−a+1 same-part highs with DISTINCT labels, and their high forbidden-label sets are IDENTICAL across the clique. No higher-order unknown critical member is needed for this reduction.

The remaining real obstruction is CLIQUE defects. In a clique no nonadjacent noncut successor exists, so the independent/fresh component first-return proof above cannot simply be reused. Need exploit clique palette locks, allowing high-label switches, low degree11 access, or pair/multi-clique exchanges. The result does not claim every minimum partition has only cliques, nor that the minimizing partition is fully list-colorable.

Universal upper bound remains12. This is an arbitrary-size structural restriction and explicit terminating proof (not graph-order enumeration).
