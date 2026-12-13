# Four common sites suffice for two nine-cliques with a gap

**Theorem.** Two copies of $K_9-xy$ sharing precisely $x,y,w,z$ can coexist in a biplanar graph. In contrast, if one support is $K_{10}-\{xy,pq\}$ with $xy,pq$ disjoint, and the other is $K_9-xy$, the supports of a biplanar union must meet in **at least five** vertices.

[frame.py](frame.py) constructs the first graph on 14 vertices. It checks equality of the full labelled edge sets, disjointness of the two layers, planarity and the returned rotation systems. The layers have 35 and 30 edges. The missing pair is 01 and the hinges are 2 and 3. Each copy alone seals 01. The example shows exactly where the [one-hinge argument](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md) stops, even for complete graphs missing one edge.

## Forced orientations

The one-hinge argument already requires at least four sites. At equality, if a hinge is one of $p,q$, drop it from the ten-site support to contradict that argument. Thus in the four-site case the hinges are ordinary vertices. Call the two private sets $U,V$, with the larger support first. They induce $K_6-pq$ and $K_5$ respectively. We need only the edges of the two given supports.

Both $x,y$ see every private site. On each private set, all $x$-spokes must have one layer and all $y$-spokes the other. Indeed a monochromatic $x$–$y$ path within that set apart from its ends would restore the missing edge in the opposite support. The two spokes to a single site are opposite, and any change across adjacent sites gives such a three-edge path. Use connectivity. Call the endpoint with the private spokes **active** there.

Suppose first that $x$ is active in both sets on the first layer. Here $y$ has neighbours only among $w,z$ and must have at least one, since $xy$ cannot be added even to either restricted layer. If $y$ has only one neighbour, say $w$, dropping $y$ from both restrictions leaves $xw$ nonaddable in both. Otherwise a leaf can be put next to the added edge to restore $xy$. The two remaining restrictions meet in $x,w,z$, contradicting the one-hinge lemma on this layer. Thus $y$ sees both hinges here and symmetrically $x$ sees both on the other layer.

There can be no $w$–$z$ path with nonempty interior entirely in one private set on either layer. On the first layer contract that interior to a single vertex, which also sees $x$. It can replace $y$ in the other restriction with its two hinge edges and the extra edge $xy$. Exchange $x,y$ for the other layer. Applying the same uniform-spokes argument to $w,z$, exactly one hinge sees each entire private set on the first layer. Say $w$ sees $U$. Then the restriction to $U\cup\{x,w\}$ cannot admit $xw$. Otherwise put $y$ along that edge with neighbours $x,w$ and attach $z$ along $yw$, retaining $wz$ if required. This restores $xy$ on the first support. But for $v\in V$ either $xvw$ or $xvzyw$ is a return disjoint internally from $U\cup\{x,w\}$. This contradiction rules out equal orientations.

## Opposite orientations

Let $x$ be active on $U$ and $y$ on $V$ on the first layer. On each layer each endpoint is inactive in one support and needs a hinge edge there. Thus each endpoint has just one hinge edge per layer. Their neighbours on a layer must differ, since otherwise the inactive leaf could be joined to the active endpoint by drawing beside its incident hinge edge. Up to exchanging hinges the first layer has $xw,yz$ and the second $yw,xz$.

Keep $U,w,z$ and only the active endpoint for $U$ on each layer. Both active endpoints see exactly $U\cup\{w\}$, **the same six private vertices and the same hinge**. Moreover we can include $wz$ on both layers. If missing, use a path through the opposite support. On the first layer the opposite support has $x$ as a leaf at $w$ and connects $x$ to $y$, so it connects $w$ to $z$ via the remaining sites, using $yz$ if needed. Its interior avoids the retained graph. On the other layer exchange $x,y$.

Each retained layer now has nine vertices. Together they contain $2\cdot7$ spokes, the 27 body edges of $K_8-pq$ and a second copy of $wz$. This is 42 edges. Both layers must be triangulations. [The checker](frame.py) builds all 50 nine-vertex triangulations by [the vertex-split proof](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md). Try each degree-seven apex, with unique nonneighbour $z$, each possible neighbour $w$ of $z$ in the body and each missing $pq$ away from $w,z$. The opposite body must be the complement on the eight sites with $pq$ dropped and $wz$ restored. Give its apex the same seven neighbours. All **1,084** opposite graphs are nonplanar.

This proves the theorem by exhaustion. The argument with equal orientations also applies to two nine-site supports. The last edge count uses the ten-site support. With two nine-site supports it is precisely the opposite orientation that the positive example realises.
