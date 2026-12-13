# Twenty-two identifications are necessary

**Theorem.** In any expanded construction from $K_{10}$ by binary Hajós joins and identifications of nonadjacent pairs, let $I$ count elementary pair identifications. A collapse of $l$ independent vertices costs $l-1$. Charge copies separately if a subconstruction is used twice. The amalgamation of the two roots belongs to the join operation.

1. If deleting one edge of the result leaves a biplanar graph, then **$I\ge10$**.
2. If the result itself is biplanar, then **$I\ge22$**.

The proof works at arbitrary order. It uses the [theorem through three joins](../2026-12-13-hajos-parents/README.md), the planar [one-hinge](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md) and [two-root](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) lemmas, the [four-site theorem](../2026-12-13-hajos-parents/FRAME.md), and nonbiplanarity of $K_9$. It does not need the four-join computation or the new frame classification.

## Projecting the construction

Suppose a construction of cost at most nine gives a graph $H$ with $H-e$ biplanar. Minimise the number of joins under these hypotheses over all $H,e$. A constructible subgraph with fewer joins and no greater cost is impossible. If it omits $e$, delete any of its edges. Likewise every proper subtree, after projection as below, resists the deletion of any one edge by minimality, even if it has many joins.

Use the [projection accounting](../2026-12-13-hajos-parents/BOUNDS.md#projection-and-accounting) recursively. At a node project the two children onto their labels in that node after all its final identifications. If a tail coincides with the root, the bridge restores the opposite full image, with no increase in cost. Otherwise the projections of both full children are proper since only their marked edges were removed. With $k$ common sites, projected child costs $i,j$ and node cost $m$ we have
$$
m=i+j+k-1 .
$$
Indeed the final losses within each child can be charged to its own projection and the cross-identifications cost $k-1$ after amalgamation.

A projected node cannot contain a constructible subgraph using fewer joins and at most that node's cost. Substitute it and move up the tree. At each step, if the subgraph lacks the current mark it survives the join unchanged, so skip the join and its other child. Otherwise join to the other child and identify equal labels. All such identifications are legal since the input subgraphs individually inject and the bridge has distinct ends. The number of common sites can only decrease. This proves the claim by minimality at the top. In particular root collapses are excluded at every node, and neither mark is present in the full output of its own node, since that too would supply a whole child.

We now reason only about these projected nodes. A **leaf** is a ten-clique. A **pure** node has cost zero. Call a node **viable after two deletions** if some two distinct edges can be deleted leaving it biplanar. A support seals a missing pair when restoring it makes the support nonbiplanar. If a child has lost just its own mark and one more edge, it seals both by the single-deletion property. Two supports sealing the same pair must meet in at least four sites. Two supports sealing $xb,xc$ with $bc$ present must meet in at least three.

## Local bookkeeping at a join

At any proper nonleaf node write the full children as $U,V$, their marks as $xb,xc$, the bridge as $bc$ and their intersection size as $k$. The three labels $x,b,c$ are distinct. Think of deletions in the output as **extra** deletions in addition to the marks. Each child must contain at least one extra deleted edge if the remainder is biplanar. Otherwise that child survives up to one deletion. An extra edge can occur in both children only if both its ends are shared. If the bridge is deleted, count it as an extra deletion in a child only when it is also an edge of the child.

With two extra deletions we use these observations repeatedly.

* If neither is shared, each child gets one. Both seal their marks. A surviving bridge forces $k\ge3$. A deleted bridge must occur in a child, and there it shares a tip with that child's mark.
* If exactly one is shared, at least one child gets just that extra deletion. For $k=2$ the shared edge uses $x$ and hence meets that child's mark.
* Two shared edges require $k\ge3$.
* A leaf with two deletions requires disjoint deletions, since otherwise a nine-clique remains. When the deletions are disjoint we can drop either tip of one deletion and still seal the other by $K_9$.

## Pure nodes

A pure nonleaf cannot be viable after two deletions. Here $k=1$ and both tails are private, so neither extra edge is shared and a deleted bridge could not also occur in a child. The surviving bridge contradicts the two-root lemma.

A pure nonleaf which becomes biplanar after **three** deletions must have just **one join**, and those three edges must form a **matching**. To see this, its two children meet only at $x$. If the bridge is deleted each child gets one of the other deletions, so both are leaves by the preceding paragraph. The extra edges avoid their own marks, hence avoid the bridge ends and each other. If the bridge survives, one child gets one extra edge, the other two. The first is a leaf sealing its mark. If the second were nontrivial, it would also seal its mark by the pure two-deletion result. The bridge forbids this. Thus both are leaves. The two extras in the second leaf must be disjoint. Otherwise drop their common endpoint. If this endpoint is on its mark there is a nine-clique. If it is off the mark there is a $K_9$ minus the mark, still sealing it against the first leaf across the bridge. Both are impossible. The sole extra in the first leaf avoids $x$, the only common site. This proves the matching claim.

## Cheap nodes with two deletions

**Claim.** A viable nonleaf costs at least two. If it costs at most three, it has just one join. At cost two its two extra deletions must be disjoint.

For cost one only $k=2$ remains after $k=1$, which fails for the same reason as at cost zero regardless of the children. At $k=2$ both children are pure. The bookkeeping forces a child with just one extra edge incident to its mark. Neither a leaf nor a pure nonleaf permits this.

For cost two the same argument at $k=2$ works with child costs at most one. At $k=3$ both children are pure. Any child with just one extra edge must be a leaf. A nonleaf getting both extras seals every shared extra, by the pure two-deletion result. If just one extra is shared, the opposite child seals it as well, impossible at $k=3$. If both are shared, a nonleaf would need three disjoint lost edges including its mark. The two shared edges alone cannot be disjoint on three sites. Thus both children are leaves.

In this last case suppose the two extra edges meet at $y$. Both leaves must contain $y$, and $y$ cannot be on either mark, since dropping it would leave a nine-clique in that leaf. The bridge therefore survives. Drop $y$ from both leaves. We obtain two nine-cliques missing their marks, now meeting in only two sites, contrary to the two-root lemma.

For cost three, $k=2$ again forces an incident pair of losses in a child with cost at most two, now excluded. For $k=3$ the children have cost at most one in total and nonleaves resist two deletions. The case of one shared edge is excluded for a nonleaf exactly as before. With both shared, at least one extra contains $x$. Two nonleaves would seal the same gap on three common sites. If one side is a leaf, drop $x$ there. We get either a nine-clique or a nine-clique missing just the other extra, which the nonleaf also seals. Finally $k=4$ leaves two pure children. A nonleaf would need both extras, disjoint from each other and from its mark. Both cannot be shared since that would require five sites including $x$. If one is shared the opposite leaf seals it even after dropping $x$. Its intersection with the nonleaf would then have size only three. This proves the claim.

## Two useful smaller supports

**Cost two.** For a viable nonleaf of cost two, at least one of its two deleted edges is sealed by a $K_9$ missing that edge and **avoiding both ends of the other deletion**.

Indeed the two children are leaves meeting in three sites. The two disjoint extra deletions cannot both be shared. If one is shared, use the leaf receiving only that deletion in addition to its mark. The shared deletion uses the two common sites other than the root. Drop the root. Neither endpoint of the other deletion remains in this leaf. If neither is shared then the bridge survives, since a deleted bridge would give two incident losses in a leaf. Each leaf gets one extra. No endpoint of either extra can be shared. Otherwise drop that endpoint from its leaf, still sealing the internal mark against the other leaf across the bridge on just two common sites. Now drop the root in either leaf to obtain the assertion.

**Pure with three deletions.** A pure nonleaf becoming biplanar after three deletions has a copy of $K_9$ missing one of them, sealing that pair and avoiding **all four ends** of the other two.

By the matching result, take a leaf that receives just one extra. If the internal bridge survives, drop the internal root. The other two extras are in the opposite leaf. If the bridge is deleted, instead drop the private tail of this leaf. The other leaf's sole extra avoids the root, and neither tip of the deleted bridge remains.

In particular a cost-two viable nonleaf cannot be one of two arms meeting in exactly four sites, with common gap $g$, respective marks $xb,xc$, both arms sealing their gaps, and surviving bridge $bc$. If its smaller support seals $g$, it avoids the common root and meets the opposite support in at most three sites. If it seals its mark, it avoids the two ends of $g$ and meets the opposite support in at most two. Both conclusions are impossible.

## One and four identifications

First, any nonleaf of cost at most one becoming biplanar after **three** deletions has at most one join. The pure case was proved above. For $k=1$ use the same split into one extra on each child if the bridge is lost, or two and one if it survives. Nonleaves of cost at most one resist two deletions, so in the latter case a nonleaf on the side getting two extras would still seal its mark, impossible across the bridge. In the former case both sides must be leaves.

At $k=2$ both children are pure. There is at most one shared extra and it must include the root. A child getting all three would leave the other with at most that shared extra, impossible for a pure child since the two losses would be incident. A nonleaf must therefore get exactly two extras. By the matching result neither touches its mark. Hence neither is shared and neither is the bridge. The remaining extra must hit the other child, so that child is a leaf and the extra avoids its mark and cannot be the bridge either. The nonleaf seals its mark by pure two-deletion resistance. The surviving bridge contradicts the two-root lemma.

**Claim.** A viable nonleaf of cost four has at most two joins. At its join the two children have total cost $5-k$.

* For $k=2$ some child gets just one extra incident to its mark. This costs at least three, so it has one join and the other child is pure. If that pure child receives both extras then one is shared and touches its mark, ruling out a nonleaf by the matching result. With only one extra it too must be a leaf.
* For $k=3$ any child receiving one extra is viable after two deletions. If exactly one extra is shared, the child receiving both must also be viable after two deletions. Restore the shared extra there. If the result were nonbiplanar we would have two seals of that extra on just three common sites. If both extras are shared then at least one uses $x$. With costs zero and two the pure child is a leaf by the matching result. With costs one and one, two nonleaves would each seal a shared extra by resistance to double deletions. Thus at least one side is a leaf. Drop $x$ from that leaf. This gives either a nine-clique or a nine-clique sealing the other extra. In the latter case the other child must be viable after restoring that extra, as the two supports would again meet too little. Thus in all cases each nonleaf is viable after two deletions, and the total cost two allows at most one such nonleaf, with just one join.
* For $k=4$ the total cost is one. A nonleaf must receive both extras and has at most one join by the triple-deletion argument. If both children were nonleaves the pure child would require three disjoint losses including its mark. This needs five shared sites including $x$, impossible.
* For $k=5$ both children are pure. If both are nonleaves, each must receive both extras, each seals all three of its losses, and the five common sites are precisely $x$ and the four ends of the extras. The bridge survives, since neither tail can be in an extra by the matching result. Use the smaller nine-site support in either child. If it seals an extra, it misses $x$ and the ends of the other extra, leaving at most two common sites. If it seals the mark, it misses all four ends of the extras and has at most one common site. Both are impossible. Thus there is at most one nonleaf, with at most one join.

## The last join of $H$

Use marks $ra,rs$, bridge $as$, projected costs $i,j$ and $h$ common sites. Both cut children must contain $e$ before its deletion, and after deletion they seal $e$. Thus $h\ge4$. If both are nonleaves, each costs at least two and $i+j\le6$. If both cost at most three each has one join, contrary to the theorem through three joins. Otherwise the costs are two and four and $h=4$. The cost-two arm has disjoint losses, so the bridge survives. This is the four-site impossibility proved above.

Take one child to be a leaf $Z$ with mark $rs$, and call the other $A$ with mark $f=ra$. The gaps $e,rs$ of $Z$ must be disjoint. The site $a$ cannot be in $Z$ or $ra$ would be restored. Hence $e,f$ are disjoint and $as$ survives. Dropping $r$ from $Z$ still seals $e$, so $h\ge5$. We have $I(A)\le5$. By the preceding claims and the three-join theorem the only possibility is
$$
I(A)=5,\qquad h=5,\qquad J(A)\ge3 .
$$

Thus any support in $A$ sealing $e$ must contain all four sites of $(A\cap Z)-\{r\}$, using $Z-r$. Any support in $A$ sealing $f$ needs at least three sites in $Z$, using $as$.

## Inside the cost-five child

Apply the local bookkeeping to $A$ with extras $f,e$. Its children $U,V$ have total cost $6-k$. Neither $k=1$ nor two shared extras at $k<4$ can occur.

**Two common sites.** Some child $U$ gets only one extra incident to its mark $xb$. It costs at least three. The other child $V$ costs at most one and must be a leaf. Indeed if it gets both extras, restoring the shared one must leave a biplanar double deletion, since otherwise it seals that extra against $U$ on only two sites. Write $xc$ for its mark.

* If $U$ gets $e$, then $V$ gets $f$. If $e$ is shared it uses $x$, and if it is not shared it occurs only in $U$. In both cases dropping $x$ from $V$ leaves a nine-clique sealing $f$. But $U$ contains all four sites in $(A\cap Z)-\{r\}$, so $V-x$ meets $Z$ in at most two sites, including the possibility of $r$. This contradicts the outer bridge.
* If $U$ gets $f$, dropping $x$ from $V$ leaves a nine-clique sealing $e$ by the same reasoning. By the [four-site theorem](../2026-12-13-hajos-parents/FRAME.md) it needs five sites in the frame $Z-\{rs,e\}$, where here the two deletions denote edges. Thus all five sites shared by $A,Z$ are in $V$. The support $U$ sealing $f$ then meets $Z$ in at most two sites, again impossible.

**Three common sites.** As in the cost-four claim, both sides are viable after two deletions, using restoration of a shared extra if needed. Their costs sum to three. At most one is a nonleaf and it has only one join.

**Four common sites.** The costs sum to two. If neither extra is shared, both sides are viable after two deletions, so $J(A)\le2$. If exactly one is shared, the child receiving just that extra is either a leaf or a cost-two nonleaf. For a leaf, drop $x$ to seal the shared extra against the other child on just three sites. Thus the other child must be viable after restoring that extra and has at most one join. For a cost-two nonleaf the opposite child is pure and gets both extras. If that opposite child is a nonleaf it seals all its losses, and the bridge survives by the matching result. Now the smaller support of the cost-two child gives the four-site impossibility above, using just the two seals of the opposite child for the shared extra and its mark. The opposite child must therefore be a leaf.

If both extras are shared then one uses $x$. If the costs are one and one, each child has at most one join by the triple-deletion result. For costs zero and two the pure child is a leaf by the matching result. Dropping $x$ there leaves a nine-clique sealing the other extra, forcing viability of the cost-two child after restoring that extra. Again $J(A)\le2$.

**Five or six common sites.** The costs sum to at most one, so each child has at most one join. To have $J(A)\ge3$ both must be nonleaves with both extras shared. Both seal $e,f$ and their own marks. Each contains the four sites of $(A\cap Z)-\{r\}$ and also $r,a$, forcing $k\ge6$. At six both children are pure and the common sites include $x$ and the four ends of $f,e$, all distinct by the matching result. The bridge survives. The smaller support in either pure child, if sealing an extra, misses at least three of the six sites and needs four. If sealing its mark it misses at least four and needs three. Both are impossible.

This proves that no one-edge deletion witness costs at most nine.

## From ten to twenty-two

If a biplanar construction used at most twenty-one identifications, minimise joins under that budget. A root collapse or a biplanar full projected child contradicts minimality. Each full projected child with its mark removed is biplanar and therefore needs at least ten identifications by the result just proved. The two marks are sealed in their respective cut children, so the bridge forces at least three common sites by the two-root lemma. Projection accounting gives at least $10+10+(3-1)=22$ identifications.

These are operation counts in expanded constructions of arbitrary size. They imply neither a criticality hypothesis on the parents nor an order bound of twenty-two for a counterexample.
