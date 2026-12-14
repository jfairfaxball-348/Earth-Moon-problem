# No biplanar homomorphic image of any of the 278 parents

**Computer-assisted theorem, 14 December 2026.** None of the [271 S025 graphs](../../../validation/S025/TRANSFER_271.json) or the [seven 38-vertex graphs](../../agent-b/2026-12-11-agent-a-packing-cross-screen/README.md) admits a homomorphism into any finite simple biplanar graph. This excludes **every sequence of nonedge mergers** on every one of these exact-ten parents, including the empty sequence.

For arbitrary orders there is also a [new construction bound](DENSITY.md). Every biplanar result of a Hajós construction from $K_{10}$ costs at least 24 elementary pair identifications, **at least 25 one edge short of the two-layer Euler bound, and at least 26 at equality**. The last two bounds use the separator argument that finishes the seven-graph computation.

## What the theorem excludes

A homomorphism into a simple graph has independent fibres. The graph formed by collapsing them and suppressing duplicate edges embeds as a subgraph of the target, ignoring any extra edges of the target. Conversely any partition into independent sets can be realised by repeated nonedge mergers within the sets. Edges between the current classes record exactly whether any original edge joins them. Thus one need only exclude the simple quotient of **each partition**. Biplanarity is hereditary.

In particular, if any of these 278 graphs maps into a proposed parent $P$, **no** biplanar target can receive $P$, by composition. This includes parents of unbounded order containing any of the graphs or any of their homomorphic images as a subgraph. Adding edges or vertices and taking more independent quotients preserves the obstruction. A Hajós join cuts an edge, so that operation needs a separate argument.

