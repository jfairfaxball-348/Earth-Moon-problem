# How ten-vertex frames can meet

A **frame** means ten vertices with all edges except two disjoint pairs. Call the missing pairs gaps. In a biplanar graph any such copy is induced, since filling either gap gives a nine-clique. The same is true of a copy of $K_9$ minus one edge.

**Theorem (all orders, computer-assisted).** Form an auxiliary graph whose vertices are the missing pairs of a biplanar graph. For every frame join its two gaps in the auxiliary graph.

* No two frames give the same auxiliary edge.
* Every nontrivial component is a star with one, two or three edges. All gaps of a single star are vertex-disjoint as pairs in the original graph.
* The union in each case is induced and determined up to isomorphism. For two edges it is $K_{11}$ minus a four-vertex path and a disjoint edge. For three it has twelve vertices and 59 edges, with missing pairs
  $$
  01,\quad 28,\quad 3\,10,\quad 8\,10,\quad 8\,11,\quad 9\,10,\quad 9\,11 .
  $$
  Here $3\,10$ denotes the pair of labels 3 and 10, and similarly throughout. The centre is $01$ and the leaves are $28,3\,10,9\,11$.
* All three sizes occur. Every missing pair in each of these induced unions is **sealed** by that union, meaning that adding just this pair makes it nonbiplanar.

Thus an arbitrary chain of ten-vertex frames cannot propagate pair constraints through distinct intermediate gaps. In a nine-colouring of one frame at least one of its gaps must be monochromatic. Within each component all these demands can be met at once by equating the centre pair, without any conflict on those ten-site sets. This last observation concerns the gap demands alone. It gives no extension to the rest of the graph.

## Two frames on one gap

Write the common gap as $01$, and the other two gaps as $f,h$. Let $k$ be the size of the intersection. Dropping either tip of $f$ leaves $K_9-01$. By the [four-site theorem](../2026-12-13-hajos-parents/FRAME.md) this smaller support still meets the opposite frame in at least five sites. Thus $k\ge5$, and for $k=5$ neither gap $f,h$ can have a shared tip.

If both tips of $f$ are shared, the other frame must also omit $f$, so $h=f$. Otherwise each gap contains at most one shared tip. Up to interchanging frames the possibilities are exhaustive.

| Kind | Shared tips of $f,h$ | Representative |
|---|---|---|
| 0 | zero, zero | $(k,k+1),(10,11)$ |
| 1 | one, zero | $(2,k),(10,11)$ |
| 2 | one each, the same | $(2,k),(2,10)$ |
| 3 | one each, different | $(2,k),(3,10)$ |
| 4 | both | $(2,3),(2,3)$ |

Use the first ten labels for one frame and $0,\ldots,k-1,10,\ldots,19-k$ for the other. At $k=9$ the first two rows cannot occur. The union has $20-k$ vertices and $87-\binom{k}{2}+\mathbf1_{f=h}$ edges before any optional cross-edges. The Euler bound excludes kind 4 at $k=6,7$. At $k=9$ kind 2 contains [a seven-clique joined to an independent triple](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md). Kind 4 is [the complete eleven-vertex graph minus three disjoint pairs](../../agent-b/2026-12-12-sparse-aligned-demand/README.md). Both are independently checked obstructions.

For $5\le k\le8$ the 13 remaining negative cases have total Euler deficit zero or one. [frames.py](frames.py) regenerates the necessary [cut and face clauses](../2026-12-13-hajos-parents/README.md#necessary-formulas) and verifies the archived DRAT proofs. Only **kind 3 at $k=8,9$** survives. The script verifies a literal red edge list for the twelve-site union, uses its complement **within the graph** for blue, and checks the two rotation systems. Their sizes are 29 and 30. The eleven-site union occurs after dropping vertex 10, with 25 and 26 edges.

In the eleven-site union the only optional cross-edge would leave exactly three disjoint gaps, hence is forbidden. In the twelve-site union interchanging the wings leaves three possible types of cross-edge. The representative $9\,11$ creates a nine-clique. The other two have deficit zero after addition and separate DRAT proofs. All remaining missing pairs are gaps of the original frames. This proves the assertion about sealed pairs.

## All continuations

Directly inspecting the ten-subsets of the twelve-site union gives exactly the three frames specified above. No additional frame meeting any one of them in a gap can introduce a fresh vertex. Indeed at most two vertices can be fresh by the pair result. One costs at least eight new edges and two cost at least fifteen, exceeding $6+1$ and $12+1$ respectively. Thus any component with an eight-site intersection is settled, including the forced third frame.

It remains to start with an eleven-site pair and allow only nine-site intersections for adjacent frames. On the old eleven sites there are exactly the two given frames. A third may be taken adjacent to the first by symmetry. It must introduce one new vertex. It retains one gap of the first frame, drops one tip of the other gap, and omits an edge between the new vertex and one of the six ordinary sites of the first frame. This accounts for all $2\cdot 2\cdot 6=24$ choices. The script groups their required edge unions by explicit permutations checked on the full edge sets. One of the six types is the twelve-site union already analysed. The other five have deficit one and refutations in the archive. Extra edges cannot repair a nonbiplanar subgraph.

The 13 pair proofs, two added-edge proofs and five extension proofs are in [frames.drat.json.gz](frames.drat.json.gz). See [replay](README.md#replay). The conclusions apply to an arbitrary ambient biplanar graph, independently of Hajós constructibility.
