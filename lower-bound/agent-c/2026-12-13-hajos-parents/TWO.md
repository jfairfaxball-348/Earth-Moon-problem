# Two joins and one deleted edge

This is the intermediate bound. [The three-join theorem](README.md) uses it and strengthens both counts.

Local research calculation, 13 December 2026. The starting point is the [one-join theorem](../../../lower-bound/agent-c/2026-12-12-nonedge-mergers/ONE_JOIN.md). Count binary joins in the expanded construction tree. Nonedge identifications are elementary pair operations and may occur anywhere.

**Result.** Let $H$ be constructed from $K_{10}$ with at most two ordinary Hajós joins and any number of nonedge identifications. For every edge $e$, $H-e$ is nonbiplanar. Consequently any biplanar 10-constructible graph requires at least seven binary joins. A construction minimising joins among biplanar 10-constructible graphs requires at least ten pair identifications.

The proof of the two-join case is computer-assisted. The two final DRAT proofs establish the two labelled SAT refutations. The reduction to their inputs is given below. No assumption of criticality is made on parents.

## Reduction at a join

After the last join, all further identifications give a map into the final graph with independent fibres. Write $r$ for the image of the common root, $a,s$ for the images of the tails and $as$ for the bridge. The tails are distinct. If $r$ coincides with a tail, the opposite projected parent occurs with its cut edge restored by the bridge. Otherwise the projections are proper on both full parents, since the only extra edge of each full parent is its deleted edge and its endpoints have distinct images. Each projected full parent can be constructed with the same number of joins as that parent. Collapse each induced fibre by pairs.

Suppose $H-e$ is biplanar, and suppose that each projected full parent stays nonbiplanar after deleting any one edge. The root-collapse case is then impossible. Call the two projected full parents $A,C$. Both $A-ra$ and $C-rs$ must contain $e$, or one is a nonbiplanar subgraph of $H-e$. Neither $ra$ nor $rs$ can be present in $H$, or a whole projected parent minus $e$ would remain. Hence $H-e$ consists of $A-\{ra,e\}$ and $C-\{rs,e\}$ together with the bridge $as$ if it differs from $e$.

Both pieces become nonbiplanar upon restoring $e$. For any two such pieces, their vertex sets meet in at least four sites including the ends of $e$. Indeed, if they meet only in the two ends and possibly one more vertex, the one-hinge lemma applied to either page of a partition permits restoring $e$ on that page in at least one piece. This also works after restricting either piece to a smaller subgraph still nonbiplanar on restoration. [One-hinge lemma](../../../lower-bound/agent-b/2026-12-10-one-hinge-parity-seams/README.md)

## Three leaves

Zero joins gives $K_{10}$, and one join is the theorem linked above. With two joins one child of the last join uses one join and the other is $K_{10}$. Thus the hypotheses of the reduction apply. Use $C=K_{10}$, since the projection is injective on this clique. Write $e=pq$. The four sites $r,s,p,q$ are distinct, since two incident deletions in $C$ would leave a $K_9$. The left tail $a$ is absent from $C$ because $ra$ is absent in $H$. The bridge therefore survives. In $C$ with $r$ dropped the missing pair $pq$ still restores a $K_9$. The four-site lower bound for intersection now applies after dropping $r$ from this side. The full sides have **at least five sites in common**.

If $A$ contains a $K_{10}$, that clique must contain both deleted edges or it leaves a $K_9$. Use that clique and $C$ as the two parents of a one-join graph with marks $ra,rs$. The two images are injective on their own sides and the bridge is a proper edge, so all their actual shared labels can be recovered by legal identifications. Deleting $e$ leaves a subgraph of $H-e$ excluded by the one-join theorem.

The remaining images $A$ have the following exact form. In the first join use root 0 and tails 1 and 2. On each side the only possible internal identification is root with its tail, which would restore the opposite clique. Identifying a tail with an opposite interior site also restores a clique. The tails are adjacent. Thus any common sites besides 0 come from a matching of interior sites. Let $t$ be its size. Size eight gives a $K_{10}$ on the common interiors and the two tails. For $0\le t\le7$, the two eight-site interior cliques intersect in $t$ sites. Include all their edges to their own tail and to 0, and the edge between 1 and 2. This describes the projected full first child even if some identifications occurred after the second join.

## Enumeration and certificates

Fix $A$, mark an oriented edge $ra$ and another edge $pq$ disjoint from it, and put $B=A-\{ra,pq\}$. The previous reductions require all four labels to be in $A$. The program takes one representative per ordered list of membership cells of the marks. The cells are the three singletons 0, 1, 2, the common interiors and the two private interior sets. Permutations within each cell are automorphisms, and the marks are distinct. Every remaining choice is covered.

Discard $B$ containing a $K_9$. A second test selects nine sites on each side of the first join retaining the root and its own tail. If each set spans its nine-clique except the root–tail edge, the bridge between 1 and 2 is present, and the sets intersect in at most two sites, the [two-root splice lemma](../../../lower-bound/agent-c/2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) restores one of the forbidden nine-cliques. A third test uses the [split-terminal lemma](../../../lower-bound/agent-b/2026-12-10-split-terminal-square/README.md). For a nonedge choose eight of its common neighbours inducing exactly 27 edges. Together they span a ten-clique minus two disjoint edges. A connected component of the remaining common neighbours touching both endpoints of the other gap certifies nonbiplanarity.