By [Hajós's theorem and the ordinary splice proof](../2026-12-12-nonedge-mergers/README.md#the-universal-target), a counterexample to nine would have a biplanar constructible subgraph. At a first biplanar node it must have just identified a nonadjacent pair. The entire parent at that node must avoid the homomorphisms above. No hypothesis that the parent is critical is used. A minimum-join construction still needs at least nine joins. At nine joins the projected parents must be [two five-leaf chains with both marks reaching their two-join prefixes](../2026-12-14-hajos-chain/README.md). General chains remain open. The interval remains **9 to 12**.

The [single-class proof](../2026-12-12-nonedge-mergers/README.md) gives the two-face criterion including disconnected layers, the witness-intersection and degree arguments and the original 59,185 single-pair exclusions. In particular 39,606 of 55,745 S025 pairs preserve the fixed map. The four residual groups, rows 156, 149, 150 and 178, each have obstruction embeddings avoiding either specified endpoint. They rule out all choices of faces and embeddings. A second, disjoint merger could destroy such an embedding. The proof below accounts for that possibility.

## Common enumeration and certificates

A bag is a clique of true twins. The closed neighbourhoods agree, so independent permutations within bags preserve every edge. A nonsingleton fibre takes at most one site per bag. Its **type** is the bit mask of its bag indices, an independent set in the base graph. Allow repeated types up to capacity. An unordered partition is represented by a sorted list of these masks, with all unused sites singleton. Every two realisations of a list differ by bag permutations, by matching the occurrences of each type and then bijecting the remaining sites within bags. No assumption of distinct isomorphism types is needed.

[check.py](check.py) enumerates the types using cliques of the complement. At a step it takes the first free label in each indicated bag. It removes their degree sum from the edge count and adds the size of their neighbourhood union. No removed edge was counted twice because the fibre is independent. Only its representative keeps live neighbours. Remaining unused labels can never be adjacent or nonadjacent to one another differently from the original graph.

* A nine-clique persists in **every** later simple quotient, by injectivity on cliques. A type whose original neighbourhood union contains an eight-clique may be ruled out in advance by forming that fibre first. The same test in the current graph detects every newly created nine-clique, since it must use the new site. All other cliques were already present.
* The whole-graph bound $m\le 6n-12$ is applied at each prefix as a possible final partition. Failure alone **never** prunes a later partition. Nor do we prune descendants merely because of a five-cycle obstruction. The relevant graphs have at least three vertices.
* Every cited five-cycle map is verified by testing all 17 images for distinctness and checking every required edge of the certified clique blow-up. Extra edges do not matter. The obstruction library uses the [18 S025 certificates](../../../research/S025_C5_OBSTRUCTIONS_CORPUS_CLOSURE.md). The small checkers verify the archived hashes and edge lists and rely on the prior DRAT and clause checks. The [native replay](../2026-12-12-nonedge-mergers/README.md) is available separately.

## All S025 partitions

The checker first binds every original edge hash, the S003 inputs, true-twin symmetries, parent embeddings, integer chromatic lower bounds and proper ten-colourings using the [earlier verifier](../2026-12-12-nonedge-mergers/verify.py). It counts labelled partitions independently by a memoised recurrence. Choose the first vertex in the first nonempty bag $i$ and try all independent base sets $S$ containing $i$ in the remaining support, including $\{i\}$. With current capacities $w$, the term is
$$
 \left(\prod_{j\in S-\{i\}} w_j\right) T(w-\mathbf1_S),\qquad T(0)=1 .
$$
The distinguished vertex belongs to exactly one fibre. For a pattern in the separate quotient enumeration, multiplying by the product of available bag sizes at each insertion and dividing by the new multiplicity of that type gives its labelled weight. The divisors remove permutations of identical types. The nine-clique count is the total less the weight of all nine-clique-free patterns.

| Decisive test in order | Labelled partitions |
|---|---:|
| Nine-clique | 266,409,222,513,054,337,637 |
| Two-layer edge bound | 710,882,104,048,330 |
| Map inherited from a parent | 165,385,596 |
| Further explicit map | 122,867 |
| **Total, including 271 identities** | **266,409,933,395,323,894,430** |

There are 752,553 nine-clique-free patterns. Of these, 6,911 pass Euler. At zero through ten nonsingleton fibres respectively the latter counts are 271, 1,531, 2,813, 1,338, 545, 177, 173, 40, 17, 5, 1. For each such partition the checker rebuilds the simple quotient from the original edges and checks both order and size. To transfer an old map, match each obstruction site to a distinct quotient vertex carrying its original bag. Recheck the resulting map directly. This covers 6,787 patterns.

[maps.json](maps.json) supplies the other 124 as `[row, masks, tag, images]`. Quotient sites are numbered by nonsingleton fibres in increasing mask order, then by the unused original labels in bag order. The check in reverse order rebuilds these same canonical labels from scratch. The total with two or more nonsingleton fibres is 266,409,933,395,323,679,877. These are partitions of labelled vertices, counting rows separately, with no ordering of the mergers.

## The seven 38-vertex parents

[all_seven.py](all_seven.py) uses the seven original labelled edge lists in certificate order. The initial single-class replay also checks their chromatic numbers. Each has independence number five and any two independent fives intersect, so nine classes would cover at most $5+8\cdot4=37$ vertices. Proper ten-colourings are checked.

**Decompose at the original labels 0–18 and 19–37.** Any partition restricts to partitions on the two halves. Each resulting half quotient injects into the final quotient, with edges preserved, since two distinct restricted classes cannot belong to the same final fibre. After forming the two internal partitions, all remaining identifications constitute a **partial matching** between left and right sites. Conversely every such matching on cross-nonedges is legal. This includes merged classes that meet several original bags on each side.

Use the common enumeration on each half, with only the bags of true twins of the **whole** parent, sorted by least original label. We check that none straddles the cut. A failed Euler or map test here rules out that completed internal partition under every cross-matching. [half_maps.json](half_maps.json) records 167 further half exclusions as `[row, side, masks, tag, images]` using the least original label in each class. There remain 233 left and 78 right patterns summed over the seven inputs. Taking products within each input gives 2,595 combinations. Restoring the cross edges already creates a nine-clique in 1,336. Thus [cross.cpp](cross.cpp) receives 1,259 labelled problems.

### The matching bound

Write $L,R$ for the internal quotient graphs, and $d(F)=6|V(F)|-12-|E(F)|$. Let $S$ be the left endpoints of a final matching of size $k$. The edge images of $L$ and $R$ overlap in at most $e_L(S)$ edges. Therefore a necessary condition is
$$
 6k-e_L(S) \le 12+d(L)+d(R).
$$
Indeed the union contributes at least $m_L+m_R-e_L(S)$ edges on $n_L+n_R-k$ vertices. This bound holds at arbitrary orders when the graphs have at least three sites. It ignores possible additional cross edges.

Use increasing left indices. For each left subset of size at most $|R|$ the fast build computes $6|S|-e_L(S)$ by deleting its least bit, adding six and subtracting that vertex's degree into the remainder. Mark a subset if it satisfies the necessary bound or can reach a marked subset by appending a larger index. Descending numeric order processes extensions first. Only unmarked prefixes are pruned by this test. The audit build counts induced edges directly and marks every prefix of each qualifying final set by successively dropping the largest bit.

At each step try every free nonadjacent right partner. Within either side, permutations of equal closed neighbourhoods **in the full input to the matching search** are automorphisms. Use the first available members of a twin class. Within a matched left class, take partners in increasing order. For completeness, minimise the vector of right partners lexicographically among these permutations, with unmatched larger than any partner. Earlier left twins must be matched first and in increasing partner order, and an earlier unused right twin could always replace a later one. Thus at least one equivalent matching is visited. Neither search assumes that two independent drawings share a rotation.

On identifying $x,y$, replace the pair by $x$ with its full union of neighbours. The whole deficit changes by $|N(x)\cap N(y)|-6$. Test for a new nine-clique and for excessive edges on **either entire side's current image**, which will stay injective during all further cross-matches. The whole-graph Euler test only decides whether to emit the current matching. The empty matching is included. There is no node or time cutoff in the checker.

| Search | Prefixes visited | Emitted at 0, 1, 2 matches | Emitted at 3 or more |
|---|---:|---:|---:|
| Left to right | 8,174,988 | 52, 30, 20 | 0 |
| Right to left | 6,636,133 | 52, 30, 20 | 0 |

The audit compares the exact sets of matched pairs and deficits in both directions. Python reconstructs each of the 102 graphs independently from its input, identifying each right endpoint with its left partner. [final_maps.json](final_maps.json) gives 91 five-cycle certificates as `[input index, pairs, tag, images]`. Each side is ordered by decreasing cross-degree, decreasing internal degree, then original label. The pair indices are local to each side. The graph labels concatenate left then right, retaining the left label for each match.

**The final eleven.** In each, sites 0–3 separate 13 vertices from 15, 16 or 17. Ten are at deficit zero and have fewer than six edges on the separator. One is at deficit one with only three separator edges. Both are impossible by the [separator cycle lemma](DENSITY.md#cycles-on-separators). No fixed embedding or incomplete search is used to conclude nonbiplanarity.

### Independent two-class check

[seven.py](seven.py) separately verifies all 164,462,706 labelled partitions with exactly two nonsingleton fibres, of arbitrary sizes. It uses unordered type pairs with the same capacity factors as above, with no half decomposition. The number passing the individual eight-clique tests is 27,897,348. Euler leaves 161,863.

For **any** number of fibres take a triangle-free witness $W$ and let $O$ be the unmerged vertices. Retain $W[O]$. From each merged site independently take spokes to a largest subset of its available neighbours in $O$ independent in $W[O]$. Use no edges between merged sites. This is triangle-free, so the total must be at most $4n-8$ for a biplanar quotient on $n\ge3$ vertices. It suffices to intersect the neighbourhoods with maximal independent sets of $W$, since each independent subset extends to one. For two classes $S,T$, the old edge count on $O$ is the original count minus the degree sum on $S\cup T$, plus the edges between $S,T$. The same accounting works in the full graph for the Euler test, adding the two stars and their possible joining edge.

The spoke test leaves 8,764. Adjacent merged sites with a common seven-clique leave 3,304 to check, in 23 bag patterns. [seven_maps.json](seven_maps.json) gives `[row, first mask, second mask, tag, images]` on original labels, retaining the least in each fibre. All maps verify. This separate check is unnecessary for completeness of the arbitrary-partition argument.

## Replay

Run here with Python 3.12, NetworkX (tested with 3.4.2 and 3.5), and a C++20 compiler with assertions enabled. The first and third Python commands below suffice for the all-partition result. The second checks the independent two-class route.

```sh
python check.py
python seven.py
g++ -O3 -std=c++20 -Wall -Wextra cross.cpp -o /tmp/em-cross
python all_seven.py --audit /tmp/em-cross
```

For the additional audits use

```sh
python check.py --reverse
g++ -O3 -std=c++20 -DAUDIT -fsanitize=undefined -fno-sanitize-recover=all cross.cpp -o /tmp/em-cross-audit
python all_seven.py --audit /tmp/em-cross-audit
```

On Windows the last command can run as `python all_seven.py --audit wsl /tmp/em-cross-audit` with the binary compiled under WSL. All tables are deterministic. Exploratory capped searches, including a direct search on all 38 vertices, are inconclusive on their own and supply no premises to these checks.
