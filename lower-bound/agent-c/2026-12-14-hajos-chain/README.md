# Two marks must reach the two-join prefix

**Computer-assisted results, 14 December 2026.**

* In a four-join construction admitting a biplanar edge deletion, **both** the edge cut at the last join and the edge deleted afterwards must occur in the full projected two-join prefix. This eliminates a branch of the [remaining chain](../2026-12-13-hajos-leaf/README.md#the-remaining-chain).
* At arbitrary order a construction admitting a biplanar single-edge deletion needs **at least 11** identifications. A biplanar construction needs **at least 24**. See the [counting proof and its two terminal cases](COST.md). These improve 10 and 22. Both count elementary identifications in expanded construction trees.
* At equality in the [four-contact deficit bound](../2026-12-13-hajos-leaf/DEFICIT.md), if both tips have exterior neighbours then **all exterior edges at each tip are monochromatic in layer, with opposite layers at opposite tips**. This refers to the edge partition. The two planar embeddings are independent.

These are necessary conditions for a first successful merger. The Earth–Moon interval remains **9 to 12**. A biplanar 10-constructible graph still requires at least nine binary joins. At exactly nine, both parents in the final projection have to be five-leaf chains subject to the restriction here. Since the order at $J$ joins and cost $I$ is $10+9J-I$, a four-join parent with a biplanar deletion has at most 35 vertices and an exactly nine-join biplanar construction has at most 67. These order bounds depend on the join count.

## Why use projected parents?

The [original merger study](../2026-12-12-nonedge-mergers/README.md) gives the reduction, the splice proof and the 271,944 single-class exclusions. For clarity the subgraph direction of [Hajós's theorem](https://www.cs.unibo.it/babaoglu/courses/cas00-01/tutorials/GraphTheory.pdf#page=111) can also be seen directly. If a graph needing at least ten colours lacks a 10-constructible subgraph, add edges maximally while still lacking one. It cannot be complete multipartite, as that would give a ten-clique. Thus there are nonedges $xy,xz$ with $yz$ present. Constructible subgraphs after adding each nonedge must use the new edge. Join disjoint copies of the two witnesses on those edges with common root $x$ and then identify equal labels. This is proper, since $y,z$ are distinct and the sides inject. The resulting constructible subgraph was already present, a contradiction.

So an example would give a biplanar 10-constructible graph. In a construction minimising joins, look at the last join and project through all subsequent identifications. The full images of its two parents are nonbiplanar and each becomes biplanar on losing the marked edge. A root collapse would restore an entire parent with fewer joins. This explains the deletion question. No construction parent has to be critical.

## The chain

Suppose $G=H-e$ is biplanar for some four-join construction $H$. By the [previous two shape results](../2026-12-13-hajos-leaf/README.md), use the following projected full graphs, with $F=F_t$ a one-join graph and $Y,V,Z$ ten-cliques.
$$
\begin{aligned}
 U&=(F-ud)\cup(Y-u\ell)\cup\{d\ell\},\\
 A&=(U-xb)\cup(V-xc)\cup\{bc\},\\
 H&=(A-f)\cup(Z-rs)\cup\{as\},\quad f=ra .
\end{aligned}
$$
Sets of labels may overlap. At each join the root and the two tails are distinct. By [substitution](../2026-12-13-hajos-leaf/README.md#projection-and-missing-marks), no mark cut anywhere is present in $H$. We have $b\notin V$, $a\notin Z$, $e\in E(A)\cap E(Z)$, and $e$ is disjoint from both $rs$ and $f$. The [reordering argument](../2026-12-13-hajos-leaf/README.md#the-remaining-chain) gives $f\ne bc$, $f\in E(U)-\{xb\}$, and $xb\in E(F)$ or $(x,b)=(d,\ell)$. When $V$ omits $f$ we likewise require $f\in E(F)$ or $(r,a)=(d,\ell)$.

**New claim.** $e\in E(U)$. Suppose otherwise. Then $e$ is supplied by $V-xc$ or $bc$. We can cover $G$ by the following two pieces with marks $x,b,r,a$ aligned.

* The left piece is $L=U-\{xb,f\}$. It seals both holes by [resistance through three joins](../2026-12-13-hajos-parents/README.md). A seal means adding that pair makes the supporting graph nonbiplanar.
* The right piece $D$ consists of $V$ and $Z$ after removing $xc,f,e$ from $V$ wherever present, and $rs,e$ from $Z$. Include $as$, and include $bc$ unless it equals $e$. Keep all four alignment sites even when isolated. The union, suppressing duplicates, is exactly $G$.

The case $f\in E(V)$ is allowed throughout. In that case $Q=(V-f)\cup(Z-rs)\cup\{as\}$ is a one-join graph and $Q-\{xc,e\}$ seals $xc$. If $f\notin E(V)$, $V-xc$ must contain $e$ to avoid a nine-clique. The frame on $V$ then seals $xc$, and $bc$ survives since $b$ is outside $V$. The [two-root lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) therefore needs at least three sites in $U\cap V$ in this latter case. Likewise the seals of $f$ in $L$ and of $rs$ on $Z$, with bridge $as$, always need at least three sites in $U\cap Z$.

## Complete search

[chain.cpp](chain.cpp) and [ending.hpp](ending.hpp) reuse the [two-join enumerator and local tests](../2026-12-13-hajos-four/README.md#complete-enumeration). In particular the local checks use nine-cliques, split terminals, a seven-clique with three common neighbours, intersections of seals, the [frame star classification](../2026-12-13-hajos-four/STARS.md), and [exterior identifications](../2026-12-13-hajos-four/README.md#reduction-and-a-further-use-of-sealing). These identifications keep the exterior, the sealed ends and one more site of the support.

1. On the left start from all 11,190 marked two-join arms. Orient the second hole both ways. Exclude restored first marks and apply the restriction on $xb$. This leaves **17,424** records.
2. On the right fix $Z=\{0,\ldots,9\}$, $r=0,s=1,e=23$. Choose $V$ by membership in the first four sites, a count among the other six and distinct fresh labels. Choose the ordered pair $x,c$ there. Choose $a$ outside $Z$ and $b$ outside $V$, allowing fresh labels, including a common fresh label. This covers all equality patterns. The four fixed sites are distinguished. Elsewhere the only marking symmetries used are transpositions within the same zone of twins in the two-clique union, so they preserve both cliques. Neither $xc$ nor $rs$ can be supplied by the other clique unless they coincide. We clear both marks after union, which includes the coincident case. Test the necessary source of $e$, forbidden restorations, Euler and local obstructions. This leaves **77** right records.
3. Choose intersection subsets of equal size $k$ containing $x,b,r,a$, and match the equality pattern of these four labels. For the remaining sites, twin transpositions in each piece preserve the union up to isomorphism. Choose a count per class and match a right class to left classes in nondecreasing order, taking the first unused member each time. This enumerates every matrix of class counts. All unmatched sites are fresh. Earlier witnesses for the same piece may be kept fixed. In particular $L$ together with the marked holes still specifies the same full $U$. On the right, any representation of the same $D$ with these four sites fixed gives the same union. If a new matching puts $e$ on an edge of $L$ the frame on $Z$ already contains a nine-clique. Otherwise the fixed representation still gives a valid construction of the union with $e$ restored, and substitution applies to it.
4. Use the [Euler overlap inequalities](../2026-12-13-hajos-leaf/README.md#matching-the-two-sides). Specifically let $d,h$ be the deficits $6n-12-m$ of the two pieces, $m_L,m_D$ the deficits on their chosen $k$-sets. Both latter values must lie between zero and $d+h$. The number of right-only edges on the intersection is bounded by
   $$
   B=\min(d,\ d+h-m_D,\ h+m_L-m_D).
   $$
   The corresponding left-only bound is $B+m_D-m_L$. Check that neither allowance is negative. Charge each mismatch at its second assigned endpoint. Compare counts of still available neighbours at each vertex with the remaining allowances. The audit build uses only the union bound during matching, removes the degree checks and computes both induced edge counts at completion.
5. Check restored marks, local obstructions and shortening to a ten-clique or one-join subgraph in $H$. Apply the exterior checks. Only the residuals need the final proof stage.

| Stage | Fast | Audit |
|---|---:|---:|
| Compatible subset pairs before matching | 14,188,470 | 14,188,470 |
| Completed matchings | 584,488 | 645,170 |
| After restorations, capacity, nine-clique and split-terminal checks | 151,108 | 151,108 |
| Labelled residuals | 1,898 | 1,898 |

### Equality forces opposite layers

Use the [sharp frame theorem](../2026-12-13-hajos-leaf/DEFICIT.md). Write $B$ for its frame with gap $ij$, ordinary hinges $w,z$, and $O$ for its exterior. Suppose $d(G)=2$ and both $i,j$ have exterior neighbours. Each whole layer has deficit one. In the first restricted layer dropping the isolated hinge gives a triangulation on nine sites. In the second, dropping the other hinge, a leaf, also gives a triangulation on nine sites.

On either layer call these nine sites the core. The pair $ij$ remains nonaddable there, since the isolated site or the leaf could always be put back. Off the core, each component can touch only $i,j$ and the retained hinge. It cannot touch both tips as then we could supply $ij$ through that component. It must touch two sites by 2-connectivity at deficit one. A component of order $s$ with its edges to the core contributes at most $3s-1$ edges, by Euler after supplying the contact edge via a path through the connected core. The core triangulates and the layer has deficit one. Thus there is just one component off the core, attached to the hinge and one tip. Necessarily the two layers choose opposite tips, proving the claim.

In particular **a tip with two exterior neighbours forming a sealed pair on a support avoiding the tip is impossible** under these hypotheses. On the layer of the two spokes we could contract the two-edge path to supply the missing pair. This handles residual records 106 and 108. Vertex 11 is the tip, and 0 and 2 are the exterior neighbours.

### Final proofs

[chain.py](chain.py) checks the labelled expressions for every emitted matching. It reconstructs $F,U,A,H$, verifies the edge sets, checks the marked support gaps and groups the graphs into **251** isomorphism types, checking the full lifted permutation for every skip. It can also use the double-deleted supports from $P=(U-f)\cup(Z-rs)\cup\{as\}$ and $Q$ when present. Each has at most three joins.

| Exclusion | Types | DRAT traces |
|---|---:|---:|
| Four-contact deficit bound | 168 | 0 |
| Equality and the two-edge return | 2 | 0 |
| [Sealed pairs forbid exterior return paths](../2026-12-13-hajos-parents/README.md#necessary-formulas) | 45 | 45 |
| [Connectivity after deleting two sites at deficit zero](../2026-12-13-hajos-four/README.md#connectivity-and-the-31-site-exception) | 14 | 14 |
| [Face conditions at deficit zero or one](../2026-12-13-hajos-parents/README.md#necessary-formulas) | 20 | 20 |
| [Two orientations in the separator lemma](../2026-12-13-hajos-parents/SEPARATOR.md) | 2 | 4 |
| **Total** | **251** | **83** |

The strategy sets choose which necessary formula to refute. Neither satisfiability of a relaxation nor a solver cutoff is an exclusion. An exploratory conflict limit left records 1765 and 1767 UNKNOWN. The subsequent DRAT proofs of both formulas verify.

## What remains

At four joins the surviving possibility has three distinct losses $xb,f,e$ in $U$. If $f$ is absent from $V$ the two frames on $V,Z$ also share $e$, so either their sites coincide or they intersect in eight or nine sites. If $f$ occurs in $V$ as well as $U$, the last join removes both contributions. The [cost theorem](COST.md) excludes both possibilities at cost ten. General chains of higher cost remain open.

## Replay

Use the [prerequisites and replay for the previous case](../2026-12-13-hajos-leaf/README.md#replay), Python 3.12 with NetworkX 3.4.2 or 3.5, C++20, and [drat-trim](https://github.com/marijnheule/drat-trim). Keep assertions enabled. Set `DRAT_TRIM` to its executable path. In a POSIX shell here run

~~~sh
work=$(mktemp -d)
g++ -O3 -std=c++20 chain.cpp -o "$work/chain"
"$work/chain" "$work/table" > "$work/census"
sha256sum "$work/table" "$work/census"
python chain.py "$DRAT_TRIM" "$work/census" "$work/table"
g++ -O3 -std=c++20 cost.cpp -o "$work/cost"
"$work/cost"
g++ -O3 -std=c++20 -fsanitize=undefined -fno-sanitize-recover=undefined -DHAJOS_CHAIN_AUDIT chain.cpp -o "$work/audit"
"$work/audit" "$work/table2" > "$work/census2"
cmp "$work/table" "$work/table2"
cmp "$work/census" "$work/census2"
g++ -O3 -std=c++20 -fsanitize=undefined -fno-sanitize-recover=undefined -DHAJOS_COST_AUDIT cost.cpp -o "$work/cost-audit"
"$work/cost-audit"
~~~

| LF file | SHA-256 |
|---|---|
| table | 26b4b4749f06fd8c768ce69441ec93cfb9d0ee478ce12773281e47bd29fd7654 |
| census | fba5926dfcf22fc1fb86245b573ca68053c8646f9811f6a0ce00b29c2b8c9c95 |

The table lists prefixes followed by endings, with graph6 and the labels and bit sets used to construct the graph. Each census row gives graph6, the zero-based prefix and ending indices in their respective lists, and the whole ending-to-union label map. The [shared proof reader](../2026-12-13-hajos-four/proofs.py) checks regenerated DIMACS digests and verifies every archived proof. Regeneration with `--generate` also needs PySAT Glucose4. A failed verification aborts the replay. The cost checker independently enumerates its two cases and requires zero residuals.