The 74,808 labelled mark choices give 1,577 representatives. The three tests discard 1,318, 24 and 143 respectively, leaving 92.

For each survivor form $C$ with its marked $r,p,q$. The tail $s$ is new or occupies a remaining site of $A$ nonadjacent to $r$ and distinct from $a$. The other six interiors use a subset of unused old sites excluding $a$ and enough fresh labels to complete the ten. Enumerate counts from each cell after removing all marks, since permutations on the unused members remain automorphisms. Retain cases with at least five shared sites. Take the actual union with $C-\{rs,pq\}$ and add the bridge $as$.

Of 23,617 attachments, 23,535 exceed the two-layer Euler bound, 56 further cases contain $K_9$ and 20 further cases fail the split-terminal test. The six remaining graphs yield two isomorphism types with multiplicities four and two. A second local calculation enumerated the actual old-site subsets instead of taking one per cell count. Among the 516 attachments passing the Euler and overlap bounds in that calculation, 252 failed each of the clique and split-terminal tests, leaving the same two types with multiplicities ten and two.

Both residuals have vertex set 0 through 16. On 0 through 9 use the complete graph minus $(0,4)$ and $(1,5)$. On $\{0,1,2,3,10,11,12,13,14,15,16\}$ use the complete graph minus $(0,10),(1,11),(12,13)$ and one further edge. That edge is $(1,10)$ for case 0 and $(10,11)$ for case 1. Add $(4,10),(5,11)$.

## Necessary formula for either residual

Each graph has exactly $90=6(17)-12$ edges. Both planar layers would be simple spanning triangulations. Give one Boolean to each edge for its layer and use symmetry only to fix $(4,10)$ to the positive layer.

* Each vertex has degree at least three on each layer. For each pair of incident edges require at least one edge of each sign among the remaining incident edges.
* For each nonedge $pq$ and every common seven-clique, the two ends must be disconnected in each layer after dropping the clique. Otherwise a private path contracts on its page to restore the edge on a nine-clique. Encode disconnection by two opposite endpoint bits and equal bits along every retained edge on that layer, with fresh bits for each clique and each layer.
* Each graph triangle has a possible-face bit. Selecting it requires all three edges on one layer. Every edge must have exactly two selected incident triangles, as the two incident faces of a sphere triangulation of this order are distinct. Omitting any one possible face must leave at least one selected, and no triple can all be selected.

All constraints are necessary. A refutation suffices without proving the converse. The regenerated formulas have 546 variables and 10,516 clauses for case 0, and 547 variables and 10,592 clauses for case 1. Both archived traces returned **s VERIFIED** from drat-trim. This completes the two-join proof.

## Consequences for the next case

In a construction minimising binary joins over all biplanar 10-constructible graphs, a collapse of the final root onto a tail would restore the opposite full parent with fewer joins. Thus both projected edge-deleted parents are biplanar. Each needs at least three joins by the result above. The entire tree needs at least $3+3+1=7$ joins.

There is also a counting improvement. Suppose a constructible graph with a biplanar single-edge deletion could use at most three pair identifications. Choose such a construction minimising the number of joins. Each projected full parent uses fewer joins and at most three pair identifications, since each identification above the join can reduce the size of a given parent's image by at most one. Thus each projected parent resists every one-edge deletion. The reduction at a join forces at least four shared vertices. The two sides started with just the root in common, so at least three identification steps occur after this join. This uses the entire allowance, leaving a pure join tree followed by at most three identifications.

Every nontrivial pure join tree contains two vertex-disjoint $K_9$ subgraphs. At the last join take one from each side avoiding the common root. This is inductive, since a leaf can avoid any specified vertex, and two disjoint cliques also allow one to avoid any specified vertex. Their images are still nine-cliques meeting in at most three sites. A successful deletion would have to remove the same edge from both, contradicting the one-hinge lemma. This proves that any construction admitting a biplanar one-edge deletion uses at least four pair identifications.

Return to the minimum-join biplanar target. For each child its projected full graph can be built using the identifications inside it plus those above the last join that reduce its own vertex count. If the two children's vertex counts fall by $d_1,d_2$ after the join, and the final intersection has size $h$, the number of post-join identifications is $d_1+d_2+h-1$ by counting the union. The two projected full parents each require at least four identifications, and $h\ge3$ by the two-root lemma. Hence the entire construction uses at least $4+4+2=10$ identifications.

Next consider a parent with **three** joins and biplanar one-edge deletion. Its two child join counts are 1 and 1, or 0 and 2. In the balanced case both projected parents can use the $A$ classification above, since a $K_{10}$ subgraph in either would reduce the problem to at most two joins. Allow incident marked edges in this case. Disjointness followed from the literal clique on the other side in the preceding calculation. A proof for both shapes would raise the lower bound on binary joins to nine.

## Replay

From the repository root with Python 3.12, NetworkX 3.5 and the local drat-trim executable run

~~~powershell
python lower-bound/agent-c/2026-12-13-hajos-parents/two.py artifacts/tmp/earth-moon-offline/drat-trim.exe
~~~

The archive replay uses no SAT solver. Optional regeneration with the --generate flag needs PySAT and replaces a local trace only after checking it. The two new exclusions concern edge-deleted construction parents. The ordinary Earth–Moon value remains open.
