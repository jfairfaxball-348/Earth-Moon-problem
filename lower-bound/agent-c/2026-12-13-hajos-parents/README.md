# A biplanar Hajós construction needs at least nine joins

**Computer-assisted theorem, 13 December 2026.** Let $H$ be built from copies of $K_{10}$ by at most three ordinary binary Hajós joins, interspersed with arbitrarily many identifications of nonadjacent vertices. For **every** edge $e$ of the resulting simple graph, $H-e$ is nonbiplanar. Both three-join shapes are covered, including shared tails across the two sides and the possibility that the bridge itself is deleted.

As a consequence, every construction of a biplanar 10-constructible graph requires **at least nine binary joins and sixteen elementary pair identifications**. The identification bound has a separate proof independent of the three-join computation. The Earth–Moon interval remains **9 to 12**. These are necessary conditions for a counterexample to nine.

* [Why the reduction applies, and the original merger census](../2026-12-12-nonedge-mergers/README.md)
* [One join](../2026-12-12-nonedge-mergers/ONE_JOIN.md) and [two joins](TWO.md)
* [New separator and deficit lemmas](SEPARATOR.md)
* [Four-site sharpness and the ten-site extension obstruction](FRAME.md) and [all-order counting proof](BOUNDS.md)

## Why a deleted edge matters

Hajós's theorem gives a 10-constructible subgraph of every graph of ordinary chromatic number at least ten. A biplanar counterexample would therefore admit a biplanar constructible subgraph. In a construction minimising joins, look at the last join and project both parents through all the subsequent identifications. Each full projected parent is nonbiplanar and each marked edge deletion is biplanar. Hence excluding all single-edge deletions through three joins forces at least four joins on **each** side. This proof does not require critical parents.

For the three-join calculation itself suppose $H-e$ is biplanar. By the [two-join theorem](TWO.md) and its projection argument, the root $r$ and tails $a,s$ are distinct, both projected full parents $A,C$ are constructible with fewer joins, and
$$
H-e=(A-\{ra,e\})\ \cup\ (C-\{rs,e\})\ \cup\ (\{as\}-\{e\}).
$$
Here both cut parents still contain $e$ before deleting it. Neither mark is supplied by any edge in $H$. The two pieces after both deletions are called arms. Each seals its two missing pairs, meaning that adding either makes it nonbiplanar. By the [one-hinge lemma](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md), two supports sealing the same pair must intersect in at least four vertices. Thus the arms share at least four, including the ends $p,q$ of $e$.

**Substitution.** Neither full projected parent can contain a constructible subgraph using fewer joins than that parent. Such a subgraph would have to contain both its mark and $e$, since it resists every single-edge deletion. Use that subgraph in place of the parent, join as before, then identify equal labels. These are legal identifications because the two sides individually inject and the bridge has distinct ends. Deleting $e$ now leaves a subgraph of $H-e$ excluded by the two-join theorem. This is a reduction on full images. It also applies when the supposed smaller subgraph was restored by a duplicate edge.

