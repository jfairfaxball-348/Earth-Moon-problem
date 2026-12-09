# Whole heavy pentagons cannot attain the rainbow-slot equality

Under the hypotheses of the [rainbow-slot lemma](../2026-12-09-rainbow-support-surplus/), suppose a whole low component T is a five-cycle with nine common exterior neighbours A. Write q(v)=d(v)−12. Then

```
sum over v in A of min(q(v),4) >= 16.
```

This narrowly improves the analytic lower bound of 15. It is not a universal colouring theorem.

## Reduction to two sets of exterior sites

At equality 15, all nine sites are safe and the rainbow-slot inequality is tight, with zero neighbourhood gap and clique number six. Zero gap means every closed neighbourhood in A is a clique, hence A is a disjoint union of cliques, one of order six. Consequently A has a partition into sets of sizes six and three with every cross pair nonadjacent. The geometry check below does not retain any edges internal to these two sets.

For a vertex a in A and page i, let S_i(a) be the components of the cycle restricted to page i that contain a neighbour of a in that page. The box of a is S_0(a) × S_1(a). If a cross pair had intersecting boxes, in each page the pair would have a path with all interiors in T. The [two-page identification reduction](../2026-12-09-two-page-low-reduction/) would identify the pair in the exterior and allow extension over T because a cycle vertex sees both sites. Thus cross-pair boxes must be disjoint. No restriction is imposed on boxes within either set.

## Small exhaustive check

Up to swapping pages and dihedral symmetry of T, the cycle-edge splits are all on one page, 4+1, or 3+2 with the two minority edges adjacent or nonadjacent. For each split, every exterior site is described by the subset of its five spokes assigned page zero. Sort the masks separately in each of the two cross-independent sets.

On page i, let d_i(a) be the number of retained spokes at a. The planar bipartite subgraph on the five cycle sites and the sites with at least two page-i spokes requires sum_a max(0,d_i(a)−2) <= 6. Summing over both pages and using d_0(a)+d_1(a)=5 bounds sum_{a,i} max(0,2−d_i(a)) by 3. No page can have any triple of cycle sites in three spoke masks, since those six vertices would give a K3,3 subgraph.

The [replay](verify.py) enumerates all multisets surviving those three filters and cross-box disjointness. The four splits leave 0, 0, 147 and 5 profiles respectively. For each of the latter 152, already a page made from only the cycle edges and spokes has a Kuratowski subdivision. The replay checks containment and recognises each suppressed subdivision independently of the planarity oracle that proposes it. No support edges, proper-pentagon cases, uncoloured exterior assumptions, or solver time limits enter this exclusion.

Replay: `python verify.py` with NetworkX installed.
