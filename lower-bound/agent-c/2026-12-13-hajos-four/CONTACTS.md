# A four-contact frame with exterior edges at both tips

All layers are simple and their embeddings are independent. Write $\delta(L)=3|V(L)|-6-|E(L)|$ and $d(G)=6|V(G)|-12-|E(G)|$. A support **seals** a pair when adding that edge makes the support nonbiplanar. It then forbids adding it on either layer, even after re-embedding, and forces a connection on each layer. A same-layer return path with interior outside the support is impossible by contraction.

## Statement

Let $B$ be an induced $K_{10}$ minus two disjoint pairs $xc,pq$. Let $w,z$ be distinct from the four tips. Only $x,c,w,z$ in $B$ may have exterior neighbours. Write $U=V(B)-\{x,c,w,z\}$ and $A=G-U$. Assume the following.

* There are at least seven exterior vertices and $d(A)\le5$.
* Some exterior vertex $a$ is adjacent to $c$ and $xa$ is sealed in $A-c$. Interchanging $x,c$ is allowed.
* $G$ has a biplanar split and $d(G)\le3$.

Call the layer of $ca$ positive ($\alpha$) and the other negative ($\beta$). Then **$d(G)=3$**. Each of $x,c$ has at least one edge to $w,z$ on $\alpha$. There is a choice $t\in\{x,c\}$ with the following properties.

1. Every exterior edge incident to the other tip is on $\alpha$.
2. Put $T=\{t,w,z\}$. One can select graph triangles so that every edge outside $E(T)$ belongs to exactly two selected triangles. In each selected triangle the edges outside $E(T)$ are on a common layer.
3. Every vertex outside $\{x,c,w,z\}$ has degree at least three on each layer.

This extends the [previous separator argument](../2026-12-13-hajos-parents/SEPARATOR.md) to allow an arbitrary number of exterior neighbours at **both** tips. Only one locked bridge is needed. The proof uses the checked cone lemma there, replayed by `cone_check`.

In fact $d(A)=d(G)+2$ since the frame contributes six extra sites and 38 extra edges. We make the bound explicit to indicate its use in the proof.

## Paying for a separation

We recall three elementary facts about a planar layer at these orders.

* A layer of deficit at most one is 2-connected. With deficit two the only additional possibility is a leaf on a triangulation. Indeed a disconnected graph costs at least three by Euler, and gluing two pieces of order at least three at a cut vertex costs at least three.
* If removing $w,z$ separates a 2-connected layer, take two nonempty groups of components and include $w,z$ with each group. Both restrictions can be supplied with $wz$ by contracting a path on the other side. With $h$ the indicator of $wz$ in the layer,
  $$
  \delta(L)=2-h+\delta(\widehat L_1)+\delta(\widehat L_2).
  $$
  Here hats include $wz$. Without adding edges the two deficits sum to $\delta(L)-h$. The augmentation argument works whenever both restrictions are connected.
* A separating triple in a sphere triangulation induces a triangle. Every component off the triple sees all three vertices by 3-connectivity. At each of the three vertices the cyclic list of neighbours must separate neighbours from different components by both other vertices of the triple.

On $\alpha$ removing $w,z$ separates $x,c$. A simple path from $x$ to $c$ avoiding the two hinges either runs through the exterior, restoring $xc$ in $B$, or through $B$, in which case appending $ca$ restores $xa$ in the other support. In particular $\delta(\alpha)\ge1$.

Write $h=\mathbf1_{wz\in\alpha}$. If $h=1$, $\beta$ cannot triangulate. Indeed no component of the exterior on $\beta$ can touch both $x,c$, since it would restore $xc$. In a triangulation such a component needs all three possible contacts, one tip and $w,z$, forming a triangle. This requires $wz$ on $\beta$.

## Both tips need a positive hinge edge

Suppose either tip $v$ has no edge to the hinges on $\alpha$. It has a private neighbour in $B$ by the seal of $xc$. It also has an exterior neighbour on this layer, by the seal of $xa$ if $v=x$ and by the bridge if $v=c$.

Take the component of $v$ off the hinges as one group $X$ and the remaining components as $Y$, including the hinges in both. In $X$ the link of $v$ is disconnected between these two sets of neighbours, even after adding $wz$. Thus both versions of $X$ have deficit at least two. In a triangulation the cyclic link is connected, and deleting one edge still leaves the remaining neighbours connected in the link. We have $|X|\ge5$.

If both restrictions are connected, $\delta(\alpha)\ge4-h$, impossible since $h=1$ requires positive deficit on $\beta$. If $Y$ is disconnected it costs at least two even at order three, again impossible. A disconnected $X$ could fit only at deficit three, with one isolated site and a triangulation on the rest by Euler. That would leave the same disconnected link at $v$. This proves the assertion for both tips.

Consequently $\beta$ cannot triangulate for either value of $h$. Every possible exterior contact triple is incomplete on $\beta$. Both layers now have deficit at most two. A leaf of $\beta$ would leave a triangulation with an exterior component still separated by an incomplete triple or by at most two vertices, which is impossible. On $\alpha$ a leaf other than $x,c$ leaves the forbidden separation of $x,c$ on a triangulation. The bridge and the seal of $xc$ preclude a leaf at $c$. If $x$ is a leaf, both seals require its sole neighbour to be a common hinge, say $w$. Dropping $x$ leaves $wc$ and $wa$ nonaddable in the two restrictions on this layer. Otherwise place the leaf beside the added edge. The bridge $ca$ contradicts the [two-root lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) with root $w$ and only $z$ extra. Thus both layers are 2-connected and $\delta(\alpha)\ge 2-h$.

