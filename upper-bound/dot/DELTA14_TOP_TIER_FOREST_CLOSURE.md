# New arbitrary-order Δ14 closure: K4-free H, acyclic top-degree tier

30 Dec 2026 ~12:57 UTC. Conditional on owner BK9 only; no no-low-K8. Extends the Δ13 theorem beyond fixed maximum degree13 for the first time on this cycle. High graph can have arbitrary order/chromatic number, subject to K4-free and condition on maximum-degree tier. This is a restricted arbitrary-order result, not whole Earth–Moon problem.

## 1. Optimize an additional actual degree tie-break

Let G arbitrary, H=vertices of original degree>=13, H K4-free. Choose proper induced 3-colorable S with uniform high positive weight M>2 and ordinary weight1, globally maximize selected weight, then minimize e(G[S]), then MAXIMIZE sum of original degrees of selected vertices. First two criteria as SATURATED_SEED_CLIQUE_ORBIT. Every residual vertex sees each seed class; any residual high has at least FOUR selected neighbors at every optimum of first two criteria: exactly3 would force all-high K4 orbit. This remains true in all tertiary-optimal states.

Suppose an unselected high v loses exactly FOUR neighbors. Its three label multiplicities (2,1,1); there are two singleton blockers u. Each singleton blocker must be original high by weight exchange, hence equal weight. From near-saturation lemma, swapping v with either such u:
- preserves maximal selected weight;
- Δe(S)=3−m>=0, where m is number of u's selected neighbors in other two labels;
- new residual u high must lose >=4, that is m+1>=4; hence m=3 exactly and Δe=0.
Thus swap preserves first two optima and remains a 4-loss vacancy. Tertiary optimum implies d_G(u)>=d_G(v), since otherwise replacing u by v would increase selected original degree sum.

In particular if v has maximum original degree D, both singleton blockers have same original degree D. They are valid swaps preserving ALL THREE optima. Its complete 4-loss orbit O contains only degree-D vertices, and every vertex of O when vacant has two distinct singleton blockers, both movable and thus within O. O is connected with MINIMUM internal degree>=2. Hence the top-degree induced graph G[D] contains a cycle if such a top-tier near-saturated vacancy exists.

This holds for arbitrary D>=13, arbitrary size, still only using H K4-free for uniform minimum four-loss. No assertion of high graph max degree beyond D.

## 2. Consequence at Δ14

Suppose G biplanar Δ<=14, H=degree>=13 graph K4-free, and degree14-induced graph is a FOREST. If Δ<=13 previous theorem suffices. Otherwise by §1, no surviving original degree14 vertex can lose exactly4; all lose >=5. Every original degree13 survivor loses >=4; every low loses >=3. Thus all residual degrees<=9, no K9, BK9 gives8 plus three selected labels. **11 colors for arbitrarily large graphs in this family**, even if H has χ>3 and there are arbitrarily many degree14 vertices.

More generally if D-tier forest and D>14, chosen residual maxdegree <=max(9,D−5) (all lower highs lose>=4); still does not automatically reach9 for D>=15. This is exact elimination of two successive top degree-loss cases with no arbitrary graph-order bound.

## 3. Extend top tier forest to disjoint even cycles and paths

We can also allow G[D] maximumdegree<=2 and bipartite (disjoint paths/even cycles). If 4-loss top vacancy exists, its orbit O above has min internal degree2 and maxdegree2, so connected cycle, necessarily even. Each x has 4 selected neighbors when vacant, of which exactly its two O neighbors selected within orbit. Thus exactly two fixed exterior selected neighbors, both in the double label (if either singleton it would belong O by same-degree minimum-loss swap; singleton of lower degree also impossible tertiary). They have fixed common label c(x), so available list on the cycle is [3]−{c(x)} size2. All O colorings relative to fixed exterior preserve selected color feasibility. An even cycle is 2-choosable for arbitrary such lists (degree-choosability or elementary path coloring), hence can insert all O into seed S, increasing weight, contradiction. No 4-loss top vacancy.

Thus **Δ14 and H K4-free, degree14-induced graph a bipartite pseudoforest** suffices: every connected component is a tree or has just one cycle, necessarily even, with arbitrary tree attachments. Indeed any finite connected induced subgraph of such a component with min degree≥2 is exactly its unique even cycle (non-cycle vertices in a tree branch would give a leaf), so the same proof applies. This includes Δ<=2 and no odd cycle and arbitrary forests. No bound on tree branching or number of components. More generally one needs to exclude induced connected min-degree2 graphs admitting the near-orbit lists. The proof of the even-cycle case uses fixed exterior colors: only singleton swaps considered, every movable top vertex originally selected except initial v, all external selected membership and labels fixed. No claim arbitrary bipartite subcubic top graph has same property (2-list critical subgraphs may exist).

## 4. Actual anchor restriction on bipartite top tier

Even if G[D] is an arbitrary bipartite graph, the near orbit O is bipartite. Its lists are [3] for b=0 or [3] minus one fixed label for b=1,2. If at most two distinct forbidden labels occur across O, all lists share a common allowed label c. Color one bipartition side entirely c, the other side individually with any alternative label (lists size>=2). Gives L-coloring contradiction. Hence any bad top-degree survivor in a bipartite D-tier must have an orbit with actual fixed double anchors in ALL THREE colors. This does NOT follow merely from bipartiteness that anchors can be recolored; their exterior edges are fixed. Useful stronger occurrence restriction at arbitrary graph order.

## 5. Odd-cycle top pseudoforest: exact anchor lock

If G[D] is a pseudoforest but its unique cycle is odd, the same reasoning forces the entire near orbit to be that cycle, all vertices with exactly two fixed exterior selected blockers of one common label PER vertex. Ordinary degree-choosability says an odd cycle with degree-sized 2-lists is uncolorable only if all lists identical. Thus all exterior blocker pairs on all cycle members carry the SAME label globally. Each pair contains at least one original high by exchange (M>2). This is a strong actual restriction even with arbitrary surrounding high graph. Moreover remove O from the selected graph and consider connected components of S−O. If the two blockers of each x lie in a single such component, but at least two different components supply the pairs, independently permute labels of one supplying component. This preserves proper exterior coloring, changes some but not all forbidden labels, still gives size2 lists on entire odd cycle, now colorable. Insert all O for weight gain. Therefore that regime cannot obstruct: either some pair spans different exterior selected components, or ALL blocker pairs lie within one exterior component. This is a precise lock, not a proof for all odd cycles; split pairs may reduce lists to size1 if permuted inconsistently. Still arbitrary-size.

## Next

This is a true all-order advancement from K4-free Δ13, but still imposes structure on H and top degree. For top tier with cycles and branches, near-saturated orbit d2..4 with list2/3 must be analyzed; an even cycle is not the only possible obstruction. For D>=15, loss5 has multiplicities (3,1,1) or (2,2,1); singleton swap may lower loss to4 and strictly increase e(S), so equality chain does not automatically extend. Need new potential or direct list repair. Universal bound remains12.
