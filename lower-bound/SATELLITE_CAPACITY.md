# Satellite capacity under a two-page planar split

Let G be finite and simple on n≥3 vertices, with m edges partitioned into two planar spanning pages P₁,P₂. Let B be any set of b vertices. Write k=c(G−B), and let fᵢ count the faces of the embedded induced page Pᵢ[B] on the sphere. Include isolated board vertices; for B empty, count one face. Then

`6n−12−m ≥ 2k−f₁−f₂.`

For b≥3 the requested consequence `6n−12−m ≥ 2k−4b+8` holds. For b≤2 use `f₁+f₂=2` instead: the literal `4b−8` face upper bound need not hold (for instance, B empty in K₃).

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
