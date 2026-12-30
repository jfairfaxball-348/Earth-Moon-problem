# Concentrate all arbitrary-H degree-list defects in two singleton palettes

30 Dec 2026. **A stronger but simpler all-order variational concentration than clique-only reduction when palette sizes can be chosen.** Arbitrary original high graph, no BK/no-low-K8 needed for general statement. Works regardless of graph order, and does not require any defect-walk termination.

Fix proper 11-coloring of highs; split colors into any palettes, at least two designated "sink" palettes i,j. At globally minimum Lovasz Phi each low has own degree<=palette size, so all bad low components are saturated Gallai. Minimize total number b of bad components, then number b_out outside designated sink palettes.

If C bad in a non-sink palette, take ANY vertex v of C. It is saturated; all other palette excesses >=0, with at most one +1. Since there are TWO sinks, at least one is a zero-cost destination. Moving v there repairs all of C−v by strict list surplus, and cannot touch any previously bad low destination component (zero-cost switch cannot exceed saturated neighbor cap). It creates at most one new bad component at destination. By minimum b it must create exactly one. But the new component is IN a sink, so b_out strictly decreases. Contradiction.

Thus there is a global Phi/min-b optimum in which ALL bad components are confined to the designated two palettes. This does not change b, and requires no bounds on high order/degrees.

## 1. Choose two singleton palettes and any split of nine remaining labels

All bad components now lie in two palettes of size1. A low vertex in these sides has total same-side degree<=1. Consequently the only bad low components are:
- isolated low vertex adjacent to exactly one fixed high of that label (its list empty);
- isolated low-low monochromatic edge (both their lists contain that one label, no same-side high neighbors).
All good singleton lows have no same-side neighbor. Every larger palette is actually proper list-colorable with highs fixed. In particular one may use sizes 9+1+1 or 5+4+1+1, arbitrarily chosen fixed high label groups.

So a hypothetical arbitrary-H counterexample admits an actual 11-labeling with all monochromatic edges confined to two singleton labels, each defect is isolated on its own label, and every low vertex in the two larger groups has same-side degree cap. The number of isolated bad edges is b, not necessarily1. This is not an 11-coloring. It concentrates the obstruction into a two-label exchange problem plus the actual precolored large palettes.

## 2. H4 one singleton sink by a known good large palette

For H4 choose all highs outside high-free palette A size7 and split four remaining labels e.g. B3,C1. At a Phi/min-b optimum A always proper7colorable by Brooks/no-low-K8. Any bad vertex must have A as UNIQUE forbidden destination (otherwise zero move into A repairs its bad component and cannot create new one), hence original d12 with d_A=8. All other palette destinations zero-cost. Choose secondary min number of bad components outside singleton C. Any bad B component moves into C at zero, reduces this number without creating other bads. Thus every bad component is in SINGLE singleton C; B3 fully list-colorable and A7 proper. Same works with high-free7 plus any split of four labels including one singleton.

Each bad vertex v consequently has original d12, 8 A-neighbors, exactly3 B-neighbors and one C-neighbor (low mate or high with C label). Saturated A-neighbors of v form clique size<=6 and are d12, by the pair/triple flip proof as before; analytical single insertion S+v remains7colorable. Choosing one representative per singleton defect yields independent set I (one endpoint of each matching edge or mandatory isolated low blocked by high). Remove I from C and repair that label completely, with B left good. Only simultaneous colorability of A+I remains. This is a more concrete batch interface than arbitrary residual Gallai components, but representatives from edge components may have only 2 choices or singleton 1; does not imply a favorable packing.

## 3. Scope

The ability to funnel defects into two sinks is general; having only one sink without a known good second palette is not guaranteed, because it may be the unique forbidden destination of bad vertices. The two-sink result deliberately does not claim both are simultaneously removable. For arbitrary H, large palette still contains original highs, so H4 single-insertion Brooks/KY proof cannot be applied there without a new list-coloring argument. The universal bound remains12.
