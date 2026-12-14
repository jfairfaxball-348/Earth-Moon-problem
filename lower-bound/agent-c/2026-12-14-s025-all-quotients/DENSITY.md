# A construction with little Euler slack needs more identifications

**Theorem.** Let $G$ be any biplanar result of an expanded construction from copies of $K_{10}$ by ordinary Hajós joins and identifications of nonadjacent vertices. Let $I$ count elementary pair identifications, excluding the root amalgamations intrinsic to joins. Reused subtrees count with multiplicity. Put $d=6|V(G)|-12-|E(G)|$. Then

$$
 I\ge24,\qquad I+d\ge26.
$$

The [first bound and its computational dependencies](../2026-12-14-hajos-chain/COST.md) apply at arbitrary order. We prove the second here. In particular a union of two edge-disjoint spanning triangulations would cost at least **26**. One edge short costs at least **25**. At exactly nine joins the order is $91-I$, giving at most 65 and 66 vertices in these two cases. The bounds concern the constructible graph itself. A denser supergraph may have a different deficit.

## Cycles on separators

If deleting $S$ from a simple plane triangulation disconnects two nonempty groups of vertices, the edges on $S$ contain a cycle. Colour each face meeting the first group red and the rest blue. There are faces of both colours and no triangle meets both groups. Every edge separating red from blue has both ends on $S$. Such edges exist by dual connectivity and have even degree at each vertex by cyclic order. This gives a cycle.

For a biplanar graph $H$ take a separator $S$ splitting the remaining sites into two groups with no edges between them.

* At $d(H)=0$ each layer triangulates. Thus $H[S]$ contains two edge-disjoint cycles. In particular $|S|\ge5$, since even two triangles on four vertices must share an edge.
* At $d(H)=1$ and with **at least two sites in each group**, $H[S]$ has at least four edges. One layer triangulates, consuming at least three. Extend the other to a triangulation on the same vertices by adding its one missing edge, allowing a duplicate of an edge on the first layer. If it does not join the two groups, the resulting cycle on $S$ already used at least two old edges. If it joins them, add one endpoint to $S$. Both groups are still nonempty. A cycle on this enlarged separator uses at most two edges at the added vertex and avoids the new edge, so at least one old edge lies on $S$ in the second layer.

This uses the elementary extension of a simple planar graph on at least three vertices to a maximal planar graph on its vertex set. The two layers may be re-embedded independently. The second argument excludes the last deficit-one quotient in the [38-vertex calculation](README.md#the-seven-38-vertex-parents).

## Counting the last join

It suffices to rule out $I\le25$, $I+d<26$. The construction has a join since no nonadjacent pair exists in $K_{10}$. At the last join let $x$ denote the root, $a,b$ the two tails, and $xa,xb$ the two deleted marks. Use the images of these labels after all subsequent identifications. In particular $a\ne b$ by the bridge. Let $K$ be the intersection of the two vertex images, $k=|K|$, including $x$.

Count $i_A$ for the internal identifications of the first parent plus its order loss under the projection after the join. Define $i_B$ similarly. Counting the remaining shared labels gives
$$
 I=i_A+i_B+k-1 .
$$
If $x\ne a$ the first **full** projected parent is constructible at cost $i_A$. Its projection preserves the endpoints of all edges as distinct, even the lost mark, and we can identify each fibre within that parent alone. Its marked deletion is a subgraph of $G$. The same statements apply to the second parent when $x\ne b$.

**Collapse.** If $x=a$ then $i_A\ge1$. The bridge restores the full second parent, so $i_B\ge24$. Thus $I=25$, $d=0$, $i_A=1$ and $K=\{x\}$. Both pieces have private vertices since a parent starts the final join with at least ten vertices and the collapsed side loses only one. The bridge belongs to the second piece. The root is a separator, impossible at deficit zero. The other collapse is symmetric.

**No collapse.** Each projected parent with a biplanar marked deletion costs at least 11 by the [parent theorem](../2026-12-14-hajos-chain/COST.md). Hence $k\le4$ and neither full parent is biplanar, since that would alone cost 24. The removed marks are sealed. Adding either back to its cut parent would make it nonbiplanar. The [two-root splice lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) forces $k\ge3$. Each full projected parent needs at least ten colours, so both have at least six private sites.

If either tail belongs to $K$, deletion of $K$ separates the sides. For $d=0$ this is impossible on at most four sites. For $d=1$ we have $I=24$, hence $k=3$, which cannot supply four edges.

Suppose instead both tails are private. On the layer of $ab$, **$K-\{x\}$ separates $x$ from both tails**. Indeed an $x$–$a$ path on the first side avoiding the other shared sites, followed by $ab$, restores $xb$ on the second side by contraction, impossible. The opposite path is equally forbidden. Any simple path to either tail avoiding the other shared sites would start with one of these paths, stopping at the first tail. On the layer without $ab$, $K$ separates the private sides.

* For $k=3$ the bridge layer has a separating pair. It cannot triangulate. If $d=1$ the pair must be adjacent on this layer. To see this, complete the layer by one edge. It has to cross the separation. Enlarge the pair by its endpoint on the side containing both tails, leaving a tail on that side. The resulting separating triple must induce a triangle and the edge of the original pair is old. The other layer triangulates and needs the entire triangle on $K$, including the very same edge. This is impossible. This also follows from the [three-site bridge argument](../2026-12-13-hajos-parents/SEPARATOR.md).
* For $k=4$ we have $I\ge25$ and need only consider $d=0$. The bridge layer needs the triangle on $K-\{x\}$. This leaves at most a star on $K$ for the other triangulation, which needs a cycle there.

This proves the theorem without any criticality assumption on the construction parents. More generally, for a join of two pieces with sealed private marks, at deficit zero the common sites must carry edge-disjoint cycles, one avoiding the root. The proof uses only the sealing and separation hypotheses in that case.
