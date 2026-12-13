# Three common vertices and the cost of a bridge

All graphs are simple. Use both layers on the same labels, allowing independent embeddings. Write $\delta(L)=3|V(L)|-6-|E(L)|$ for a planar layer and $d(G)=6|V(G)|-12-|E(G)|$ for the sum of the two deficits. We only use these bounds on sets of at least three sites. A subgraph **seals** a pair if adding that absent edge makes the subgraph nonbiplanar. In any split, adding that edge must be impossible on each layer of the subgraph, even after re-embedding. The ends are therefore connected on each layer. There is no same-layer return path with all internal vertices outside the subgraph, by contraction on that layer.

## A separator at every order

Let two sealed pieces have common sites $x,w,z$ and otherwise disjoint vertices, with private tails $a,c$ and respective sealed pairs $xa,xc$. Add the bridge $ac$. On its layer, removing $w,z$ separates $x$ from **both** tails. An $x$–$a$ path in the first piece avoiding the two hinges, followed by the bridge, restores $xc$ in the second. The reverse argument forbids the path in the second piece. A simple path to either tail in the union after removing the hinges must start with one of these two types of path. This argument also works with several bridges from private tails of the first piece to the same $c$, provided each corresponding pair with $x$ is sealed.

In particular this layer has positive deficit. It has deficit at least two if it lacks $wz$. To see this, a planar layer of deficit at most one at these orders is 2-connected. A cut vertex costs at least three by summing Euler on two parts meeting there, except that a leaf costs two. A disconnected graph costs at least three. In a 2-connected graph with a separating pair $w,z$, every component off the pair sees both. Group these components on two nonempty sides and include $w,z$ on each. Add $wz$ on both restrictions if missing. This is planar by contracting a path through the opposite side. The exact accounting is
$$
\delta(L) = 2-\mathbf1_{wz\in L} + \delta(L_1+wz)+\delta(L_2+wz).
$$
An edge already present is counted only once within a restriction.

We also use the elementary fact that any separating triple of a simple plane triangulation is a triangle. For example, after the triple is deleted, each component sees all three vertices by 3-connectivity. In the cyclic link of each of the three vertices, neighbours from distinct components cannot be consecutive, so both other vertices of the triple must occur.

**Four contacts.** Suppose a subgraph $B$ sealing $xc$ meets the exterior only at $x,c,w,z$, with a nonempty exterior and at least one other vertex of $B$. Put $A=G-(V(B)-\{x,w,z\})$. Suppose some exterior neighbour $a$ of $c$ has $xa$ sealed in $A$. Then **$d(G)\ge2$** in any biplanar split. Extra exterior neighbours of $c$ are allowed. Here and below the stated subgraph on the old sites is induced.

Indeed on the layer of $ac$, removing $w,z$ separates $x,c$. A route through the exterior restores $xc$ in $B$, while a route within $B$ followed by $ca$ restores $xa$ in $A$. If the sum of deficits is at most one, the bridge layer must have $wz$ and the other layer must triangulate. In that triangulation no exterior component can touch both $x,c$. Thus each has exactly three contacts, including $w,z$, and these form a separating triangle. This requires the same real edge $wz$ on both layers.

## A ten-vertex frame

In the rest of the note $B=K_{10}-\{xc,pq\}$ for two disjoint edges. The hinges $w,z$ are distinct from all four tips. The missing $xc$ is sealed even after dropping $p$ or $q$, by the classical $K_9$ obstruction.

**Checked lemma.** If removing $w,z$ separates $x,c$ on one layer of $B$, neither hinge is isolated in the other layer of $B$.

Suppose $w$ is isolated there. All nine of its spokes belong to the first layer. Extend the other layer on the remaining nine vertices to any sphere triangulation $T$. The first layer contains the cone with apex $w$ over
$$
R=\overline T-\{xc,pq\}.
$$
The cone must be planar and removing $z$ from $R$ must still separate $x,c$.

