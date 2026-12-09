# A mixed charge for small heavy low blocks

Work in the same smallest 12-critical biplanar counterexample. Choose any family of proper heavy K4/K5 endblocks, whole heavy K3/K4 components, and proper or whole heavy C5s. Let their counts be b4,b5,w3,w4,p5,w5 respectively. Distinct selected noncut or whole low cores are disjoint. Write H for the degree-at-least-12 vertices, e_H for e(G[H]), and Q for Σ_{v∈H}(d_G(v)−12). Then

**9(b4+w3)+16b5+20w4+28p5+35w5 ≤ 12e_H+15Q.**

This is an all-order necessary inequality and allows arbitrary overlap among the common high supports. It is not a contradiction or a theorem removing any of these remaining classes.

For each selected object let s be its low core size and A its actual common high-neighbour set, n_A=|A|, as in the table. Put q(v)=d_G(v)−12 for v∈H. The local charge is
`e(G[A])+∑_{v∈A}min(q(v),3)`.

| Type | s | n_A | Local lower charge |
| --- | ---: | ---: | ---: |
| Proper K4 | 3 | 8 | 3 |
| Whole K3 | 3 | 9 | 3 |
| Proper K5 | 4 | 7 | 4 |
| Whole K4 | 4 | 8 | 5 |
| Proper C5 | 4 | 9 | 7 |
| Whole C5 | 5 | 9 | 7 |

**Local proof.** If Z⊂A is independent of size a, colouring the exterior with eleven colours gives the blocking inequality ∑_{Z}q(v) ≥ (s−1)a−11. In any such colouring, if two of Z can take one common available hue, the support uses at most n_A−1 hues. A clique core then has enough remaining hues for an injective colouring even after reserving the low cut vertex's colour in the proper case. For a C5 core or its noncut path the same conclusion follows with three available hues and at most one further forbidden hue at each path endpoint. Hence each of eleven colours is blocked at at least a−1 sites of Z by external neighbours not in Z or the low core. Counting those edges plus s low contacts per site gives the inequality, as in [S007](../../../research/S007_CRITICAL_PALETTES.md) and [S008](../../../research/S008_NO_SPARE.md).

Apply this with a=α(G[A]), count the support edges using a ≥ n_A²/(n_A+2e(G[A])) (random first-in-neighbourhood set), and truncate the excess at three per vertex. For s=4, a≤6 by the [four-site route bound](README.md), since the core is connected; for s=5, use four connected sites. For both C5 types also e(G[A])≥4 by that report. The table follows by substituting the allowed integer a:
- For proper K4 and whole K3, a≤5 gives respectively at least three or four edges. Check a=6,7,8 (and a=9 for K3) against the blocking term 2a−11.
- For proper K5, a≤3 gives at least five edges. At a=4,5,6 there are respectively at least three, two and one edges, and the blocking contribution after truncation is at least one, three and three.
- For whole K4, a≤3 gives at least seven edges; a=4 gives at least four and one unit of excess; a=5,6 give at least three or two edges plus three units.
- The two C5 entries follow from the local edge/excess argument in [the pentagon note](README.md); a whole C5 gives an even stronger blocking term.

**Passing to the union.** Weight the local charge by s/4. For v∈H, let r=Σ_{A∋v}s/4 be its total weighted multiplicity, d its degree in G[H] and q its excess. The selected low cores are disjoint, so 4r+d≤12+q. The sum of weighted charges received by v is at most `r·(min(d,8)/2+min(q,3))`, splitting each support edge evenly between its endpoints.

This is at most 3d/2+15q/4. If r≤3 the bound is immediate. Otherwise d<q and r−3≤(q−d)/4. Put c=min(q,3) and subtract 3d/2; the remaining charge is at most `3c+(q−d)(min(d,8)/2+c)/4`. If q≤3 this is at most 3q+q²/4≤15q/4 by expansion. If q=4, d≤3, and (4−d)(3+d/2)≤12, giving at most 12. For q≥5, it is at most 9+7q/4≤15q/4. Summing the vertex bound and multiplying by four proves the displayed inequality. Thus a vertex in many supports cannot be charged as if its degree excess and high edges were freshly available in each.

The coefficient on Q comes from the actual low-core incidence budget, not an assumed uniform overlap. The inequality remains compatible with unbounded Q and e_H; a separate upper control on these terms is required.
