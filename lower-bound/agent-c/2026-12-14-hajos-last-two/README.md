# A merger obstruction from the last two cliques

**Computer-assisted theorem, 14 December 2026.** Start with copies of $K_{10}$ and allow ordinary binary Hajós joins and identifications of nonadjacent vertices, in any order. In the expanded tree count joins by $J$ and elementary pair identifications by $I$. Repeated subtrees count with multiplicity. Root amalgamation is part of a join, and identifying a class of size $s$ costs $s-1$.

If a construction of $H$ uses four joins and $H-e$ is biplanar for an edge $e$, then **$|H|\le27$**, hence **$I\ge19$**. The projected tree has to be a chain. If the last two ten-cliques share respectively $k,h$ sites with the preceding graph in the full projection, then
$$
 \max(k,h)\ge9,\qquad k+h\ge16 .
$$
In particular each shares at least six sites, the two cliques together introduce at most four new sites, and one introduces at most one. These conditions apply even if $H$ is not critical.

This improves the [order-34 upper limit](../2026-12-14-hajos-35/README.md) for this parent. The [proof and finite checks](CHECKS.md) leave smaller cases open. In particular, a graph left by the filters would still need a certified split. The Earth–Moon interval remains **9 to 12**.

## What this means for a single merger

Let $P$ be any parent with a subgraph $W$ given by a specified construction using $J$ joins. Suppose identifying two nonadjacent vertices of $P$ gives a biplanar quotient. Its edge image of $W$ is biplanar. This image uses the same $J$, with one additional identification exactly when both merger sites are in $W$. No assumption on how the rest of $P$ is constructed is needed.

| Joins in $W$ | Image order bound $M$ | Order bound on $W$ |
|---:|---:|---:|
| 0 through 8 | Impossible | Impossible |
| 9 | 51 | 52 |
| 10 | 67 | 68 |
| $J\ge11$ | $9J-16$ | $9J-15$ |

Consequently, even in parents of arbitrary order, **every** nine-join subgraph on 53 or more sites rules out the merger. Every one on 52 sites must contain both merger vertices. The corresponding thresholds are 69 and 68 for ten joins. Take the intersection over all such witnesses.

There is an edge test as well. Put $d(X)=6|V(X)|-12-|E(X)|$. If $X$ is the image of $W$, then
$$
 d(X)\ge \max(0,2+|V(X)|-M).
$$
For an internal merger of $u,v$ we have $d(X)=d(W)-6+|N_W(u)\cap N_W(v)|$ by duplicate suppression. In particular at order $M+1$ the endpoints must have at least $8-d(W)$ common neighbours **inside that witness**. For an external merger $X$ is just a relabelling of $W$. The test uses only the edges of the displayed image. Extra edges of the full quotient can only make a split harder.

The same reasoning applies to any sequence of legal identifications. At least $|V(W)|-M$ sites must be lost on the restriction to $W$. A homomorphism into a biplanar graph gives the same necessary conditions by identifying its independent fibres.

## Proof of the image bounds

Let $G$ be a biplanar constructible image. The [three-join exclusion and projection argument](../2026-12-13-hajos-parents/BOUNDS.md) give $J\ge9$. Set
$$
 L(J)=26+7\max(0,11-J).
$$
We prove
$$
 I\ge L(J),\qquad I+d(G)\ge L(J)+2 .
$$
Since $|V(G)|=10+9J-I$, this gives exactly the table and deficit test. For $J\ge11$ these are the [previous all-order bounds](../2026-12-14-hajos-35/README.md#biplanar-constructions-at-arbitrary-order).

Consider the full images of the two children of the last join on the final labels, with marks $xa,xb$ and bridge $ab$. If a tail is identified with the root, the bridge restores a complete projected child. This biplanar child needs at least nine joins. Thus collapse is impossible at nine joins. At ten joins the restored child must use nine, so the nine-join bound, proved first, gives at least 40 identifications on that child alone. This is more than required at ten.

Without a collapse both full images are proper projections. They admit biplanar marked deletions and need at least four joins each. The only distributions are $4+4$ and $4+5$. Neither full image can be biplanar as each uses fewer than nine joins, so each cut graph seals its mark. Write $K$ for their common sites and $j=|K|$. The [splice lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) forces $j\ge3$. With $i_1,i_2$ the identification counts in these projected parents, $I=i_1+i_2+j-1$. Each four-join parent costs at least 19 by the theorem here, and a five-join parent costs at least 12 by the previous result. Thus $I\ge40$ at nine joins and $I\ge33$ at ten.

If $I+d(G)<L(J)+2$, then either $j=3$ with $d(G)\le1$ or $j=4$ with $d(G)=0$. Both sides have at least six private sites, as both full parents have at least ten vertices. The [separator argument](../2026-12-14-s025-all-quotients/DENSITY.md#counting-the-last-join) excludes exactly these possibilities. With a shared tail, $K$ separates the two private sides, but cannot carry two edge-disjoint cycles at deficit zero or four edges at deficit one. With private tails the bridge layer has $K-\{x\}$ separating $x$ from both tails. A path to the first tail would restore the opposite sealed mark via the bridge. At $j=3$ the separating pair needs positive deficit and at deficit one needs the edge already required by the opposite separating triangle. At $j=4$ the bridge layer takes the triangle off the root and leaves only a star for a required cycle on the other layer. This proves the bounds.

By the [Hajós reduction](../2026-12-14-hajos-chain/README.md#why-use-projected-parents) any counterexample to nine contains a constructible subgraph. In a 10-critical counterexample this subgraph is the whole graph. The table concerns the specified join count. There is no upper bound here on that count for a general counterexample.

## Scope

The [278 original exact-ten parents](../2026-12-14-s025-all-quotients/README.md) already resist all legal quotients. The theorem here restricts other parents at arbitrary order. The [replay](CHECKS.md#replay) includes a separate, nonexhaustive sample of smaller four-join cases with 83 verified isomorphism types. The proof of the order bound does not depend on that sample.
