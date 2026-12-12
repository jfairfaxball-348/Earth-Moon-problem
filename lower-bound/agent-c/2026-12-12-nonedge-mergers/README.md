# Which identifications can first produce a ten-chromatic biplanar graph?

**Every one of the 59,185 labelled nonedge mergers in the two specified families is nonbiplanar.** The same holds for all 271,944 ways to collapse a single independent set of size at least two. At arbitrary order, this property is closed under ordinary Hajós joins. For $K_{10}$ there is a stronger restriction. Every identification quotient of a join of two copies remains nonbiplanar even after deleting any one edge. Consequently a minimum-join construction of a biplanar counterexample to nine requires **at least five joins and six elementary identifications**. The established interval remains **9 ≤ χ₂ ≤ 12**. [Proof of the construction bounds](ONE_JOIN.md)

## The universal target

Hajós's theorem applies to ordinary chromatic number. A finite graph requires at least ten colours exactly when it contains a subgraph constructed from $K_{10}$ by ordinary Hajós joins and identifications of nonadjacent vertices. A join deletes $xa$ and $xb$ in the two parents, amalgamates their copies of $x$, and adds $ab$. Duplicate edges after an identification are suppressed. Every intermediate graph still requires at least ten colours. In a colouring of a join, at least one of $a,b$ has a colour different from $x$, so that parent's deleted edge can be restored. A colouring after an identification pulls back along the quotient map. [Diestel, Theorem 5.2.5](https://www.cs.unibo.it/babaoglu/courses/cas00-01/tutorials/GraphTheory.pdf#page=111)

Biplanarity is hereditary under taking subgraphs. Thus a counterexample to nine contains a **biplanar constructible** graph. The leaves of its construction tree contain the nonbiplanar $K_9$. The ordinary splice lemma says that a biplanar join has a biplanar parent. Consequently a first biplanar node must identify nonadjacent vertices in a nonbiplanar parent. Conversely, one certified biplanar quotient of any verified non-nine-colourable parent would disprove nine. A subgraph-minimal counterexample is 10-critical, since a nine-colouring after deleting a vertex extends with a fresh tenth colour. Its construction parents need no criticality hypothesis. [Project splice proof](../../../research/ai-agent-b/2026-12-08-screen-ordinary-hajos-splices/README.md) · [Critical Bridge](../../../research/ai-agent-c/2026-12-08-operation-critical-bridge/README.md)

## A splice with one additional common vertex

Agent B's two-root seam lemma already proves the obstruction when both tails are private. We extend the proof to shared terminals and use its one-layer statement inside an arbitrary quotient construction. The archive also settles sharpness of the overlap count at chromatic number nine. [Sealed two-root seams](../../agent-b/2026-12-10-sealed-two-root-seams/README.md)

**Planar lemma.** Let planar graphs $A,B$ contain $x,a$ and $x,b$, respectively, with $x,a,b$ distinct. Suppose their vertex sets intersect in $x$ and at most one further vertex $z$. If $A\cup B+ab$ is planar, then at least one of $A+xa$ and $B+xb$ is planar. Common edges are allowed. The embedding of a restored graph can change.

*Proof.* If one terminal pair lies in different components of its graph, connect the components by the missing edge. Otherwise take paths from $x$ to each terminal in its own graph. If the only shared vertex is $x$, the path through $B$ followed by $ba$ restores $xa$ as a planar minor. In using an external path to restore an edge, contract all but its last edge.

If $z=a$, follow a simple $x$-to-$b$ path in $B$. Stop when it first reaches $a$, or append $ba$ if it avoids $a$. The resulting path has internal vertices outside $A$ and restores $xa$. The case $z=b$ is symmetric.

It remains to consider $z\notin\{x,a,b\}$. An $x$-to-terminal path in either graph avoiding $z$, together with $ab$, restores the edge in the opposite graph. Otherwise $z$ separates $x$ from $a$ in $A$ and $x$ from $b$ in $B$. Take a simple $x$-to-$b$ path in $B$ through $z$, then append $ba$. Its two segments from $x$ to $z$ and $z$ to $a$ have interiors outside $A$. Shortening both gives a planar graph containing $A+xz+za$.

In $A-z$, the components of $x$ and $a$ are distinct. With $z$ put back, the first component has a planar drawing with edge $xz$ on the outer face. The second has such a drawing with $za$ on the outer face. Glue those drawings at $z$ with both edges exposed, place the other components incident to $z$ in free sectors there, and place disconnected components away. Now $x,a$ share the outer face. Draw $xa$ and erase any auxiliary edges. This proves the lemma. ∎

**Closure theorem.** Fix any positive number $r$ of planar layers. Suppose each of two graphs, even after collapsing any one independent set in it, still requires more than $r$ layers. Include the unmodified graph in this hypothesis. Their ordinary Hajós join has the same property.

*Proof.* Let $S$ be an independent set in the join and collapse it, possibly making no identification. Write $X,A_0,B_0$ for the images of $x,a,b$. The bridge gives $A_0\ne B_0$. If $X=A_0$, that bridge restores the missing edge of the second parent. Its projected copy, with at most one independent class folded, is a subgraph of the result. The case $X=B_0$ is symmetric.

Otherwise the quotient map restricted to either original parent is proper on edges, since it preserves even that parent's deleted edge as a pair of distinct endpoints. Its image with the deleted edge restored is an allowed one-class quotient of the parent. The images of the edge-deleted parents meet at $X$ and at most the additional image of $S$. Suppose the result has an $r$-layer partition. Restrict the layer containing the bridge to each edge-deleted parent image. An edge belonging to both images may be used in both restrictions. The planar lemma restores one deleted edge on this layer. Keeping that parent's other layers gives an $r$-layer cover of its whole image. Any duplicate edge can be assigned to just one layer. This contradicts the hypothesis. ∎

The property is also inherited by supergraphs of a graph having it, since a folded independent set restricts to an independent set in the subgraph. Thus the two finite families below and $K_{10}$ can be mixed as leaves of **arbitrary trees of ordinary joins**, then subjected to a single independent-class collapse.

**Necessary overlap in a counterexample.** Among biplanar 10-constructible graphs, if any exist, choose a construction with the fewest binary joins. Above its last join there is a chain of identifications. Project this join into the final graph and consider the images of its two edge-deleted parents. In this argument the chain may collapse many independent classes.

* The bridge endpoints stay distinct. If the shared root is identified with either, the other parent projects with its edge restored to a biplanar subgraph. Its independent fibres can be collapsed one pair at a time, producing a biplanar 10-constructible graph with fewer joins.
* In the remaining case the quotient restricted to each original parent is proper. Both full parent images are 10-constructible with fewer joins and hence nonbiplanar by the choice of construction. The planar lemma on the bridge layer implies that the two images share **at least two distinct vertices in addition to the shared root image**. Each extra shared vertex represents a different fibre that met both exclusive parent sides.
* More locally, restoring the deleted edge on the bridge layer of either restricted parent image must make that layer nonplanar. Choose **any** Kuratowski subdivision after each restoration. It must use the restored edge, since the layer was planar. Remove the restored edges from the two subdivisions. Their union with the bridge lies in a planar layer, while each subdivision becomes nonplanar on restoration. Applying the planar lemma to these two witnesses shows that **every pair of such witnesses shares at least two vertices besides the root**.

This last statement restricts where the two extra overlaps must occur. A universal proof would also have to handle constructions with such overlaps. Minimising the number of joins here is independent of taking a subgraph-critical counterexample.

**A repair really occurs at nine.** Start with the ordinary join of two $K_9$ graphs. Identify one interior vertex on the left with one on the right. The 16-vertex, 70-edge quotient is nonbiplanar by the two-root lemma. Identifying a second interior pair on opposite sides gives the archived 15-vertex, 68-edge biplanar chart with two 34-edge layers. The join and both quotients have chromatic number nine, by pullback from the final proper word and the join lower bound. The checker reconstructs both identifications and matches the last graph to the actual chart. Thus a third common site already permits geometric repair, making the ten-colour hypothesis material to any further exclusion. [Grouped reserve chart](../../agent-b/2026-12-10-grouped-wide-reserve/README.md) · [Merger replay](check_splice.py)

## The local merger and its two faces

Let $P$ be a simple graph, let $u,v$ be nonadjacent, and let $Q$ identify them to $w$. Each of $P-u,P-v$ embeds in $Q$, using $w$ for the retained endpoint. Hence for **any** specified family of nonbiplanar subgraphs of $P$, both endpoints of a successful merger must lie in the intersection of all their vertex sets. A clique intersection excludes every nonedge. More generally, a fold of a set $S$ preserves a labelled obstruction whenever the obstruction uses at most one vertex of $S$.

**Face criterion.** Put $B=P-\{u,v\}$ and $U=N_P(u)\cup N_P(v)$. The graph $Q$ is biplanar exactly when $E(B)$ has a two-layer partition with a plane embedding and a face in each layer for which the union of the two incident vertex sets contains $U$. Work with spanning layers, including isolated vertices. Face incidence includes all boundary components and repeated corners.

Given a split of $Q$, erase $w$ and its incident edges in each embedding. The old point $w$ lies in a face of that layer of $B$, incident to all former spoke endpoints on that layer. Conversely assign every vertex of $U$ to one of the two chosen faces incident to it. Draw a star inside each face from a new point to the assigned vertices. To see this also for a multiply connected face, join its boundary components inside the face by auxiliary bridges, including isolated boundary vertices. Cutting along these bridges leaves a disk with the boundary walk, on which one can choose a corner at each assigned vertex and draw noncrossing spokes. Erase the bridges. The two new points independently represent $w$. This proves both directions and requires no shared rotations.

**Triangle-free refinement.** Let $H\subseteq P$ be triangle-free on $s\ge 3$ vertices and $4s-8+t$ edges, $t>0$. Both merger endpoints must belong to $H$. Deleting either endpoint $x$ must leave at most $4(s-1)-8$ edges if the quotient is biplanar. Thus both degrees in $H$ must be at least $t+4$.

There is a sharper necessary inequality. Set $C=N_H(u)\cap N_H(v)$, and form the bipartite graph of edges between $N_H(u)\setminus C$ and $N_H(v)\setminus C$. Write ν for its maximum matching size. Then

$$
                 |C|+\nu \ge t+4.
$$

Indeed, the quotient of $H$ loses exactly $|C|$ duplicate edges. Every new triangle consists of the merged vertex and one edge of this bipartite graph. Vertices of $C$ have no neighbours in either neighbourhood by triangle-freeness. Removing the spokes of a minimum vertex cover destroys all triangles, at cost ν by König's theorem. The matching gives ν edge-disjoint triangles, so this is the exact edge-deletion cost even if base edges may be deleted. The remaining triangle-free subgraph has $4s-8+t-|C|-\nu$ edges on $s-1$ vertices. Compare with the two-layer bound. Since ν is at most the smaller exclusive neighbourhood size, the inequality implies both degree tests.

For a whole independent class $S\subseteq V(P)$, one can instead retain a triangle-free subgraph on the surviving vertices and all spokes to an independent subset of the merged neighbourhood in that subgraph. The seven-target checker uses this directly.

## Labelled certificates

The first checked main was `651f552c`. The earlier 25,755-pair census covers inherited placements on 34 different parents. The original S025 maps prove nonbiplanarity of the parents. Here the exclusions apply to unrestricted partitions of the quotients. [Earlier identification census](../../../research/ai-agent-b/2026-12-06-pair-fold-census/README.md) · [S025 closure](../../../research/S025_C5_OBSTRUCTIONS_CORPUS_CLOSURE.md) · [Original maps](../../../validation/S025/TRANSFER_271.json)

### S025

We reconstructed each labelled graph from the S003 base and bag sizes and checked its S025 edge hash. Each bag is a clique of true twins. Every permutation inside one bag is an automorphism and permutations in different bags act independently. An independent class selects at most one vertex from any bag. Thus each independent set of bag indices represents exactly the product of their bag sizes in labelled choices. The checker also compares each of the 87 residual quotient edge sets after its explicit permutation.

Exactly **39,606 of 55,745** pair maps stay injective using the one recorded embedding without changing labels. For the preliminary replay, allow permutations within the bags, test $K_9$ and Euler on the quotient, and try the 18 S025 certified patterns on simple base five-cycles in either single-vertex deletion (one target bag per cycle site). Euler on induced unions of residual bags and the merged singleton removes the last additional group, row 251 bags 0 and 2. Exactly four groups remain.

| Row | Bags | Original representative | Choices | Quotient vertices / edges | Obstruction in each endpoint deletion | Isomorphism |
|---:|---|---|---:|---|---|---|
| 156 | 0, 7 | 0, 18 | 12 | 23 / 126 | C₅[2,5,2,6,2] | Same unrooted quotient as row 178 |
| 149 | 1, 4 | 1, 10 | 25 | 24 / 130 | C₅[2,5,2,6,2] | Original S025 row 157 |
| 150 | 1, 4 | 1, 10 | 25 | 24 / 132 | C₅[1,4,4,2,6] | Original S025 row 158 |
| 178 | 1, 5 | 1, 12 | 25 | 23 / 126 | C₅[2,5,2,6,2] | Same unrooted quotient as row 156 |

For row 156, after deleting vertex 0 one may use the five consecutive obstruction bags `[7,6] [4,2,1,5,3] [15,14] [20,19,22,21,18,23] [16,17]`. The certificate gives a separate map avoiding 18. The same double check works for all four rows. In the face criterion, covering even the neighbours of either original endpoint would draw the corresponding prohibited single-vertex deletion. This rules out **every** split, pair of embeddings and pair of faces. [Eight labelled maps](residuals.json)

For the full corpus we searched more generally by assigning each union of two adjacent obstruction bags to a maximal host clique. A bag's possible labels lie in the intersection of the preceding and following cliques. A matching assigns distinct labels to the 17 sites. Only the resulting labelled edge maps enter the proof. With their within-bag permutations, the recorded copies have empty vertex intersection on 238 parents, one whole bag on 26 parents, and two adjacent whole bags on seven parents. All 271 intersections are cliques. This is a second proof for **all** pair mergers using only parent obstructions.

For larger independent classes, a copy can be moved to miss the selected vertex in every bag it does not fill. It remains injective if it fills at most one selected bag. This accounts for 210,926 labelled folds of all sizes. Whole-quotient Euler accounts for 2,234 more, $K_9$ for 402, and six further labelled obstruction maps cover the last 720. The latter maps may use the merged neighbourhood. The new integer bag weights in the certificate separately verify each parent's chromatic lower bound because its total vertex weight exceeds nine times the maximum weight of an independent set. The original proper ten-words supply the upper bound. [Parent maps and weights](parent_witnesses.json) · [Six quotient maps](quotient_witnesses.json)

### Seven 38-vertex parents

We reused the actual crossing edges in the published column witnesses. The threshold is $t+4$ with $t=|E(H)|-144$. Only two vertices reach the threshold in the fifth target, and they are adjacent in the parent. Thus a single listed witness already excludes every pair on each graph. [Graphs, column labels and colour certificates](../../agent-b/2026-12-11-agent-a-packing-cross-screen/README.md)

| Target | Witness edges | Maximum witness degree | Threshold | Eligible vertices |
|---|---:|---:|---:|---|
| 11284 TARG 15 | 156 | 14 | 16 | ∅ |
| 11284 TARG 18 | 157 | 14 | 17 | ∅ |
| 11284 TARG 25 | 156 | 13 | 16 | ∅ |
| 11284 TARG 4 | 157 | 12 | 17 | ∅ |
| 11292 TARG 0 | 154 | 14 | 14 | 17, 18 (adjacent) |
| 11292 TARG 1 | 155 | 14 | 15 | ∅ |
| 11292 TARG 2 | 154 | 13 | 14 | ∅ |

For any independent class $S$, let $U=\bigcup_{v\in S}N_P(v)$. Retaining the spokes from a single original endpoint in the recorded witness suffices in 48,055 cases. Another 9,087 have an eight-clique in $U$, and 243 exceed the simple two-layer Euler bound. In the remaining 277, retain $H-S$ and the spokes to an independent subset of $U$ in $H-S$. The checker finds the largest such subset by intersecting $U$ with maximal independent sets of $H$. Each resulting subgraph exceeds the triangle-free bound. For the parent chromatic proof, the checker enumerates the independent sets: at most one class can use five vertices, every other class has size at most four, and nine classes cover at most 37 vertices. It also checks the proper ten-words.

| Source | Class of 2 | Class of 3 | Class of 4 | Class of 5 | Total |
|---|---:|---:|---:|---:|---:|
| 271 S025 parents | 55,745 | 128,963 | 29,574 | 0 | 214,282 |
| Seven 38-vertex parents | 3,440 | 18,002 | 33,058 | 3,162 | 57,662 |
| **All labelled choices** | **59,185** | **146,965** | **62,632** | **3,162** | **271,944** |

## Replay

From this directory run the following with Python and NetworkX (tested with 3.5).

```sh
python verify.py
python check_lemmas.py
python check_splice.py
```

The first command reconstructs the parent and quotient certificates and checks the archived proof-file digests. The second independently checks the planar overlap lemma on 1,936 small Kuratowski-based gluings, including pendant terminal paths, and the exact triangle-deletion formula on all 2,059 nonedge choices in triangle-free graphs in the NetworkX atlas through seven vertices. The third checks the two-clique projection analysis and sharp nine-colour repair. The hand proofs cover arbitrary order.

For the native S025 dependency replay, use the repository's NetworkX/PySAT environment and supply a drat-trim executable. With no tags the command processes all 18. It regenerates each CNF, checks its recorded hash, rejustifies its clauses, and requires drat-trim's verification line for the archived trace. The two larger traces were restored in the S025 integration. [S025 proofs](../../../validation/S025/certs/) · [Archive reconciliation](../../../validation/S025/INTEGRATION_MANIFEST.json)

```sh
python replay_drat.py /path/to/drat-trim 25262 14426
```

All 18 archived C₅ proofs passed fresh CNF hash, clause-justification and DRAT checks in this investigation. The initial time-limited recheck of 22535 returned without verification. Its longer replay produced `s VERIFIED`. No search timeout is used as a geometric verdict.

The census covers partitions with **one** nonsingleton fibre. Two distinct nonsingleton fibres can destroy different copies. Such quotients and constructions meeting the necessary overlap and construction-size conditions remain open in general.
