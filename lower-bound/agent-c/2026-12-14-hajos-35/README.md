# Twelve identifications for a biplanar deletion, twenty-six for a biplanar graph

**Computer-assisted theorem, 14 December 2026.** Take any expanded construction from $K_{10}$ by ordinary binary Hajós joins and identifications of nonadjacent pairs. Let $J$ count joins and $I$ count elementary pair identifications. A repeated subtree counts each time. The root amalgamation is part of the join, and identifying an independent class of size $s$ costs $s-1$.

1. If the result $H$ has a biplanar single-edge deletion, then **$I\ge12$**.
2. If $G$ is itself a biplanar result, then **$I\ge26$ and $I+d(G)\ge28$**, where $d(G)=6|V(G)|-12-|E(G)|$.

In particular a four-join parent admitting a biplanar edge deletion has at most **34 vertices**. At the known minimum threshold of nine joins a biplanar construction has at most **65 vertices**, or **63** at Euler equality, since the order is $10+9J-I$. These are conditional bounds at fixed join counts. The [all-order reduction](../2026-12-12-nonedge-mergers/README.md#the-universal-target) and [exclusion of all quotients of the 278 original parents](../2026-12-14-s025-all-quotients/README.md) still apply.

The Earth–Moon interval remains **9 to 12**. A successful first merger would still give a non-nine-colourable biplanar graph. The results constrain its constructible subgraph without imposing criticality on the construction parents. The [four-join chain](../2026-12-14-hajos-chain/README.md) remains open at higher identification costs.

## Framework

Suppose $H-e$ is biplanar with $I\le11$. Minimise $J$ among such examples. By the [previous counting theorem](../2026-12-14-hajos-chain/COST.md), $I=11$. By the [three-join exclusion](../2026-12-13-hajos-parents/README.md), $J\ge4$.

Use the [projection and substitution argument](../2026-12-13-hajos-four/COST.md#projecting-the-construction). At a join take the **full** child images on the output labels, before removing either mark. At root $x$ with marks $xb,xc$ the output is the union of the cut children with bridge $bc$. If a tail collapses to the root, the bridge restores the other full child. A restored mark likewise supplies an entire child. Either shortens the construction. A shorter subgraph within the same cost can be substituted up the tree, skipping a join if its mark is absent and otherwise using the same opposite child. No overlap increases. Thus $x,b,c$ are distinct, both projected children are proper images and neither mark occurs in the output of its join. With $k$ common sites and projected costs $i,j$, the node costs $i+j+k-1$. This follows by counting order losses on each side and the $k-1$ shared labels beyond the root.

Every proper projected node resists deleting just one edge by minimality. Call it *viable after $s$ deletions* when some $s$ distinct edge deletions make it biplanar. Call a zero-cost node *pure*. A leaf is a ten-clique. At a join count a deleted output edge as an **extra** in each child containing it after its mark was cut. A shared extra has both ends among the $k$ sites. A deleted bridge may occur in neither, one or both children. Each child needs at least one extra, in addition to its own lost mark.

A remaining support seals a pair when restoring it is nonbiplanar. In particular a child with only two losses seals both. A support cannot have a same-layer exterior path joining sealed ends, by contracting the path. We use these consequences throughout.

* Two supports sealing the same pair have at least four common sites by the [one-hinge lemma](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md). At smaller overlap, if one seals the pair, restoring it in the other must give a biplanar graph.
* If $xb,xc$ are sealed on the two sides and $bc$ survives, at least three sites are common by the [two-root splice lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex).
* A leaf with two losses requires disjoint losses. This ten-site graph is a frame. Dropping either tip of one gap gives a nine-clique minus the other gap. Such a nine-site support sealing the same gap as a frame must meet it in [at least five sites](../2026-12-13-hajos-parents/FRAME.md). Distinct frames with a common gap meet in [at least eight](../2026-12-13-hajos-four/STARS.md).

We use the [previous local bounds](../2026-12-13-hajos-four/COST.md#pure-nodes) and [cost-two triple bound](../2026-12-14-hajos-chain/COST.md#a-third-deletion-at-cost-two). They only use the local costs and single-deletion resistance of proper projections.

| Viable proper nonleaf | Consequence |
|---|---|
| Two deletions | Costs at least two. At costs two or three it has one join. At cost four it has at most two joins. |
| Two deletions, cost two | Losses are disjoint. It cannot be an arm sharing four sites and an extra with another arm sealing that extra and its mark across a surviving bridge. |
| Three deletions, cost at most one | Has one join. At zero cost the three losses are a matching. A nine-site support seals one loss and avoids all four ends of the others. |
| Three deletions, cost two | Has at most two joins. |

## New local bounds

The [finite checks](CHECKS.md#local-checks) give three useful facts.

* **One join, cost one, three losses.** At least five distinct ends occur. A nine-site support seals one loss and contains at most one site from the union of the other two losses.
* **Two joins, cost two, three losses.** The losses form a matching.
* **Two joins, cost four, two losses.** The losses are disjoint. Moreover, if one is the mark and one is a shared extra, the arm is impossible at four common sites with any arm sealing the same extra and its own mark across a surviving bridge.

In the last fact one can try each four-set containing the root and the two ends of the extra. Each smaller seal of that extra must contain all four sites. Each smaller seal of the mark must contain at least three. Every choice fails.

### Four deletions at zero cost

A pure nonleaf viable after four deletions uses **at most two joins** and the losses have **at least six distinct ends**. At its last join the children meet only at the root. If the bridge is lost, the other three extras split one and two. The first child is a leaf and its extra avoids the root and its tail. The two other extras have at least three ends, and the bridge adds at least the tail of the first child. The other child has at most one join.

If the bridge survives, at least one child must be viable after restoring its mark or the two-root lemma fails. In a one-three split the first child is a leaf sealing its mark. The second after restoration is either a leaf or a pure node viable after three deletions, hence has at most one join. Its extras use at least four sites. Even a leaf cannot lose just a triangle, since the remainder is a [seven-clique with three common neighbours](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md). Add the two private ends of the first extra. In a two-two split the child allowing restoration must be a leaf with disjoint extras. The other has at most one join. The extra ends number at least $4+3-1=6$.

### Three deletions at cost three

**Claim.** A viable proper node after three deletions at cost at most three uses at most two joins.

Consider cost three. At its join the child costs sum to $4-k$.

* **$k=1$.** Losing the bridge leaves one extra in each child. If it survives, the split is one and two and the side receiving two must allow restoration of its mark. In either case both children are viable after two deletions. Total cost three allows at most one nonleaf, with one join.
* **$k=2$.** At most one extra is shared and it contains the root. No child gets all three since the opposite child would have just one extra incident to its mark, impossible at cost at most two. Two nonleaves would each need two extras, including a shared one. If one has cost two the other is pure and cannot receive a shared extra touching the root by the matching rule. Otherwise both cost one and seal the shared extra. A sole nonleaf with two or more joins needs cost two and gets two extras. By the new matching fact neither is shared. The leaf gets one, and the bridge cannot be deleted since it would meet a mark on the side supplying it. Both sides seal their marks, impossible.
* **$k=3$.** A child receiving two extras has three losses. If a nonleaf, their ends number at least five, so its extras cannot both be shared on three sites. Two nonleaves receiving two extras each would seal a common loss on just three sites. If both receive all three, the extras are the triangle on the intersection. Restoring any one leaves three losses on at most four sites in each, so both seal it. If just one receives all three the opposite child must therefore be a leaf. Drop the root from that leaf. All its extras are shared, so this gives a nine-clique or a nine-clique sealing a shared loss. In the latter case restoring it opposite is possible and leaves at most one join there. In all other cases each nonleaf has at most one join and there is at most one nonleaf.
* **$k=4$.** Both children are pure. A child receiving all three cannot have all three shared, by the six-end result. Nor can a nonleaf opposite it get two shared extras, since its three losses would have to be disjoint, needing five common sites including the root. If the opposite leaf receives a single extra, or two with one incident to the root, drop the root to get a nine-clique or a seal on at most three common sites. Restoration opposite then gives at most one join. If two shared extras avoid the root they have the form $pq,pr$ on the other three sites. A nonleaf receiving all three and having at least two joins must be a pure two-join graph. The [four-loss check](CHECKS.md#local-checks) excludes this case.

  Finally, if neither gets all three, two nonleaves must each be pure one-join graphs with two extras. They share exactly one extra by the matching rule. The bridge survives since a deleted bridge would be incident to a mark in a child supplying it, and all three extras have to occur in the children. The [paired-arm check](CHECKS.md#local-checks) excludes this case.

This proves the claim.

### Two deletions at cost five

**Claim.** A viable proper node after two deletions at cost at most five uses at most two joins.

At cost five the child costs total $6-k$. For $k=1$ both children need exactly one extra and the bridge survives, impossible by the two-root lemma. At $k=2$ a child receiving just one extra has that extra incident to its mark. Indeed a shared extra uses the root. Without sharing, a surviving bridge contradicts the two seals and a deleted bridge must hit a child. The incident pair costs at least three. Even at cost four that child has only one join by the new disjointness fact. The other child has cost at most one and must be a leaf. If it got both extras it could restore the shared one by the opposite seal and hence would still be viable after two deletions.

For $k=3$ with at most one shared extra, both sides are viable after two deletions, restoring the shared loss on the side receiving both when needed. If both extras are shared, a nonleaf of cost at most one is impossible by the five-end or matching condition. Since the total cost is three there is a leaf. Dropping the root from it gives a nine-clique or seals a shared extra, forcing double-deletion viability opposite. In all cases the total cost allows at most one nonleaf, with just one join.

For $k=4$ the total cost is two.

* With no shared extra both are viable after two deletions. With one shared extra, if the child receiving just that extra is a leaf, drop the root there. This seals the shared extra with at most three sites in the opposite child, so the other side can restore it. Otherwise the first child costs two and the second is pure. If that second child were a nonleaf, it would seal both extras and its mark. Its three losses form a matching, so the bridge survives. This contradicts the cost-two four-contact restriction. Thus there is at most one nonleaf and it has one join.
* With both shared, suppose one child is a leaf. If the opposite child has at least two joins it must have cost two and its three losses must be disjoint, requiring five shared sites including the root. If both are nonleaves, neither can be pure for the same matching reason. At costs one and one each needs five distinct ends, hence both tails are private. A smaller nine-site seal from either side cannot seal an extra because it misses at least one end of the other shared extra. It cannot seal its mark because it misses at least two shared sites while the bridge survives. This excludes two nonleaves.

At $k=5,6$ each child costs at most one. Two nonleaves would both receive both extras, and at least one would be pure. Its smaller support, if sealing an extra, misses the root and the two ends of the other extra. If sealing its mark it misses all four ends of the extras. This leaves at most three or two common sites respectively, impossible since the bridge survives. This proves the claim.

## Reduction at the last two joins

Write $h$ for the intersection size at the last join. Each side must contain $e$ and seals it and its mark in its cut graph with $e$ removed. Thus $h\ge4$ and the projected costs sum to $12-h$.

If both are nonleaves then each costs at least two. A cost of six requires $h=4$ and the other cost two. The latter side has disjoint losses, so the bridge survives and the cost-two four-contact restriction applies. Otherwise each side has at most two joins by the new cost-five bound. One join each or a one-plus-two split has already been excluded by the [three-join theorem](../2026-12-13-hajos-parents/README.md) and the [first four-join result](../2026-12-13-hajos-four/README.md). Two joins each requires costs four and four at $h=4$, excluded by the new four-contact check. This deals also with the possibility of **five** joins at the top.

Take a leaf $Z$ opposite $A$ and write
$$
 H=(A-f)\cup(Z-rs)\cup\{as\},\qquad f=ra.
$$
Here $e$ avoids $r,s$ by the leaf condition, and $a$ lies outside $Z$ since $f$ is absent in $H$. Thus $f,e$ are disjoint. Dropping $r$ from $Z$ leaves a nine-site seal of $e$, so $h\ge5$. Since $A$ is viable after two deletions and has at least three joins, the cost-five bound gives $h\le6$.

Write $A=(U-xb)\cup(V-xc)\cup\{bc\}$, with $k$ common sites. The costs of $U,V$ sum to $13-h-k\le8-k$. The two extras in $A$ are $f,e$. If each child has at most one join, use the three-join result or the [exclusion of a leaf opposite a one-plus-one join](../2026-12-13-hajos-leaf/README.md). We show that the only remaining possibility is **a two-join graph opposite a leaf**.

* **$k=1$** is impossible as before.
* **$k=2$.** As above some child $U$ receives one extra incident to its mark, costing at least three. The other is viable after two deletions. If both are nonleaves then $U$ costs at most four and has one join by the disjointness fact. The other has cost at most three. Take $V$ a leaf. At $h=6$ the cost-five bound gives at most two joins in $U$. At $h=5$ use the [earlier two-site argument](../2026-12-14-hajos-chain/COST.md#one-or-two-common-sites). If $U$ seals $e$, then $U$ contains all four sites of $(A\cap Z)-\{r\}$. Dropping $x$ from $V$ leaves a nine-site seal of $f$, meeting $Z$ in at most two sites, impossible across $as$. If $U$ seals $f$, then $V-x$ seals $e$ on nine sites and needs all five contacts with $Z$ by the frame theorem. Now $U$ meets $Z$ in at most one site, again impossible. To see the stated seals, the other extra is in $V$ and any shared extra uses $x$. Dropping $x$ removes that shared extra if present.
* **$k=3$.** At most one extra is shared by disjointness. Both children are viable after two deletions, by restoration when necessary. Total cost at most five leaves at most two joins on either side and only one on each if both are nonleaves.
* **$k=4$.** The total cost is at most four. With no shared extra both children are viable after two deletions. With one shared extra a leaf receiving just the shared one can drop $x$, forcing double-deletion viability opposite. If a nonleaf receives just the shared one it costs at least two. A nonleaf opposite therefore has cost at most two. For that opposite side to use two joins it needs exactly cost two and all three losses disjoint. It seals them all, so the surviving bridge contradicts the four-contact restriction on the first cost-two side.

  With both extras shared they cover all four sites, including $x$. Dropping $x$ from a leaf forces double-deletion viability opposite. If both are nonleaves, one with at least two joins needs cost at least two. At cost two its losses cannot meet, but its mark meets an extra. At higher cost the other nonleaf has cost at most one. A pure nonleaf would require six distinct ends and there are at most five. Thus the costs must be three and one with $h=5$. Both sides resist two deletions by the earlier local bounds and seal $e$ on their own sites. Each side must contain the four sites of $(A\cap Z)-\{r\}$ by the seal on $Z-r$, as well as $r,a$ by sharing $f$. These six sites cannot all be common.
* **$k\ge5$.** The total cost is at most three. A child with at least two joins must receive both extras and has exactly two joins by the triple bound. If the opposite side were also a nonleaf it would have cost at most one and receive both extras too. If pure, its smaller support contradicts the overlaps just as for $k=5,6$ in the cost-five proof. Here $k\le6$ since the first child costs at least two. Otherwise the costs are two and one, $h=k=5$. Both seal $e$ and both contain $r,a$, again requiring six common sites.

This proves the reduction to four joins. Its order must be $10+9\cdot4-11=35$. The [order-35 enumeration](CHECKS.md#order-35) rules out that entire chain. This contradiction proves the first assertion.

## Biplanar constructions at arbitrary order

As before, if a biplanar construction cost at most 25, minimise joins subject to that budget. A root collapse or a biplanar full projected child gives a shorter example. The full projected children both admit biplanar marked deletions and each costs at least 12. Their seals force $k\ge3$ common sites. This gives $I\ge12+12+2=26$.

Apply the [separator-cycle argument](../2026-12-14-s025-all-quotients/DENSITY.md) with these increased bounds. For completeness suppose $I+d<28$, so $I\le27$. A root collapse restores an entire biplanar child costing at least 26. The collapsed side costs at least one including its collapsed pair. Equality forces overlap only at the root and $d=0$, impossible for a cut vertex with private sites on both sides. Without a collapse each parent costs at least 12, hence at most 15, and seals its mark after the cut. Thus $3\le k\le4$ and each side has at least six private sites.

At deficit zero a separator must carry two edge-disjoint cycles. At deficit one a separator with at least two sites on each side must carry at least four edges. If either tail is shared, the intersection separates the sides, impossible since $k\le4$ and $k=3$ when $d=1$. For private tails the bridge layer has the common sites other than the root separating it from both tails. The other layer has all $k$ common sites as separator. At $k=3$ the bridge layer needs positive deficit. At deficit one its separating pair must be adjacent, consuming an edge required by the separating triangle in the opposite triangulation. At $k=4$ both layers triangulate. The first consumes the triangle off the root, leaving only a star available for a required cycle in the other. This proves $I+d\ge28$.

## Verification

[CHECKS.md](CHECKS.md) specifies the exact finite domains, the earlier exclusion tests, the two matching traversals and the replay commands. These new computations use necessary conditions and complete finite enumeration. There are no new SAT verdicts and no cutoff is used as a proof.
