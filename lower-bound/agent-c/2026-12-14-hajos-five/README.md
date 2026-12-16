# Five Hajós joins with two joins on each side

**Computer-assisted theorem, 15 December 2026.** Start with copies of $K_{10}$ and allow ordinary binary Hajós joins and identifications of nonadjacent vertices in any order, suppressing duplicate edges. Count joins in the expanded tree. If the two children of the last join use **two joins each**, the result $H$ satisfies
$$
H-e\text{ is nonbiplanar for every edge }e.
$$
There is no bound on the number of identifications. The proof uses independent planar layers and makes no criticality assumption on either parent.

This settles the $2+2$ split at five joins. The $1+3$ and $0+4$ splits are still open. By [resistance through four joins](../2026-12-14-hajos-overlap/README.md), a biplanar 10-constructible graph needs at least eleven joins. **At exactly eleven joins both projected children must now have five joins ending in one of the two unbalanced splits.** Indeed in a minimum biplanar construction a collapse of the final root onto one of the tails restores the opposite child, giving a shorter one. Otherwise the full projections of both children are proper and each survives in the biplanar union with at most its mark missing. Each needs at least five joins, so equality in $5+5+1$ forces both counts. The new theorem applies independently to each child. The Earth–Moon interval remains **9 to 12**.

## Reduction

Suppose $G=H-e$ is biplanar. A subgraph of $H$ constructible with fewer joins would survive with at most one deletion, contrary to the four-join theorem. Apply [projection and substitution](../2026-12-13-hajos-leaf/README.md#projection-and-missing-marks) from the top down. The sole possible collapsed edge at each projection is the cut mark. Its collapse would restore the opposite child by the bridge. No cut mark can reappear in $H$, and no full projected node can be replaced by a shorter constructible subgraph. Indeed the replacement passes up the tree, skipping a join when its required mark is absent and otherwise using a disjoint copy of the opposite child and identifying equal labels afterwards.

Write $L,R$ for the two full projected children, $r$ for the common root and $a,b$ for the distinct tails. Neither tail is $r$. Both children contain $e$ after their marks are cut, or one survives with just its mark missing. Thus
$$
G=(L-\{ra,e\})\ \cup\ (R-\{rb,e\})\ \cup\ (\{ab\}-\{e\}).
$$
Each double-deleted child is called an arm. Each **seals** both missing pairs, meaning that adding either edge to that arm gives a nonbiplanar graph. This follows directly from single-deletion resistance. Each layer of the support connects the sealed ends and admits no extra edge joining them, even after re-embedding. In particular no same-layer path with all internal vertices outside the support can join them. Contract such a path to supply the edge.

The [one-hinge lemma](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md) forces at least four sites in the intersection since both arms seal $e$. The [two-root splice](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) applies to the marks when the bridge survives. The search allows $e$ incident with a mark, $e=ab$, a bridge already present on either side, and arbitrary additional overlap.

## What closes the search

[Enumeration and replay](CHECKS.md) cover 11,190 labelled arms before coalescing marked copies, 7,995,718 pairs of candidate overlap sets and 5,843 residual records. Two traversals agree by order, overlap, type and multiplicity. Of **2,416 graph types**, 52 have checked exclusions in the four-join census, 649 are excluded structurally and 1,715 use 1,725 new DRAT proofs. No residual is UNKNOWN. These counts refer to the specified split.

* [Two gaps separating at the same hinges](DOUBLE.md) give a new obstruction at arbitrary order. If a bridge separates one gap of each of two frames, forcing the other gaps to separate as well can make an entire layer nonplanar. The opposite layer would have to contain one of just seven possible subgraphs from each frame. This excludes seven of the hardest types, including cases with four shared sites.
* [Exterior completion and low triangle counts](GEOMETRY.md) give other all-order tests and a checked counterexample to an overly general induction on sealed pairs. A [separate four-bridge argument](GEOMETRY.md#four-bridges-at-a-single-tip) handles the last exceptional order-23 graph.

## Restrictions on the remaining splits

There is a useful immediate way to apply the theorem when the displayed tree is unbalanced. Let the last join cut $f=ra$ in a graph $A$ and $rs$ in $Z$. Inside $A$ let $U,V$ be joined on $xb,xc$, supplying $bc$. Suppose $V$ has two joins and $U,Z$ have one join between them. The following possibilities are excluded.

1. Only $U-xb$ supplies $f$. Join $U$ to $Z$ first at $r$ and then join to $V$ at $x$. The edge $xb$ is still available and any extra copy of it is harmlessly deleted.
2. Only the bridge $bc$ supplies $f$, with $r=b$. Join $U$ to $Z$ on $bx,bs$ and then use $xs,xc$ to supply $sc$. The case $s=x$ would already restore $xc$ in $H$.

In both cases identify equal labels after each join. These give a subgraph of $H$ with split $2+2$, which survives in $G$ up to one deletion. This uses the same [reassociation argument](../2026-12-13-hajos-four/README.md#remaining-shapes) as at four joins. Multiple contributions to $f$ need separate treatment. In particular one cannot simply rebalance all trees.

The next direct case is $1+3$. Its smaller arm comes from the [existing one-join list](../2026-12-13-hajos-four/README.md#complete-enumeration). In a three-join child ending with a leaf opposite two joins, the mark cannot come solely from the leaf, nor solely from the bridge rooted at the leaf tail. The two-traversal calculation here does not enumerate three-join arms. A biplanar single-edge deletion at any greater depth would still require a further argument to obtain a biplanar ten-chromatic graph.