## Accounting on the negative layer

Partition the exterior components on $\beta$ into two groups, each touching at most its assigned tip and the two hinges. Components touching neither tip can go to either group. Choose a larger group $P$, its tip $t$, and $T=\{t,w,z\}$. The other side $Q$ consists of all remaining sites off $T$. Thus $|P|\ge4$, $|Q|\ge7$, and there are no $P$–$Q$ edges on this layer. At least $1+h$ of the three edges on $T$ are missing on $\beta$.

If both sides have a component touching all three sites of $T$, complete the triangle on each restriction. Contract the opposite component to a star and draw the triangle along that star. Counting gives
$$
\delta(\beta) = 3-|E(\beta[T])|+
\delta(\widehat \beta_{P\cup T})+\delta(\widehat \beta_{Q\cup T})\ \ge 1+h .
$$

Otherwise consider a side having no such component. Each of its $k$ components touches exactly two sites by 2-connectivity. A component with $s$ vertices contributes at most $3s-1$ edges including its contact edges. Indeed supply the edge between the two contacts, using a path in the rest of the layer. Such a path exists by 2-connectivity and the presence of the opposite side. More explicitly, each remaining component off the two contacts must see both of them. The opposite restriction including $T$ can also acquire all missing contact pairs simultaneously by contracting paths through the disjoint components. It follows that
$$
\delta(\beta)\ge k+\#\{\text{distinct missing contact pairs}\}.
$$

This suffices unless $h=1$ and all contact pairs are present. We exclude that situation for either $k=1$ or $2$, the only possibilities. There is at most one available edge on $T$, necessarily $tw$ or $tz$, say $tw$. If the side is $Q$, the unused hinge $z$ is isolated on $\beta$ in $B$, impossible by the [cone lemma](../2026-12-13-hajos-parents/SEPARATOR.md#a-ten-vertex-frame) since $\alpha$ separates $x,c$ off the hinges in $B$. If the side is $P$, removing it leaves deficit at most $2-k$ on the opposite restriction, since the contact pair is present. If that restriction triangulates, no exterior vertex remains in $Q$ because the other tip and the hinges form an incomplete triple.

For $k=1$ with an available contact edge and $h=1$, the opposite restriction has deficit at most one. If it contains exterior vertices, their possible triple (other tip, $w,z$) lacks at least two edges. A triangulation is impossible. At deficit one this restriction is 2-connected. Apply the same three-contact calculation to the remaining exterior versus $B$ in it. Two full stars would cost two. Otherwise one side must be a single component attached to a present pair of this second triple. If that side contains the private sites of $B$, the unused hinge is again isolated in $B$ on $\beta$. In the remaining possibility the second exterior group attaches just to a present pair. The restriction to $B$ then triangulates. This special situation gives a triangulation on $B$ and two triangulated exterior pieces attached along existing edges. It still forces $\delta(\beta)=2$.

If no exterior vertices remain in $Q$, all exterior attachment is through $t,w$. In $A$ on $\beta$, outside the exterior together with $t,w$ there is at most one edge, since $wz$ is absent and each tip uses at least one hinge edge on $\alpha$. Thus $\delta(\beta[A])\ge5$. Also $\delta(\alpha[A])\ge1$ by the separation of the tips. This contradicts $d(A)\le5$.

The special situation with both groups attached along existing edges is impossible as well. On $A$ these two groups contribute at most $3|V(G)-V(B)|-2$ edges together on $\beta$. There are at most two more edges on the four contacts. Therefore $\delta(\beta[A])\ge 6$, again impossible. This completes the proof of $\delta(\beta)\ge1+h$ and eliminates all the stated exceptional cases.

## Equality

The two bounds sum to three, so all estimates have to be tight. On $\alpha$ both groups off the hinges triangulate after supplying $wz$. On $\beta$ we have two triangulated pieces after completing $T$, or a single component on one side with a contact pair and two triangulated pieces after supplying that pair. Indeed $k=2$ would require $h=1$ and all contact pairs present, already excluded.

There can be no exterior vertex in $Q$. Its component would be separated from the private sites of $B$ in the triangulated piece on that side by at most the other tip and the two hinges. Even if both hinges occur, at least one edge from the other tip to them is missing. All auxiliary edges are inside $T$. This contradicts 3-connectivity or the separating triangle property. This argument also covers a piece on $Q$ with only two of the three contacts supplied. Thus all negative exterior edges at a tip use $t$.

The pieces on $\beta$ have order at least four. On $\alpha$ the side of $c$ contains the bridge, and the side of $x$ can have order three only if it consists of $x,w,z$. For that singleton case its two incident edges are within the four contacts. To see why it cannot spoil the triangle assertion, note that a singleton $x$ needs both hinge edges on $\alpha$. It then needs a private exterior neighbour in its seal on $\beta$, so $t=x$. Those two edges are in $E(T)$. In all other pieces every edge has two distinct incident triangular faces. Edges outside $E(T)$ are neither supplied nor repeated in the decomposition. Reading off the faces and the degrees in these triangulations gives the stated selection and degree conditions.
