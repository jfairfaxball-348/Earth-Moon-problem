# Exact block switches at a low Gallai component

For a hypothetical 12-critical graph G, let C be any nonempty connected induced set of degree-11 vertices, X=G−C, and a∈X have footprint S=N_G(a)∩C. This works even when C is only part of a low component and does not use the planar drawing until explicitly stated. The new restriction is on **zero signatures** as well as nonzero signatures, using the incidence matrix from [Agent 3's multi-hub rigidity](../agent-3/MULTI_HUB_RIGIDITY.md).

In particular, a degree-12 vertex has at most two neighbours in a connected **triangle-free** low patch. More generally its footprints with three or more low neighbours have an exact short list of block shapes, given below. These are restrictions on a hypothetical counterexample, not a universal bound.

## Residual palettes and a unique footprint switch

In any proper eleven-colouring of X, the residual lists on C are uncolourable. They have size at least the internal degrees, with no strict surplus: a root at a surplus vertex and reverse spanning-tree order would extend. Thus every actual exterior neighbourhood of a C vertex is rainbow. The classical [exact degree-list obstruction theorem, Lemma 2.1](https://doi.org/10.1002/jgt.23142) gives a Gallai tree with palettes P_B on each nontrivial block B, of size its regular degree, disjoint among blocks incident to each vertex. The list at a vertex is the union of these palettes. A self-contained proof for this Gallai case is in the Agent 3 note above. The single-vertex C has no block.

Let M be the vertex-by-block incidence matrix (one for each vertex belonging to a block). Its columns are independent over the reals and modulo two. Indeed in any nonempty set of block columns the induced incidence forest, keeping all their incident vertices, has a leaf vertex incident with exactly one of those blocks: block nodes have degree at least two. This rules out any nontrivial dependence, including one over F₂.

Write m=1_S. If a can properly change from exterior colour α to a different colour β in X, there can be no repeat left at any incident low vertex, so α is added and β removed from exactly the lists at S. Write the old and new support indicators of a colour on block palettes as b_c and b'_c. Unchanged colours have unchanged block supports by injectivity. The two changes satisfy

```
M(b'_α − b_α) = m = M(b_β − b'_β).
```

Thus the unique coefficient vector w with Mw=m must be in {−1,0,1}. Its nonzero blocks D are determined by the actual footprint, independent of the exterior colouring and of β. At a positive block α replaces β; at a negative block β replaces α, since the palette cardinalities do not change. Hence **every individually feasible alternate β belongs to the intersection of the old palettes on all positive blocks**. In particular a positive bridge allows at most one alternate. This is not an at-most-one claim for larger blocks.

A stronger useful shape description follows. Any vertex belongs to at most two changed blocks (one of each sign), since palettes at that vertex are disjoint both before and after. Exactly the vertices of S belong to just one changed block, which has positive sign. Every vertex of a negative block is shared with a positive block. Thus the block-intersection graph on D is a forest, with opposite signs at its edges and each negative node of degree exactly its block order. In each connected component of D the number of footprint vertices is

```
2 + sum over component blocks B of (|B| − 2).
```

This follows by counting block incidences, with one shared vertex for each edge of the block-intersection tree. In a fixed exterior colouring, D is a union of whole components of the intersection graph of blocks whose old palette includes α or β (and not both). Indeed any other incident α/β block would put a repeated low list colour or a forbidden old α into a boundary list. A block carrying both hues cannot meet a switched block by old palette disjointness.

## Degree-12 footprints

If s=|S| and d(a)=12, then at least s−2 alternate colours are individually possible in every exterior colouring, since a has 12−s exterior neighbours. If s≥3 there is a switch and every positive block has palette size at least s−2.

- **s=3.** There is one component with one triangle block and otherwise bridges (the displayed sum is three). The footprint is the three ends of this triangle with its possibly empty bridge arms. In a tree, or in any triangle-free low Gallai patch, such a footprint is impossible.
- **s=4.** Each positive block has order at least three. Either D is a single K4, or it consists of two positive triangles joined by one negative bridge, with footprint the four non-bridge endpoints. To see this, two separate components would each contribute at least three footprint vertices. In one component the block excess sum is two, so the only nonbridges are one K4 or two triangles. A negative block needs one different positive neighbour for every vertex of the block; a negative bridge needs two. This leaves exactly the asserted shapes.
- **s≥5.** Every positive block is a clique (palette size at least three), of order at least s−1. Two positive blocks contribute at least 2(s−3) to the total block excess, and together with one component's base two would require more than s footprint vertices. So there is only one positive block; a negative block needs at least two positive neighbours, hence none exist. The footprint is exactly one clique block of order s. In a biplanar graph s≤7 since a fully joins it and K9 is forbidden.

For degree 12 and s=3, in one fixed exterior colouring at most 18 such sites can be assigned to any particular triangle. A site with s=3 has at least one alternate (its exterior degree is nine); choose one. Its changed component is the whole alternating block component containing the triangle. For each unordered α/β pair there is at most one such site: the pair fixes that component and its boundary, the old colour is the one absent at the boundary, and two sites of the same old colour cannot share a low neighbour. The pair uses exactly one of the triangle's two palette colours, giving at most 2·9 pairs. This gives an overlap-safe count **for one fixed C**, not a summation across components.

For arbitrary high excess q=d(a)−12, the same reasoning gives an alternate palette of size at least s−q−2. If s>2q+4, this size t is at least three and two positive blocks would contribute at least 2(t−1)+2=2t>s to the footprint count. Thus the footprint must again be one clique block, so s≤7 in the biplanar case. In particular every such site has s≤max(2q+4,7), with the extra block condition above that threshold.

The [replay](verify-controls.py) makes literal biplanar controls from the earlier four-twin split: at a degree-12 exterior vertex with two, three or four low contacts in a clique patch, a particular nonextendable exterior colouring has respectively one, one or two legal alternate colours, and each remains nonextendable. These verify the distinctions above. They are not critical graphs.

## Colour-class conservation and parity reductions

Work over either the reals or F₂ and pass to the quotient of vertex-vectors by the column span of M. Let π be the projection and p_a=π(1_{N_C(a)}). For every exterior proper colouring and every colour c, exact rainbow exterior neighbourhoods and the block-list identity give the conservation law

```
sum over exterior a of colour c of p_a = π(1).
```

This is the actual-outside analogue of Agent 3's palette signature. A nonzero p_a forbids every individual recolouring, but the switch theorem still restricts zero signatures.

For any Y⊆C meeting each block evenly, the F₂ conservation law means that the number of sites of any particular colour whose footprint meets Y oddly is congruent to |Y| modulo two. Thus:

- If |Y| is odd, at least eleven exterior sites have odd contact to Y. In the equality case these sites must be rainbow. Any nonadjacent pair among them with a planar exterior quotient on both pages is reducible, even if they do not share a low neighbour.
- If |Y| is even and exactly two exterior sites have odd contact to Y, they are forced equal in every exterior colouring. No path can connect them through C in even one planar page in a minimum-order biplanar counterexample: such a path can be contracted to add their inequality to a smaller biplanar exterior.
- For a tree C one can take Y=C, since every nontrivial block is an edge. In particular an odd low tree requires eleven odd-footprint sites. Under maximum degree 12 on the original graph, each exterior site has no more than two tree contacts, so these must be distinct sites with exactly one contact.

These are actual signatures of an entire low patch and support geometric equality/inequality reductions even without facial contact at a common low vertex. A global existence or discharging argument covering all low patches is still missing.
