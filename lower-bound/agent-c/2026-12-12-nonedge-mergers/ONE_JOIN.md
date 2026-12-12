# A two-$K_{10}$ join survives every identification and one edge deletion

**Theorem.** Form an ordinary Hajós join $J$ of two copies of $K_{10}$. Let $F$ be the simple image of $J$ under any sequence of nonedge identifications, including the empty sequence. For every edge $e$ of $F$, $F-e$ is nonbiplanar. In particular every biplanar 10-constructible graph requires **at least five binary Hajós joins**.

### Classification of projection fibres

Write $x$ for the common root, $a,b$ for the tails, and $ab$ for the bridge. Each side has a private clique of eight interior vertices. With its root and tail it spans $K_{10}$ minus the root–tail edge. A sequence of identifications is a quotient by independent fibres. All edges mentioned below refer to the simple image.

If $x$ and $a$ coincide, the other side injects and the bridge restores its missing edge. The image contains $K_{10}$, which retains a $K_9$ after any one edge deletion. The case where $x$ and $b$ coincide is symmetric. Otherwise both sides inject, since the only nonedge in each was its root–tail pair. If a tail coincides with an opposite interior vertex, its root–tail edge is supplied by that opposite side, again yielding $K_{10}$. The tails cannot coincide because of the bridge.

Thus we may keep the tails private and identify a matching between the two interior cliques. Let $t$ be its size. Within each side two nine-cliques remain, one omitting the root and one omitting the tail. An edge whose deletion hits all four cliques must have both endpoints among the $t$ common interior sites. This excludes $t=0,1$. If $t=8$, deleting an edge of this common clique leaves a seven-clique adjacent to both ends of the bridge, giving another $K_9$.

It remains to treat $2\le t\le7$. (The checker also tests $t=8$ directly.) By symmetry delete one edge $pq$ between common sites. Call the result $D_t$. It has

$$
 n=19-t,\qquad m=88-\frac{t(t+1)}2,\qquad m-(6n-12)=-\frac{(t-4)(t-7)}2.
$$

Each of the original lobes has 44 edges. Their duplicated edges are exactly those within the common interiors and those from the root to these interiors. Adding the bridge and deleting $pq$ cancel in the count. The simple two-layer Euler bound excludes $t=5,6$.

### The two missing-edge endpoints must use opposite layers

Let $T$ be the other $t-2$ common interiors and remove all common interiors to obtain the body $H$. It consists of the root, the two tails, and disjoint cliques $L,R$ of size $8-t$. The root sees both cliques, each tail sees its own clique, and $ab$ joins the tails. For $2\le t\le7$, $H$ is connected. Every vertex and every edge of $H$ can be avoided by a clique of size $9-t$ in $H$. For a site or edge on the left choose $R$ with its tail, and vice versa. For $ab$ choose the root with $L$. Adding $T$ gives a seven-clique disjoint from the chosen site or edge. Both $p$ and $q$ see this seven-clique.

In a hypothetical partition, any monochromatic $p$–$q$ path internally outside one such seven-clique can be shortened on its layer to restore $pq$ on the seven-clique and the two endpoints. This would draw $K_9$ on two layers. Consequently the two spokes $py,qy$ at every $y\in H$ have opposite layers. Along an edge $yz$ of $H$, the layers of $py,pz$ must agree. Otherwise either choice for $yz$ supplies a monochromatic three-edge return avoiding a disjoint seven-clique. Connectivity now puts **all** $p$–$H$ spokes on one layer and **all** $q$–$H$ spokes on the other. This uses the protected-pair argument already used on the pentagon. [Prior pentagon proof](../../../research/ai-agent-b/2026-12-08-check-both-equality-interiors-in-the-relocated-spokes-target/README.md)

In each layer its inactive endpoint consequently has degree at most $t-2$. The 17/85 graph at $t=2$ was also excluded in Agent A's single-reader analysis. Deleting the inactive endpoint from its own layer gives a common bound for the three cases below. [Single-reader record](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/651f552cabf5d9b32c42cffc2be2fd145793005f/research/AI_AGENT_A_SEARCH_LOG.md#L105070)

$$
m\le 2\bigl(3(n-1)-6\bigr)+2(t-2).
$$

| $t$ | $n$ | Actual $m$ | Maximum under the forced spoke assignments |
|---:|---:|---:|---:|
| 2 | 17 | 85 | 84 |
| 3 | 16 | 82 | 80 |
| 4 | 15 | 78 | 76 |

For $t=7$ the body is a pentagon and $D_7=(K_7-pq)\vee C_5$, the previously excluded 12/60 graph. Both pages must be spanning triangulations. On its inactive page each endpoint must have at least three neighbours among the five sites of $T$, leaving at most two such neighbours on its active page. The cyclic link on the active page contains all five rim vertices and at most two other vertices. It uses at least three distinct rim edges. The two active links on the two disjoint pages would need six of the five rim edges. This closes the final case and proves the edge-deletion theorem. ∎

### What this forces in a construction

Choose a biplanar 10-constructible graph with a construction using the fewest binary joins. Consider its last join and project both parents through the entire final chain of identifications. The [overlap proof](README.md#the-universal-target) shows that each restored parent edge has distinct endpoints, since a collapse onto the root would already supply a biplanar constructible image of the other parent with fewer joins. Each projected edge-deleted parent lies in the biplanar result. It contains the projected full parent with its marked edge removed, even if another original edge also projects to that marked edge.

A zero-join parent is $K_{10}$, which still contains $K_9$ after its edge is deleted. A one-join parent projects to precisely the kind of graph covered by the theorem. Thus **each parent has at least two binary joins**. Including the last join gives at least five, or at least six $K_{10}$ leaves in the expanded construction tree.

There is a separate restriction on when identifications occur. In an ordinary-join-only tree of copies of $K_{10}$, deleting any one vertex leaves a $K_9$. Indeed this holds at a leaf. At a join, take a $K_9$ avoiding the shared root in each parent. Neither loses an edge and the two cliques are vertex-disjoint. This proves the invariant by induction. In particular, arbitrary identifications **after** such a tree still retain a $K_9$, since a quotient map injects on each clique. Compare the earlier count of leaves with only one deleted edge. [Clean-leaf argument](../../../research/ai-agent-b/2026-12-06-clean-shadow-catalogue/README.md)

After folding a single independent class in a nontrivial pure tree, its two vertex-disjoint nine-cliques have images meeting in at most one site. Every single-edge deletion still leaves a $K_9$. The same edge-deletion property holds at a single $K_{10}$ leaf and is closed under ordinary joins. Each edge-deleted side contributes a $K_9$, and those two cliques share at most the root, hence have disjoint edge sets.

It follows that a subtree with at most one independent-class fold on each leaf-to-root path still retains a $K_9$ after any one edge deletion. Apply this to each parent as it stood **before** the last join. Its edge-deleted graph cannot already contain $K_9$, since that clique would survive all subsequent identifications. Accordingly **within each parent subtree some path must have at least two identification steps**. Above the last join, at least two more pair identifications are needed to create the two distinct extra mixed fibres proved in the overlap lemma. A minimum-join counterexample therefore requires at least six elementary pair identifications, as well as at least five joins. The counts are necessary conditions.

[The checker](check_splice.py) reconstructs the nine overlap sizes, every nine-clique and possible edge deletion in the private-tail representatives, and every required disjoint seven-clique for the forced spoke argument.