Every one-join parent without a ten-clique is $F_t$, $0\le t\le7$, as classified in [TWO.md](TWO.md#three-leaves). Its root is 0, tails 1 and 2, and the two interior eight-cliques share $t$ vertices. Its order is $19-t$ and its size $89-t(t+1)/2$.

## Complete enumeration

[three.cpp](three.cpp) uses only simple edge sets. At each stage two interchangeable vertices have equal neighbourhoods off the pair. Their transposition fixes all other vertices. When marking labels we take the first unused member of such a class. For an unordered pair we can take the required initial subset of each class, then sort the pair. When selecting an overlap subset we take counts within the remaining classes. Designated terminals are fixed separately. The tests of the resulting unions use the actual edges, including all duplicates.

In either shape the hereditary filters are a nine-clique, the [split-terminal obstruction](../../agent-b/2026-12-10-split-terminal-square/README.md), and pairs of $K_9$ minus an edge. Two such supports with the same missing edge need at least four common vertices. If their gaps have a common endpoint and the opposite tips are adjacent, they need at least three by the [two-root lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex). We use $d=6n-12-m$ for Euler slack.

### Balanced shape, one join on each side

Mark an oriented edge and a second distinct **possibly incident** edge in each $F_t$. The hereditary filters leave 165 marked arms. For each pair take overlap subsets of equal size $k\ge4$ containing the roots and both ends of the common deletion. Match roots and try both endpoint orientations. Require a partial bijection, unequal tails, and no restoration of a mark. Unmatched labels are private. This includes a tail matching an unmarked vertex of the other side. If both tails are the endpoints of $e$ the bridge disappears.

For fixed overlap subsets let $L,R$ be their induced edge counts and $D$ the number of duplicates under the matching. Before adding any bridge, Euler requires
$$
D\ge M=6k-12-d_L-d_R,\quad R-D\le d_L,\quad L-D\le d_R.
$$
The last two follow by restricting the union to each original arm. Each arm has slack at most six, checked on the list, so a subset with $L<6k-12-d_L-6$ is impossible. During matching count each right edge missing on the left as soon as both ends are assigned. Its final count $R-D$ is at most $\min(d_L,R-M,R-L+d_R)$. Sort the destinations of each free right twin class by left class and take the first available left vertex there. Permutations of the two classes justify both choices. The matching loop also uses side exchange.

There are 2,956 completed matchings before the final bridge and graph tests. These reject 1,940 by Euler, 602 by a nine-clique, 30 by the split-terminal test and 250 by paired supports, leaving **134** outputs.

### Unbalanced shape, two joins opposite a leaf

The outer leaf $C$ forces $r,s,p,q$ all distinct, since otherwise a nine-clique survives there. Also $a$ lies outside $C$ or $ra$ is restored. Dropping $r$ from $C$ still gives $K_9-e$ and forces at least five shared vertices before the drop.

To generate the full two-join image $A$, project its internal last join into $A$. A collapse onto a tail restores the opposite full image, contrary to substitution. Otherwise both internal full projections are proper. Neither internal mark can be restored, for the same reason. The one-join projection cannot contain a ten-clique. Indeed such a clique would either persist, or contain the internal mark and could replace that projection in the internal join, giving a smaller constructible subgraph of $A$. Thus take an $F_t$ marked $xb$ and a ten-clique $Y$ marked $xc$. The tail $b$ must lie outside $Y$. The other tail $c$ is fresh or a nonneighbour of $x$ distinct from $b$. Choose its eight further interiors by twin counts in $F_t$ excluding $x,b,c$, filling with fresh vertices. Cut both marks and add $bc$. This construction yields 87,805 representatives before further tests.

Mark disjoint $ra,pq$ in this full image. Both nine-cliques in $Y-xc$ must be hit. Reject surviving nine-cliques anywhere, excess density and the two other hereditary obstructions. There are 37,776 surviving marked arms. For each attach the outer leaf with its tail $s$ fresh or an unused nonneighbour of $r$, and six interiors chosen by twin counts or fresh, excluding $a$. If $k$ sites are old, $d$ is the arm slack and $D$ is the number of old induced edges on that overlap, require
$$
D\ge 6k-16-d-\mathbf1_{as\text{ already present}}.
$$
Indeed the leaf contributes 43 edges before duplicates and the bridge adds zero or one. Neither $pq$ nor $rs$ is available as a duplicate. In particular the bridge may already exist. Accounting for this adds 70 outputs relative to a trial filter charging one for every bridge. All 70 have isomorphic representatives elsewhere in the list.

Of 106,600 attachments passing the overlap and Euler conditions, 29,423 have a nine-clique, 46,641 more fail the split-terminal test and 28,860 more fail paired supports, leaving **1,676** outputs.

As a local cross-check I compiled a second version with undefined-behaviour sanitisation, delayed the unbalanced Euler test until the entire union was built, and checked balanced arm capacities on the actual union before adding the bridge instead of pruning by these two budgets while matching. Both output streams agreed byte for byte. The SHA-256 digests with LF endings are

~~~text
90c30db64c9036fa2b809108bc415fbefe9df46b4ff1d7d1c9bcf7eb26485074  chain
0cfd2319844603346442d1e6c8d6229dc9d52b2778b5a8325708005179337825  balanced
~~~

## Closing the residuals

[three.py](three.py) reads the unbalanced outputs first. It uses isomorphism of the quotient by twin classes, labelled by size and whether the class is complete or independent. Every skip requires a lifted permutation and exact equality of the full edge sets. All 134 balanced outputs occur among the unbalanced types. There are **681 distinct types** together.

For any recorded prefix of order $19-t$ the checker reconstructs $F_t$ on the original labels and verifies that exactly two of its edges are missing. By the one-join theorem the whole prefix seals either missing edge. These supports supplement all copies of $K_9$ missing one edge. The same overlap tests now apply to every pair of recorded supports.

| Final reason | Types | Checked DRAT traces |
|---|---:|---:|
| Two supports meet too little | 571 | 0 |
| Exterior paths alone are inconsistent | 44 | 44 |
| Four contacts at deficit one | 11 | 0 |
| Two bridges at deficit two | 2 | 0 |
| Two triangulations required | 43 | 43 |
| One missing edge from two triangulations | 5 | 5 |
| Two bridges at deficit three, both hinge choices | 5 | 10 |
| **Total** | **681** | **102** |

For the geometric rows see [the separator proof](SEPARATOR.md). The code identifies the ten-site frame on original labels, tests its gaps, checks all contacts and locates the required seals inside the other arm. With two bridges it also checks the number of private vertices and the Euler slack of that arm. The five deficit-three cases have unbalanced output indices 195, 444, 570, 649 and 687, starting at zero.

### Necessary formulas

An edge variable gives its layer. For each sealed pair $uv$ on $W$, keep $u,v$ and the sites outside $W$. On each layer use a fresh Boolean cut putting the terminals on opposite sides and requiring every retained edge assigned to that layer to have equal endpoint bits. A monochromatic return would restore the gap on $W$. This suffices for 44 refutations. The list of indices for the more detailed formula selects an encoding only. Every input must still be discharged.

For total deficit zero both layers triangulate. Select graph triangles by face bits, each requiring a common layer on the three edges. Every edge needs exactly two selected triangles and every vertex degree at least three on each layer. For total deficit one a single triangulation edge can be added to one page. Its two incident triangles merge into a quadrilateral on removal. Each real edge can lack one triangular incidence, at most four such losses occur in total, they have the same layer and each loss has a companion at each end. Minimum degree two per layer suffices as a necessary test. The program uses a sequential counter for the four-loss bound.

For the separated cases the bridge layer is fixed positive and both choices of the unique positive root-to-hinge edge are refuted. Only edges outside the common triangle require exactly two selected faces. Equality of layer bits within a selected triangle is imposed only on these outside edges. The minimum degree three condition is used off the four contacts. This relaxation allows all auxiliary hinge edges from the proof.

The two layers can be exchanged to fix one edge before applying any symmetry rule. Within each twin class sort the bit vectors to fixed neighbours lexicographically. The fixed set contains singleton classes, both ends of the first edge, and all six distinguished vertices in the separated case. This sorting uses real graph automorphisms. Prefix bits need only be forced while equal. All cuts and all geometric conditions are necessary afresh on the relabelled split. In particular no rotations, embeddings or common vertex positions are prescribed.

## Replay

Use Python 3.12 with NetworkX 3.4.2 or 3.5, a C++20 compiler and [drat-trim](https://github.com/marijnheule/drat-trim). Keep assertions enabled. In a POSIX shell from the repository root, with DRAT_TRIM set to the executable path, run

~~~sh
cd lower-bound/agent-c/2026-12-13-hajos-parents
python two.py "$DRAT_TRIM"
python frame.py
work=$(mktemp -d)
g++ -std=c++20 -O3 three.cpp -o "$work/three"
"$work/three" chain > "$work/chain.txt"
"$work/three" balanced > "$work/balanced.txt"
python three.py "$DRAT_TRIM" "$work/chain.txt" "$work/balanced.txt"
~~~

The local run compiled with GCC in WSL and used [the project's Windows proof checker](../../../tools/EARTH_MOON_SOLVER.md) with SHA-256 `970caaea97a15c8a27d4747e0e92e058ac1b1d9d4e04a95e3fc58b069ed4c03e`. The graph streams are graph6 followed by a prefix order and, when nonzero, two pairs of endpoints. The checked-in archives contain two gzipped DRAT traces for the two-join calculation and a gzipped JSON map from three-join case to DIMACS digest and ASCII DRAT proof. Ordinary replay needs no solver. Optional regeneration with `--generate` needs PySAT Glucose4 and rewrites the corresponding archive after verification. Any unresolved solve or failed verification aborts. No timeout contributes to the proof.

## Where induction stops

The reduction at a join works at any order. A minimal failure of single-edge resistance would need two double-deleted arms, each sealing both gaps, with at least four shared vertices. A leaf forces five. The new separator test handles a different but recurring situation inside such arms, where the interaction is concentrated at a common root and two hinges. It leaves more general interfaces open. In particular there is no proof here that single-edge resistance propagates through arbitrary identifications.

The next join counts for a parent with a biplanar deletion are $0+3$ and $1+2$ below a fourth join. A useful target beyond their enumeration is a bound on the deficit paid by a pair of sealed arms sharing a common missing edge and at least two other sites. A proof must allow the extra sites to be terminals and the bridge to be absent when it is the deleted edge. The [one-hinge controls](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md#two-real-hinges-are-enough-to-evade-the-lemma) show why an argument based solely on simultaneous nonaddability would be insufficient.
