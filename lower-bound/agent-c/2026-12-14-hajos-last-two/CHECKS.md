# Exhaustive domains and certificates

This proves the [four-join theorem](README.md). We distinguish the exhaustive exclusions from [an additional sample](#sample) below.

## Reduction

Use $N$ for the order of $H$, and assume $G=H-e$ is biplanar. The [previous bound](../2026-12-14-hajos-35/README.md) gives $10\le N\le34$. The lower bound follows from constructibility. By the [shape and substitution theorem](../2026-12-13-hajos-leaf/README.md) and the [two-mark theorem](../2026-12-14-hajos-chain/README.md#the-chain), on the final labels write
$$
\begin{aligned}
U &= (F_t-ud)\cup(Y-u\ell)\cup\{d\ell\},\\
A &= (U-xb)\cup(V-xc)\cup\{bc\},\\
H &= (A-f)\cup(Z-rs)\cup\{as\},\qquad f=ra.
\end{aligned}
$$
Here $Y,V,Z$ are ten-cliques and $F_t$ is the standard one-join graph with root 0, missing marks 01 and 02, bridge 12 and $t$ common interiors. All four joins have three distinct distinguished labels each. No cut mark anywhere occurs in $H$. Nor does any full projected node have a shorter constructible subgraph, since a replacement can be substituted up the tree and constructions through three joins resist a single deletion. We have $d\notin Y$, $b\notin V$, $a\notin Z$, $e$ in both $A,Z$, and $e$ disjoint from $rs,f$. In $U$ the three losses $xb,f,e$ are distinct. Also $f\ne bc$, and $xb$ belongs to $F_t$ or $(x,b)=(d,\ell)$. The bridge $bc$ **can** be $e$.

Put $k=|U\cap V|,\ h=|A\cap Z|,\ n=|U|$ using vertex sets in intersections. Thus
$$
 n=N-20+k+h.
$$

We use the [same local bounds and seal lemmas](../2026-12-14-hajos-35/README.md#framework). A support seals a missing pair if adding it makes the support nonbiplanar. Its ends cannot be joined by a path through the exterior on one layer, as contraction would supply the missing edge. Two seals of the same pair need at least four common vertices. If one support seals the pair and has at most three contacts with the other, the pair can be restored in the other by the one-hinge lemma. A frame is a ten-clique missing two disjoint edges.

* The projected $A$ costs $37-|A|=47-N-h$ and is viable after the two losses $f,e$. Thus it costs at least six by the [cost-five lemma](../2026-12-14-hajos-35/README.md#two-deletions-at-cost-five). Also $A$ seals $e$ after the two losses, and the frame on $Z$ still seals it on dropping $r$. Therefore $5\le h\le\min(10,41-N)$.
* $U$ is viable after three losses, so $28-n\ge2$, giving $n\le26$. With only two losses it needs cost at least four, giving $n\le24$. In particular at $n=25,26$ the three losses on $U$ are all sealed.
* $V$ must contain at least one of $e,f$ or a nine-clique remains. If it contains both, their four ends are shared with $U$. If it contains just one, then that loss must avoid $xc$, giving three common vertices including $x$. Thus $k\ge3$. When $V$ lacks $f$, the frames on $V,Z$ share $e$, so their intersection has size at least eight by the [frame theorem](../2026-12-13-hajos-four/STARS.md), allowing coincident frames.

## Choosing the two pieces

[check.cpp](check.cpp) reuses [the prefix and obstruction routines](../2026-12-14-hajos-35/CHECKS.md#common-routines). These test Euler capacity, nine-cliques, split terminals, seven-cliques with three common neighbours, nine-site seals, the frame theorem and exterior identifications. The latter keep the exterior of a seal, identify the tips and optionally retain one other support vertex, as justified by the [exterior identification lemma](../2026-12-13-hajos-four/README.md#reduction-and-a-further-use-of-sealing).

The left piece is $L=U-\{xb,f,e\}$.

1. **$k\le4$.** At least one of $e,f$ can be restored in $L$. If $V$ contains only one extra, drop $x$ from the frame on $V$ to seal it on at most three common sites. If $V$ contains both, their four ends exhaust the common sites, so $x$ lies on one of the two. Dropping $x$ seals the other on three common sites. Apply the restoration rule in each case.

   Regenerate the [11,190 two-loss arms](../2026-12-13-hajos-four/README.md#complete-enumeration), keeping the first oriented loss $xb$ and the second unordered loss. There are 8,712 after the mark restrictions. Remove a third edge disjoint from the second, trying its two orientations up to twins. Try both assignments of the last two edges to $f,e$, explicitly orienting the previously unordered edge when it becomes $f$. There are 545,129 records after local tests before these role assignments. No restriction that only $f$ can be restored is imposed.

2. **$k\ge5$.** Start with the complete two-join generator, retaining $n\le26$. Choose $xb,f$ as ordered oriented edges of $U$, then $e$ unordered. Each of the two nine-cliques of $Y-u\ell$ must lose an edge. At least one of the three losses must occur in $F_t$, or $F_t-ud$ survives. If exactly one occurs there, it and $ud$ are sealed on that smaller support. At $n\ge25$ also insert all three full seals on $U$. Run the local and exterior tests. The separate modes select the ranges in the table below.

The right piece $D$ consists of $V,Z$ after their marks and the losses $f,e$ wherever present, together with $as$ and, if $bc\ne e$, the bridge $bc$. Retain all four labels $x,b,r,a$ even when isolated. Fix $Z$ on 0 through 9 with $r=0,s=1,e=\{2,3\}$. Choose $V$ by membership on those first four sites, a count on the other six and fresh labels. Choose $x,c$ in $V$, $a$ outside $Z$, $b$ outside $V$, allowing fresh sites and a repeated fresh label. Require $xc,rs$ absent even if supplied by the opposite clique, allowing coincident marks. The full range gives 191 endings after the tests. There are 173 for $h\le8$.

### Accounting for edges

Adjoining $V$ to $L$ contributes at least $44-\binom{k}{2}$ edges. Indeed if $q$ of $f,e$ occur in $V$, there are $44-q$ edges left on $V$, and at most $\binom{k}{2}-q$ duplicates since all $q$ gaps are in the intersection and absent from $L$. The bridge can only increase the count. Adjoining $Z$ similarly contributes at least $44-\binom{h}{2}$, using the common loss $e$. Consequently
$$
 d(L)\ge p(k)+p(h),\qquad p(j)=44-\binom{j}{2}-6(10-j).
$$
For the sum test the bound $p(10)=-1$ is strengthened to zero since adjoining a clique with no new vertices costs a nonnegative number of edges. In the triple generator the cheapest possible pair of overlap sizes gives an early lower bound, followed by the test for the actual pair.

Let $O$ be the labels of $D$ occurring in $L$. If $m_D(O)$ counts edges of $D$ within $O$, then
$$
 B=d(L)+d(D)+12-6|O|+m_D(O)
$$
is the maximum number of those edges that can fail to duplicate edges of $L$, by applying Euler to the union. Charge each such failure when its second end is assigned, including on the initially fixed sites. This proves the pruning test including the equality case.

### Aligning the labels

Try both orientations of $e$ and match $x,b,r,a$ in order. Their complete equality pattern is determined by which, if any, of the four distinct ends of $f,e$ coincide with $x$ or $b$, since $x\ne b$. Enumerate $O$ containing these fixed labels. With $t'=|V\cap Z|$, require
$$
 |O\cap V|=k,\qquad |O\cap(Z-V)|=h-t',\qquad
 n+|D|-|O|=N .
$$
At $n\ge25$ the seal of $e$ on $U$ must meet $Z-r$ in at least four sites and $r$ also belongs to $U$. Thus $|O\cap Z|\ge5$.

Apply the [contact tests](../2026-12-14-hajos-35/CHECKS.md#assembling-the-graph) to every recorded left support. In detail, each seal of $e$ must meet both $Z-r$ and $Z-s$ in at least four sites, and meet $Z$ in five if it has nine sites. A seal of $f$ needs three contacts with $Z$ across $as$. If $V$ omits $e$ it is a frame, so apply the same four- and five-contact frame tests to $f$ against $V$. When $bc$ survives, a seal of $xb$ needs three contacts with a support sealing $xc$. Use $V$ when it is a frame. Otherwise $f$ occurs in $V$ and $(V-f)\cup(Z-rs)\cup\{as\}$ is a one-join graph with $xc,e$ lost, sealing both on $V\cup Z$. Use that larger support. Count each unassigned site as still available for contact. These tests follow from the one-hinge, frame and two-root lemmas. The last test is skipped for $bc=e$.

Assign the rest of $O$ injectively and allocate fresh labels elsewhere. Rebuild the union and check capacity, missing marks, nine-cliques, split terminals, the other local tests and exterior identifications. In this last step include the left seals, the two seals on $Z$, those of $f,e$ on $A$, and those of $xc,e$ on $V\cup Z$ when $f$ belongs to $V$, or on $V$ otherwise. A ten-clique or one-join subgraph in $H$ would shorten the construction.

We use [twin transpositions](../2026-12-14-hajos-35/CHECKS.md#common-routines) in the full prefix and in labelling its losses. For $O$ choose counts in twin classes of the ending within each of $V-Z,Z-V,V\cap Z$, fixing the mandatory labels. Use the first unused left twin for each new image. Below order 28 also sort the images of interchangeable right labels in the same region. The lexicographically first injection in an orbit satisfies both rules, since a smaller unused left twin or a descending interchangeable pair would improve it. Each retained piece still specifies a construction on the same fixed sites, so the earlier mark and substitution restrictions apply to its representation. The audit build enumerates every eligible submask, assigns the free labels in reverse order and tries every injection without these final twin reductions.

## Coverage

| Mode | $N$ | Domain | Left records | Completed matches | After basic tests | Residual rows |
|---|---:|---|---:|---:|---:|---:|
| small | 10–34 | $k=3,4$ | 545,129 | 39,382 | 1,060 | 0 |
| large | 28–34 | $k\ge5$ | 2,215,600 | 1,358,702 | 11,906 | 12 |
| bounded | 10–27 | $5\le k,h\le8$ | 47,930 | 0 | 0 | 0 |
| sum | 10–27 | $k,h\ge5$, maximum at least nine, sum at most fifteen | 644,158 | 382,322 | 5,814 | 12 |

Counts reflect the filters. The small mode counts a left record before swapping roles. A completed match reaches the end of the injection. Basic tests include the restored marks, Euler, nine-clique and split-terminal checks. The bounded search has no completion after the alignment and overlap tests. The four rows cover all violations of the claimed order and intersection restrictions.

The large search was also split into orders 28–29, 30, 31, 32, 33, 34. The completed counts were 882,354, 323,784, 101,828, 38,064, 7,806 and 4,866. The multiset of emitted records agreed exactly. The small-mode audit tried 118,834 completed matches with 3,668 passing the basic tests. The large-mode audits at orders 32, 33 and 34 tried respectively 17,792,632, 3,523,296 and 800,872 matches. None survived.

### Checking the 24 residual rows

The large search emits [twelve rows at order 29](order29.txt). Their three isomorphism types have deficits 0, 0, 1. The sum search emits [twelve rows at orders 22 and 24](sum.txt), one type at each order with deficit 1. Both files preserve multiplicities. Each row is the graph6 string for $G$ followed by
$$
 x,\ b,\ r,\ a,\ e,\ V,\ Z,\ c,\ s,\ k,\ h,\ t,\ u,\ d,\ \ell,\ Y .
$$
Sets and the unordered pair $e$ are decimal bit masks, with bit zero for label zero. [proof.py](proof.py) reconstructs the four joins and checks the full labelled edge set independently of the matching code. It verifies isomorphisms by checking the permutation of every edge on the original vertex sets.

Besides the nine-site seals it uses the supports $F_t,U,A$ and
$$
 P=(U-f)\cup(Z-rs)\cup\{as\}.
$$
When $f$ is in $V$ it also uses $Q=(V-f)\cup(Z-rs)\cup\{as\}$. These are constructible on their indicated labels with at most three joins. For $P$ in particular, the reordering only needs $f$ in $U$, even if it is also in $V$. If exactly two edges of one of these graphs are absent from $G$, the remaining support seals each by the three-join theorem.

Use the [cut and triangle formula](../2026-12-13-hajos-parents/README.md#necessary-formulas). Each edge chooses a layer. Exterior paths between sealed tips are forbidden by layer-specific cuts. At deficit zero both layers triangulate. At deficit one, completing the deficient layer and deleting the new edge merges two triangular faces into a quadrilateral. Thus we select monochromatic triangular faces with two incidences per edge except for at most four single losses, all in one layer and with another loss at each endpoint. Minimum degree on each layer is at least three or two respectively. Layer exchange fixes one edge. Twin sorting is safe because the necessary conditions, including the cuts from fixed supports, apply to every biplanar split after relabelling by a graph automorphism. The two layer embeddings are independent. No sufficiency of these clauses is needed.

All five DIMACS digests and DRAT traces are in [order29.drat.json.gz](order29.drat.json.gz) and [sum.drat.json.gz](sum.drat.json.gz). Each regenerated formula and proof was checked by drat-trim. The C++ stage deliberately returns status **1** when there are residuals. The replay requires an exact multiset match and verified proofs, including in this situation.

## Sample

The lower-order exploration in the remaining domain was stopped before completion. The [549 distinct labelled records](sample.txt) are the complete output lines saved from those two partial runs after removing exact duplicates. All have $t=0$. The sample covers **83 isomorphism types**. There are 30 at order 19, 32 at order 24 and 21 at order 26. All are excluded by [checked proofs](sample.drat.json.gz) in the same format. The sample makes **no exhaustive claim** even for $t=0$. Other cases in the surviving domain remain UNKNOWN. The exploratory conflict budget was increased on six initial inconclusive cases. Only verified refutations count.

## Replay

Use the [earlier dependencies](../2026-12-14-hajos-35/CHECKS.md#replay), a C++20 compiler with assertions, Python 3.12 or later, NetworkX 3.5 and [drat-trim](https://github.com/marijnheule/drat-trim). Python assertions must be enabled. With DRAT_TRIM set to the executable path, run from this directory in a POSIX shell.

~~~sh
set -eu
work=$(mktemp -d)
g++ -O3 -std=c++20 check.cpp -o "$work/check"
"$work/check" small 10 34
"$work/check" bounded 10 27
code=0
"$work/check" large 28 34 > "$work/large.txt" || code=$?
test "$code" = 1
python3 proof.py "$DRAT_TRIM" --matches "$work/large.txt"
code=0
"$work/check" sum 10 27 > "$work/sum.txt" || code=$?
test "$code" = 1
python3 proof.py "$DRAT_TRIM" --sum --matches "$work/sum.txt"
python3 proof.py "$DRAT_TRIM" --sample
~~~

For the slower audit, compile with the additional option `-DAUDIT`. The small search and order 34 were also run with `-fsanitize=undefined -fno-sanitize-recover=all`. The two optional trailing integers on the C++ command restrict $n$, the two-join prefix order, inclusively. Omit both for complete coverage. To check archived traces alone, omit `--matches`. New traces can be generated with `--generate` and PySAT Glucose4. Regeneration overwrites the selected proof archive. The inherited [proof checker](../2026-12-13-hajos-four/proofs.py) checks digest, proof and exact trace names. NetworkX may warn about its graph hash version, which has no role in accepting an isomorphism or refutation.
