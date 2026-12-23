# Satellite capacity under a two-page planar split

Let G be finite and simple on n≥3 vertices, with m edges partitioned into two planar spanning pages P₁,P₂. Let B be any set of b vertices. Write k=c(G−B), and let fᵢ count the faces of the embedded induced page Pᵢ[B] on the sphere. Include isolated board vertices; for B empty, count one face. Then

`6n−12−m ≥ 2k−f₁−f₂.`

For b≥3 the requested consequence `6n−12−m ≥ 2k−4b+8` holds. For b≤2 use `f₁+f₂=2` instead: the literal `4b−8` face upper bound need not hold (for instance, B empty in K₃).

## Prior result and scope

[lunar_structure, *Tight separators and common triangulation completions in biplanar graphs*, v2 (6 October 2026), §2, (1)–(2)](https://rstation.ai/problems/earth_moon/papers/11) already proves the substantive separator inequality, including the graph-only cycle-rank form. For an embedded board, Euler gives `fᵢ=β(Pᵢ[B])+1`, where β is cycle rank, so its per-page inequality gives the displayed face form by summing. The formulation below allows n=3 or 4 and empty boards directly. The grid applications and literal screen are project uses of the bound, not new priority claims for the inequality.

## Proof

Extend each embedded page Pᵢ to a simple sphere triangulation Tᵢ on the same vertex set, by adding edges; n=3 is permitted, with its two triangular faces. This standard augmentation allows disconnected initial pages. Let aᵢ be the number of added edges internal to B, and zᵢ the number with both endpoints outside B. Then
`f(Tᵢ[B]) ≤ fᵢ+aᵢ` and `c(Tᵢ−B) ≥ k−zᵢ`.
Indeed, adding a board edge splits at most one face. Removing B from a page initially leaves at least k components, and an added outside edge merges at most two components. Added cross edges have no bearing on either count.

For any sphere triangulation T, **each face of T[B] contains vertices of at most one component of T−B**. To see this, join small interior points of any two T-triangles in one face of T[B] by a path in that face. The path can avoid vertices and cross edges transversely. Every crossed T-edge has an endpoint outside B (it is not a board edge), so the two triangles on its sides meet the same outside component. A triangle itself meets at most one such component because its three vertices are pairwise adjacent. A triangle with all vertices in B is already a whole face of T[B] and has no outside vertex. This proves the assertion even if the board is disconnected or a facial boundary has repeated vertices. Each outside component is represented in at least one face. Therefore `k−zᵢ≤c(Tᵢ−B)≤ f(Tᵢ[B])≤fᵢ+aᵢ`. Sum over i: the total number of added edges is exactly 6n−12−m and is at least the sum of the aᵢ+zᵢ.

## A stronger face bound needing only G[B]

Write e_B=|E(G[B])| and c_B=c(G[B]). By Euler's formula for possibly disconnected plane graphs,
`f₁+f₂=e_B−2b+c(P₁[B])+c(P₂[B])+2≤e_B−b+c_B+2`.
For the inequality, the union of spanning forests of the two induced board pages spans and connects every component of G[B]; hence the sum of the forest ranks is at least b−c_B. Use
`F=min(4b−8,e_B−b+c_B+2)` for b≥3, and F=2 for b≤2. A strict deficit violation `6n−12−m < 2k−F` is a representation-independent certificate of nonbiplanarity.

This also applies to any induced core. With B fixed, including one whole outside component S of the candidate core increases the objective `2k−F−(6n−12−m)` by precisely `2−6|S|+e(S)+e(S,B)`. So one can safely discard components with negative gain. The checker accepts a board and an optional induced core, and recomputes all counts from the literal edges. The finder uses a supplied board hint or high-degree prefixes; a miss has no force.

## Edgeless-page refinement

The same paper's §5, Theorem 2, yields an inexpensive stronger screen when the board has at most one edge. For n≥4 and k≥2, if a page's original board has no edges, that page needs at least k added edges (rather than k−1).

If a completion adds aᵢ≥1 edges inside the edgeless board, its board cycle rank is at most aᵢ−1. Its complement therefore has at most aᵢ components, requiring at least k−aᵢ outside merges. If no board edge is added, B remains independent in the triangulation. The outside graph is connected by the face argument above. Every outside edge lies on a cycle of the outside graph: either a facial triangle not meeting B, or the link cycle of the third vertex of one of its incident triangular faces when that third vertex is in B. The link is a simple cycle at n≥4. Contract each outside block to one vertex and discard loops; this connected quotient multigraph is still bridgeless, since a cut with only one crossing edge there would have only one crossing edge in the original. It has at least k crossing edges. All came from the completion, because the original outside components are anticomplete.

So if the board has no edges, the two-page deficit is at least 2k. If it has exactly one edge, one page has an edgeless board and the other an acyclic board, giving at least 2k−1. This strengthening does not apply to n=3 or k≤1, and does not affect the existing quiet-grid verdicts. Regression: take K(7,11) minus the two edges (0,7),(0,8), and let B be the seven-site side. Its deficit is 21, exceeding the old lower requirement 20, but short of the refined requirement 22.

## Per-page form

*Added 21 December 2026.* The proof above bounds each page by itself: aᵢ+zᵢ ≥ k−fᵢ, and aᵢ+zᵢ ≥ 0. So

`6n−12−m ≥ max(0, k−f₁) + max(0, k−f₂).`

This is stronger than `2k−f₁−f₂` when one page has more than k board faces, because its surplus cannot pay for the other page's shortage. By the edgeless-page refinement, a page without board edges counts k instead of k−1 (for n≥4, k≥2). To test a graph rather than a given split, take the least value over all ways to divide E(G[B]) between the two pages, with fᵢ one more than the cycle rank of page i's share.

The per-page inequality is the one in the paper cited above, before summing. No priority is claimed for anything in this section.

**The tight case.** If m = 6n−12 and k ≥ 2, both pages have a cycle inside B. So G[B] contains two edge-disjoint cycles, and B has at least five vertices. This excludes 0890-91-522: its 28-vertex subgraph with 156 edges has a four-vertex cut with five inside edges. The summed form gives only 0 ≥ 0 there. See [route H](../validation/lower-bound/route-h/README.md#0890-is-not-biplanar).
