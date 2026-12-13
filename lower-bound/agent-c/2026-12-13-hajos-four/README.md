# Four Hajós joins with a one-join and a two-join parent

**Computer-assisted theorem, 13 December 2026.** Build $H$ from five copies of $K_{10}$ with four ordinary binary Hajós joins and any number of identifications of nonadjacent vertices, in any order compatible with the construction tree. Suppose the two children of the last join use **one and two joins**. Then for every edge $e$, **$H-e$ is nonbiplanar**.

**All orders.** A separate [counting proof](COST.md) raises the minimum number of elementary pair identifications in any biplanar construction from **16 to 22**. A parent admitting a biplanar single-edge deletion needs at least ten. This uses the earlier three-join result and holds independently of the four-join calculation.

The [three-join theorem](../2026-12-13-hajos-parents/README.md) left two possible splits below a fourth join. This resolves $1+2$ and [some $0+3$ constructions](#remaining-shapes). It leaves the general $0+3$ case open. A biplanar 10-constructible graph still requires at least nine joins. At exactly nine joins **both four-join parents must end with a leaf opposite a three-join parent**. Neither can admit the balanced split treated here. The Earth–Moon interval remains 9 to 12.

The proof also gives two restrictions on biplanar graphs of arbitrary order.

* [Ten-vertex frames form stars on their gaps](STARS.md). Each frame is a complete ten-site graph minus two disjoint pairs. Make a vertex for each missing pair and join the two gaps of each frame. Every component has at most three edges and is a star. The sharp twelve-vertex case has a checked drawing.
* [Four contacts with both tips active](CONTACTS.md). When a frame has only four contacts and one locked bridge, small total deficit can force all exterior edges at one of its tips onto the bridge layer, even if both tips have many exterior neighbours.

## Reduction and a further use of sealing

We use the [projection and substitution argument](../2026-12-13-hajos-parents/README.md#why-a-deleted-edge-matters). Suppose $H-e$ is biplanar. Project both parents of the last join through all final identifications. Their full images $L,R$ are themselves constructible with two and one joins. In fact collapsing the root onto a tail restores the other full parent, which resists every single deletion. Otherwise each restriction to a full parent has independent fibres. Write $r$ for the common root, $a,s$ for the distinct tails, and $e=pq$. The three labels $r,a,s$ are distinct. Both $L-ra$ and $R-rs$ contain $e$, and neither mark $ra,rs$ occurs in $H$. Otherwise one side with at most one deletion survives. Hence
$$
H-e=(L-\{ra,e\})\ \cup\ (R-\{rs,e\})\ \cup\ (\{as\}-\{e\}).
$$
Call the double-deleted sides arms. We allow incident deletions, shared tails with other labels, duplicate edges and $e=as$.

A full parent cannot contain a constructible subgraph with fewer joins. Such a subgraph would have to use both missing pairs lest it survive up to one deletion. Replacing the parent by that subgraph gives a construction of at most three joins with a biplanar deletion. Joining disjoint copies first and identifying equal labels afterwards works because the sides individually inject and the new bridge has distinct ends. The argument also applies recursively, replacing a child by a smaller construction and skipping a join entirely if the required mark is absent. **No criticality assumption on a parent is needed.**

A subgraph $W$ **seals** a pair $xy$ if adding the pair makes it nonbiplanar. Each arm seals both its gaps, as does any double-deleted constructible subgraph of at most three joins. Each $K_9-xy$ seals $xy$. In a split the pair cannot be added to either restricted layer even after re-embedding. Two supports sealing the same pair need at least four common vertices by the [one-hinge lemma](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md). When sealed pairs share a tip and the opposite tips are adjacent, the [two-root lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) requires at least three.

**Exterior identification lemma.** In a biplanar graph keep $x,y$, all sites outside $W$, and optionally **any one** further vertex of $W$. On this induced restriction both the addition of $xy$ and the identification of $x,y$ preserve biplanarity. Indeed on each layer independently the one-hinge lemma permits adding $xy$ in the restriction since it cannot be added in $W$. We may contract the new edge in both planar graphs and assign every duplicate to just one layer. This is a way of testing a merger using an obstruction elsewhere. It does not justify retaining two extra sites.

The [original merger report](../2026-12-12-nonedge-mergers/README.md) gives the universal reduction via Hajós's theorem and the one-class census. To see the nine-join consequence, take a biplanar construction with nine joins. A root collapse or a biplanar full projection would give one with fewer joins. Both full projected parents therefore admit biplanar one-edge deletions. Each needs at least four joins and the two counts sum to eight. Apply the present theorem to each projection, which retains the child join counts of the original tree.

## Complete enumeration

[four.cpp](four.cpp) uses the graph, twin and one-join routines of [three.cpp](../2026-12-13-hajos-parents/three.cpp). Its only change to that file is a compilation guard around the standalone entry point. Labels start at zero.

1. A one-join graph without a ten-clique is $F_t$ for $0\le t\le7$, with two copies of $K_{10}$ minus incident marks $01,02$, the bridge $12$, and $t$ common interiors. See [the classification](../2026-12-13-hajos-parents/TWO.md#three-leaves). Use the previous 165 marked one-join arms before the new tests.
2. To construct $L$, choose the oriented mark $xb$ of $F_t$ and the oriented mark $xc$ of a new ten-clique $Y$. As in [the unbalanced three-join enumeration](../2026-12-13-hajos-parents/README.md#unbalanced-shape-two-joins-opposite-a-leaf), $c$ is fresh or a nonneighbour of $x$ distinct from $b$, and $b$ cannot belong to $Y$. Restoring either mark would give a smaller construction. Pick up to eight further old sites outside $x,b,c$ and fill with fresh ones. Delete the marks and add $bc$. Mark any oriented edge $ra$ and **any other** edge $e$. In particular there is no disjointness test. Both nine-cliques of $Y-xc$ must be hit. At least two edges must be absent from the $F_t$ prefix.
3. For all these choices use twin classes, defined by equal neighbourhoods off the two vertices. Transpositions within a class preserve the graph. For successive labels use the first unused class member, for subsets use counts in each remaining class. The endpoints of an unordered edge can be sorted after taking the first available members. The marking symmetries are of the full graph at the stage being marked. Its earlier witness construction may be kept fixed because it still constructs that graph. A prefix used for a necessary test only has to be a genuine subgraph up to its recorded gaps.
4. Test Euler's bound, nine-cliques, the [seven-clique with three common neighbours](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md), [split terminals](../../agent-b/2026-12-10-split-terminal-square/README.md), small intersections of seals, the [five-site rule](../2026-12-13-hajos-parents/FRAME.md) and the [frame theorem](STARS.md). Check exterior identifications for Euler, nine-cliques, split terminals and the local support tests, retaining one further site in turn. Vertices dropped from the bit representation are isolated and omitted from the Euler count. Skip full two-join graphs containing a ten-clique or a one-join graph. The latter test looks for two incident gaps with eight-cliques of common neighbours at each gap and adjacent opposite tips. They give the two marked cliques of a shorter construction.

There are 730,642 left markings after the initial hit and nine-clique tests, 347,868 after split terminals, 30,322 after prefix and local tests and 26,001 after the first exterior test. The full filters leave **11,190 left arms and 133 right arms**.

### Overlap

Select subsets of the two arms of equal size $k\ge4$, containing the root and the ends of $e$. Require four sites of each support sealing $e$ to be selected. For each support sealing the mark require at least three selected sites if the tail is not on $e$, since then the bridge survives. The code leaves the remaining tail cases to the final tests. Match the roots and try both orientations of $e$, enforcing a partial bijection, unequal tails and no restored mark. Private labels are all fresh. The two matching sides have designated tails fixed separately. Send a free right twin class to left classes in sorted order using the first unused destination in each. This covers every matrix of class counts by permuting the free twins on either side.

Let $d_L,d_R$ be the Euler slacks $6n-12-m$ of the arms, and $l,j$ their induced edge counts on the two overlap subsets. A duplicate count of at least $M=6k-12-d_L-d_R$ is necessary before charging the bridge. The measured arm slack maxima are eight and six, checked by assertions. This allows the subset prefilter $l\ge6k-12-d_L-6$ and its right counterpart. When both tails are private even $M+1$ duplicates are required. If $b$ right edges in the overlap are absent on the left, then $j-b$ are duplicates and $l-j+b$ left edges are absent on the right. Euler on the union and each induced arm therefore requires
$$
b\le\min(d_L,j-M,j-l+d_R).
$$
Spend this budget once per mismatched edge while matching. Recompute the actual union as a simple graph and add the bridge unless it is $e$. Thus an already present bridge costs nothing. As an audit, `HAJOS_AUDIT` uses only $j-M$ during matching and checks both induced arm capacities on the completed graph before the bridge. With undefined-behaviour sanitisation it gives byte-for-byte identical output.

Of **225,920** matched unions, 124,144 fail Euler, 61,740 contain a nine-clique, 9,936 fail split terminals, 14,776 fail the support or common-neighbour tests, and 11,004 fail exterior identification. There are **4,320** records left. Each gives graph6, $p,q$, the two $F$ parameters, $k$, $x,b,c$, the mask of $Y$, $r,a,s$, then the entire right-hand label map.

## Checking the residuals

[four.py](four.py) rebuilds every full parent from those labels, checks the complete output edge set, and recovers the recorded seal supports by actual edge differences. It uses [the earlier twin-quotient routine](../2026-12-13-hajos-parents/three.py), checking every lifted permutation against the entire graph. This leaves **277** isomorphism types. A type is skipped only after identifying its unmarked graph, since a refutation of biplanarity is independent of the marks.

| Reason | Types | DRAT traces |
|---|---:|---:|
| Shorter construction | 4 | 0 |
| [Previous four-contact bound](../2026-12-13-hajos-parents/SEPARATOR.md) | 45 | 0 |
| Exterior paths | 101 | 101 |
| Triangles, deficit zero | 50 | 50 |
| Triangles, deficit one | 41 | 41 |
| Connectivity, deficit zero | 31 | 31 |
| [Two active tips](CONTACTS.md), both choices of $t$ | 4 | 8 |
| The 31-site separating pair | 1 | 19 |
| **Total** | **277** | **250** |

The four shorter constructions are checked from the bottom up. If $G+xa$ and $G+xb$ contain constructible subgraphs and $ab\in E(G)$, then $G$ contains such a subgraph at the cost of at most one additional join. Either a subgraph already avoids the extra edge, or join on those edges and identify equal labels. The four recorded binary derivations start with the output plus $e$ and end in ten-cliques after at most three joins in total.

The [earlier encoding](../2026-12-13-hajos-parents/README.md#necessary-formulas) gives the exterior path and triangle conditions. In particular a seal on $W$ forbids any monochromatic path returning between the tips with interior wholly outside $W$. The implementation cuts each such exterior separately on each layer. At deficit zero both layers triangulate. At deficit one deleting a triangulation edge leaves just one quadrilateral, so at most four edge incidences can be short of their two triangular faces, on the same layer. Twin sorting fixes the distinguished vertices and uses only actual automorphisms.

For the four types 1409, 1468, 1469 and 1540, `support_graph` checks the hypotheses of [the new lemma](CONTACTS.md), with tips 0 and 2, hinges 3 and 4, and exterior site 17. Both choices of the contact triangle are necessary alternatives. In each, ignore edges of that triangle when requiring two face incidences and agreement of the chosen face's layers. All exterior edges at the opposite tip are positive. We impose minimum degree three on both layers only away from the four contacts. Each alternative is refuted.

### Connectivity and the 31-site exception

To demand connectivity on a chosen subset of a layer, eliminate vertices in a deterministic order. Require each eliminated vertex except the last to have a current neighbour. For each surviving pair allow its next adjacency only if it was already present or both edges to the eliminated vertex were present. This is necessary because deleting a vertex and filling its neighbourhood preserves connectivity. It also suffices by reversing the steps. We only need necessity.

At deficit zero both layers are 3-connected, so both stay connected off sites 3 and 4. At index 2250 the order is 31, the deficit one, and we choose the layer of $34$ positive. A first proof refutes connectivity of both layers off 3 and 4. A disconnected remainder can only be on the positive layer, since a separating pair costs at least $2-\mathbf1_{34\text{ present}}$ by [the planar accounting](CONTACTS.md#paying-for-a-separation). Both sides with 34 must triangulate while the negative layer is a triangulation. There are exactly two components off the pair, as a triangulation stays connected off two vertices.

If both components have at least two vertices, the two positive pieces have order at least four. Use the two-face and minimum-degree conditions with just $34$ exempt from face counting and only its ends exempt from degree counting. The final possibility is a singleton joined on this layer exactly to 3 and 4. Demand connectivity of the positive remainder after also removing the singleton, and of the negative remainder after removing 3 and 4. There are 17 choices up to twins fixing 3 and 4. This accounts for the $1+1+17$ traces. A provisional solution of triangle conditions alone on another type, 1476, had two nonplanar layers. The connectivity proof excludes the whole graph.

## Remaining shapes

Write a $0+3$ expression as a join of a three-join graph $A$ to a leaf $Z$ at $r$, cutting $f=ra$ and $rs$. Inside $A$ write the last join as $U-xb$, $V-xc$, with bridge $bc$. Work on the projected full images. Root collapses or any smaller constructible subgraph of $A$ are excluded by substitution as before.

* If $f$ is contributed by just $U-xb$ and differs from $bc$, first join $U$ to $Z$ on $f,rs$, then join this result to $V$ on $xb,xc$. The edge $xb$ still exists before this latter cut. Identifying equal labels gives a subgraph of the original $H$, since any extra copy of $xb$ is harmlessly deleted too. Thus if $U$ uses one join and $V$ one, or $U$ is a leaf and $V$ uses two, the theorem applies. Exchange the sides as needed.
* If $f=bc$ is contributed **only** by the bridge, say $r=b$, first join $U$ and $Z$ on $bx,bs$, supplying $xs$. Then join to $V$ on $xs,xc$, supplying $sc$. If $s=x$, $xc$ is restored by $sc$ in the original graph, giving the smaller full $V$. Otherwise both operations are proper after projection. The result is again a subgraph of $H$, giving the same exclusions for the indicated sizes of $U,V$.

In either argument, if the smaller expression omits $e$ it is already a subgraph of $H-e$. It too is nonbiplanar by the deletion theorem. These arguments place no restriction on whether $e$ occurred in one or both inner children.

In particular if $A$ is a join of two one-join graphs, **the mark $f$ must have at least two contributions** among the two cut children and the bridge. With a two-join graph opposite an inner leaf, the mark may still occur solely in the larger child or solely on the bridge rooted at that larger child's tail. The repeated-mark possibilities also remain. A complete $0+3$ analysis must allow all of these and the [general overlap restrictions](STARS.md).

## Replay

Use Python 3.12 with NetworkX 3.4.2 or 3.5, a C++20 compiler and [drat-trim](https://github.com/marijnheule/drat-trim). From this directory in a POSIX shell with `DRAT_TRIM` set to its path, keep assertions enabled and run

~~~sh
python ../../../upper-bound/agent-4/check_small_biplanar_obstructions.py
python -S ../../agent-b/2026-12-12-sparse-aligned-demand/verify_restored.py
python frames.py "$DRAT_TRIM"
work=$(mktemp -d)
g++ -std=c++20 -O3 four.cpp -o "$work/four"
"$work/four" > "$work/census"
python four.py "$DRAT_TRIM" "$work/census"
g++ -std=c++20 -O3 -DHAJOS_AUDIT -fsanitize=undefined -fno-sanitize-recover=undefined four.cpp -o "$work/audit"
"$work/audit" > "$work/audit-census"
cmp "$work/census" "$work/audit-census"
~~~

The LF census SHA-256 is `3445f7032cd2d2662d4cdaeec88b4e475a1b4b0fbc42a90c87ff61b14e585cff`. See also the [prerequisite replay through three joins](../2026-12-13-hajos-parents/README.md#replay). The two local archives contain DIMACS digests and ASCII DRAT proofs. [proofs.py](proofs.py) regenerates every formula, checks its digest and requires an independent verification of each trace. Replay needs no SAT solver. Passing `--generate` also requires PySAT Glucose4 and regenerates the respective archive after checks. A timeout, an unverified result or an input mismatch aborts the proof. No such outcome counts as an exclusion.