The function `cone_check` in [three.py](three.py) uses [Agent 4's complete vertex-split enumeration](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md) through order nine. It generates 1, 1, 2, 5, 14, 50 unlabelled triangulations at orders 4 through 9. In each complement it removes zero, one or two disjoint edges. This includes either or both missing edges falling in $T$. A biconnected remainder cannot have the required separation. Among the other remainders there are 21 planar cones in this enumeration. For each the code tries all two disjoint nonedges covering every removed edge and each remaining choice for $z$. None works. Exchanging the hinges proves the claim for either one.

## Two bridges and at most three missing edges

**Theorem.** Let $A,B$ meet exactly in $S=\{x,w,z\}$ inducing a triangle, with $B$ as above. Let $|A-S|\ge3$, $d(A)\le3$, and let $A$ seal $xa,xb$ for distinct private $a,b$. The only edges between private parts are $ca,cb$. If the union including the bridges is biplanar and $d(G)\le3$, then

1. $d(G)=3$ and both bridges lie on the same layer $\alpha$.
2. Exactly one of $xw,xz$ lies on $\alpha$.
3. Both layers can be separated into triangulated pieces, with added or duplicated edges only on $S$. In particular there is a selection of graph triangles such that **every edge outside $E(S)$ belongs to exactly two selected triangles**, and the edges outside $E(S)$ in each selected triangle have the same layer. Each site outside $S\cup\{c\}$ has degree at least three on each layer.

This is a conditional theorem on an interface of arbitrary ambient order. The checked lemma about $B$ is its only finite input beyond nonbiplanarity of the sealed restorations.

### Bridge layers

On any bridge layer $L$ the separator already proved gives $\delta(L)\ge 2-\mathbf1_{wz\in L}$. When $\delta(L)\le2$ this layer is 2-connected. The only possible exception would be a leaf attached to a triangulation. Removing a leaf other than $x,c$ would leave the forbidden separation on that triangulation. The bridge and a connection in $B$ prevent $c$ being a leaf. If $x$ were a leaf, its sole neighbour would be a common hinge, say $w$, since both pieces require a connection. Deleting $x$ would leave $wa$ (for a bridge $ca$ on this layer) and $wc$ nonaddable in the respective restrictions. Otherwise restore the leaf alongside the added edge to draw the original missing pair. This contradicts the [two-root lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) with root $w$ and only $z$ extra.

If the two layers each carry a bridge, the deficits must be one and two, with both sides of the separating pair triangulated after supplying $wz$. Take the side containing $c$. Whenever $c$ has a private neighbour of $B$ there, the three vertices $c,w,z$ separate that neighbour from the private end of the bridge in this triangulation. Thus both $cw,cz$ must be on that layer. Some layer has such a neighbour. Now the other layer cannot have such a neighbour and has neither $cw$ nor $cz$, disconnecting $c$ in $B$.

Hence both bridges are on $\alpha$. Call the other layer $\beta$, put $h=\mathbf1_{wz\in\alpha}$ and let $j$ be the number of edges from $x$ to the hinges on $\alpha$.

### The root needs a hinge edge

Suppose $j=0$. In $\alpha$ take the component of $x$ off $w,z$ together with the hinges as side $X$, and the remaining components with the hinges as side $Y$. Both have at least five vertices. Indeed $x$ needs private neighbours in both pieces, and $Y$ contains $a,b,c$. In $X$ the neighbours of $x$ fall into two nonempty groups without cross edges. The same holds in $X+wz$. Any planar graph with this neighbourhood has deficit at least two. In a triangulation the cyclic link connects the neighbourhood, and deleting a single edge still leaves the link connected on the remaining neighbours, whether or not the deleted edge is incident to $x$.

If $X,Y$ are connected, both can be supplied with $wz$, so $\delta(\alpha)\ge 4-h$. This exceeds the budget unless $h=1$ and $\beta$ triangulates, which is impossible since the separating triple $S$ on $\beta$ would require $wz$. For completeness, before augmentation the two deficits sum to $\delta(\alpha)-h$. A disconnected $Y$ costs at least three in addition to the two on $X$. A disconnected $X$ could fit only at deficit three, with one isolated site and a triangulation on the rest. The isolated site would be a hinge, leaving the same disconnected neighbourhood at $x$ in that triangulation. This proves $j\ge1$.

The separating triple $S$ on $\beta$ is missing at least one edge, so $\delta(\beta)\ge1$. Consequently $\delta(\alpha)\le2$. Also $\delta(\beta)\le2$ and $\beta$ is 2-connected. A leaf on $\beta$ would leave a triangulation still separated by the incomplete triple, or by at most two vertices if the leaf belonged to $S$. Both private parts have at least three sites.

### Decomposing the other layer

First suppose each private part on $\beta$ has a component touching all of $S$. Each restriction can then be augmented to contain the complete triangle on $S$, by contracting the opposite component to a star and drawing a triangle along the star. Counting the two augmented restrictions gives
$$
\delta(\beta)=(h+j)+\delta(\widehat A_\beta)+\delta(\widehat B_\beta).
$$
Together the deficits are at least $2+j$, so $j=1$ and equality holds throughout. Both augmented restrictions and both sides on $\alpha$ triangulate.

Otherwise take a private part with no component touching all of $S$ on $\beta$. Each of its $k$ components touches exactly two sites, by 2-connectivity. For a component on $s$ sites its internal edges and contact edges number at most $3s-1$. Include its contact pair as a real or temporary edge by routing through the exterior, then use Euler. The opposite restriction on the remaining vertices, including $S$, can likewise acquire each missing contact edge by contracting the corresponding component. Consequently
$$
\delta(\beta)\ \ge\ k + \#\{\text{distinct missing contact edges}\}.
$$
At equality these augmented pieces triangulate.

We will use that **no site of $S$ can be isolated in either restriction on $\beta$**. For $x$ this follows from the seals. An isolated hinge in $B$ violates the checked lemma. An isolated hinge in $A$ costs at least three on that restriction, while on $\alpha$ removing the hinges separates $x$ from $a$ in $A$, costing at least one more.

* If $h=0$, then $\delta(\alpha)\ge2$, so $k=1$, the contact edge is present, and $\delta(\beta)=1$. If $j=2$, the only available contact edge on $\beta$ would be $wz$, isolating $x$ in this restriction. Thus $j=1$.
* If $h=1$, there is at most one edge on $S$ in $\beta$. If all contact edges are present they are that single edge, isolating the third site in this restriction. Hence some contact edge is missing, forcing $k=1$ and $\delta(\beta)=2$. If $j=2$, there would be no edges on $S$ in $\beta$, again isolating the unused third site. Thus $j=1$.

In either case the total deficit is three, all the estimates are equalities and each private part in the two-site split has at least three vertices. This proves the triangulation assertion. On $\alpha$ the side of $x$ has at least one private neighbour because $j=1$ and the cut accounting is tight. More explicitly, a singleton $x$ off the hinges would need both hinge edges to triangulate its three-vertex side. The side of $c$ contains the two bridge neighbours. Thus all triangulated pieces have order at least four. Their faces give the asserted selection after ignoring triangles wholly on $S$. Edges outside that triangle are neither added nor duplicated. Their two incident faces are distinct, and a selected triangle containing any such edge cannot occur on the opposite layer. The degree assertion follows from the minimum degree of a triangulation of order at least four. This finishes the proof.

The test uses both orientations of the hinge edge on $\alpha$. Excluding a candidate with the resulting necessary conditions is valid for all embeddings. Satisfying them alone would leave the geometry open.
