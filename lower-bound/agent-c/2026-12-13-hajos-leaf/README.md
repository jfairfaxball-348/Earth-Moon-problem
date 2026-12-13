# Only the chain remains at four Hajós joins

**Computer-assisted theorem, 13 December 2026.** Build a graph $H$ from five copies of $K_{10}$ by four ordinary binary Hajós joins and arbitrarily many identifications of nonadjacent vertices, interspersed in any order. Suppose a join in the tree has **two nonleaf children**. Then for every edge $e$ the graph $H-e$ is nonbiplanar.

The [previous theorem](../2026-12-13-hajos-four/README.md) covers the split $1+2$ at the last join, counting joins within each child. Here we prove the other case, a leaf opposite a three-join graph whose last split is $1+1$. The only remaining tree on five leaves has a leaf at every join. We give [further necessary conditions on that chain](#the-remaining-chain).

**Consequences at arbitrary order.** By the [Hajós reduction](../2026-12-12-nonedge-mergers/README.md), any counterexample to nine would contain a biplanar 10-constructible subgraph. In a construction with the fewest joins giving any such graph, project both last parents onto the final labels. Each remains constructible, nonbiplanar, and biplanar after its marked edge is removed. The [three-join obstruction](../2026-12-13-hajos-parents/README.md) forces at least four joins in each. Thus at the known minimum threshold of nine joins, **both sides must be chains on five leaves**. The [lower bound of 22 elementary identifications](../2026-12-13-hajos-four/COST.md) continues to hold. No criticality assumption on a construction parent is used.

We also prove a [sharp deficit theorem](DEFICIT.md) for arbitrary biplanar graphs. If a ten-site frame has exterior neighbours only at the ends of a gap and at most two further sites, then $m\le6n-14$. We classify the restrictions at equality and give a checked example. With just the four gap tips as contacts, $m\le6n-15$. We use this geometry and a new connectivity consequence of a locked bridge below.

The Earth–Moon interval remains **9 to 12**. The [original single-class census](../2026-12-12-nonedge-mergers/README.md) covers 271,944 folds of 278 parents. The present proof concerns construction trees, including images with many nonsingleton fibres.

## Projection and missing marks

Assume $G=H-e$ biplanar. Throughout, on projected labels a join with root $x$, marks $xb,xc$ and tails $b,c$ means
$$
(U-xb)\cup(V-xc)\cup\{bc\}.
$$
First use disjoint copies, do the ordinary join, then identify equal labels and suppress duplicates. This is legal when both sides inject separately and $x,b,c$ are distinct. Recursively project each child through all subsequent identifications. The sole potential failure of properness on a child is a collapsed mark, since its other edges survive to the output of this join. In that event the bridge restores the opposite full child and gives a shorter construction. Collapsing both tails together is impossible because of the bridge.

Here is the substitution principle used even for edges supplied again by a different branch. At a node $T$ allow the edges of $H$ together with the marks cut from the path side at its strict ancestors. This set contains the full projection of $T$. If it contains a constructible graph on the final labels with fewer joins than $T$, move it up that path. At each step, if the replacement lacks the required mark it survives without the join, so skip the other side. Otherwise join to the original opposite child and identify equal labels. Both inputs inject and the bridge has distinct ends. The next allowed set contains the result, since the removed path mark is the only edge we may have lost permission to use. This gives a constructible subgraph of $H$ with at most three joins. It survives in $G$ up to one deletion, a contradiction. This argument applies from the top down to justify proper projection at each level.

In particular **no cut mark anywhere in the tree occurs in $H$**. If one did, the allowed set at that join would contain the corresponding full child. Also, no full projected node admits a shorter constructible subgraph. Every one-join node is therefore one of the [graphs $F_t$](../2026-12-13-hajos-parents/TWO.md#three-leaves) for $0\le t\le7$, made from two ten-cliques with marks $01,02$, bridge $12$ and $t$ common interiors.

## The shared leaf

Write the last two joins as
$$
A=(U-xb)\cup(V-xc)\cup\{bc\},\qquad
H=(A-f)\cup(Z-rs)\cup\{as\},\qquad f=ra.
$$
Here $Z$ is a ten-clique and $U,V$ each have one join. Both $A-f$ and $Z-rs$ must contain $e$, since otherwise one full side survives up to a single deletion. The gaps $e,rs$ are disjoint or a nine-clique remains. Also $a$ is outside $Z$ or $f$ is restored. Thus $e$ misses both ends of $f$.

If only one of $U-xb,V-xc,bc$ supplies $f$, [reassociate the joins](../2026-12-13-hajos-four/README.md#remaining-shapes) to give the excluded $1+2$ split. In particular when only $bc$ supplies $f$ and $r=b$, first join $U$ to $Z$ on $bx,bs$, supplying $xs$. Then use $xs,xc$ to supply $sc$. Here $s=x$ would already restore $xc$. These reordered constructions need only give subgraphs of $H$.

We are left with two cases, interchanging $U,V$ as needed.

1. **Both sides supply $f$.** Form the two full two-join graphs
   $$
   P=(U-f)\cup(Z-rs)\cup\{as\},\qquad
   R=(V-f)\cup(Z-rs)\cup\{as\}.
   $$
   Use the same labels on the two copies of $Z$. Put $L=P-\{xb,e\}$ and $D=R-\{xc,e\}$. Their union, plus $bc$ only if $bc\notin\{e,f\}$, equals $G$. In particular $e$ may be absent from either or even both of $U,V$, provided it occurs in $A$.

   If $bc\ne f$, then $H$ itself has a second construction joining $P$ to $R$ on $xb,xc$. If $H+xb$ contains a ten-clique or a one-join graph, substitute it for $P$. If it misses $xb$ it lies in $H$ already. Otherwise this gives a subgraph of $H$ with at most three joins or the excluded $1+2$ split. The same test applies on the right. This justifies discarding such a shortcut even locally inside $P,R$. **Do not apply this test when $bc=f$**, since that bridge has disappeared.
2. **Only $U$ and the bridge supply $f$.** Here $f=bc$. Use the same $P,L$, but take $D=V-\{xc,e\}$. Indeed $e$ must occur in $V$ or a one-join graph survives up to a single deletion. Now $G=L\cup D$. The root $x$ is outside $\{r,a,s\}$, since $x=s$ would restore one of $xb,xc$ via $as$. The tail $c$ is the end of $f$ other than $b$.

## Coverage of the enumeration

[leaf.cpp](leaf.cpp) includes [four.cpp](../2026-12-13-hajos-four/four.cpp) with its standalone entry point guarded. We use the [same certified local tests](../2026-12-13-hajos-four/README.md#complete-enumeration), with assertions enabled.

* A double-deleted full graph built with at most three joins seals each gap by the three-join theorem. That is, adding either gap makes the support nonbiplanar. So does a nine-clique missing that gap. Supports sealing the same gap must share at least four sites. Incident sealed pairs with adjacent opposite tips require at least three. For a frame and a nine-site seal of the same gap require [at least five](../2026-12-13-hajos-parents/FRAME.md). Use also the [star theorem](../2026-12-13-hajos-four/STARS.md) for overlapping frames.
* Check Euler, nine-cliques, a [seven-clique with three common neighbours](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md), and [split terminals](../../agent-b/2026-12-10-split-terminal-square/README.md). Use the [exterior identification lemma](../2026-12-13-hajos-four/README.md#reduction-and-a-further-use-of-sealing) to merge the sealed ends after keeping the exterior and any one more site of the seal. Run the indicated local tests on these smaller graphs too. No identification preserving the entire seal is presumed safe.

### Markings

For $P$ choose $F_t=U$, an oriented edge $ra$, then $s$ either old or fresh, distinct from $r,a$. Choose up to eight further old sites outside those three for $Z$ and fill with fresh sites. Choose the oriented edge $xb$ of $U$ distinct from $f,as$. If $rs$ was present in $U$ it must be $xb$, and if $xb$ is inside $Z$ it must be $rs$. The generator clears $rs$ in the union and then clears $xb$, so this coincidence is covered. Choose $e$ from the eight nonterminal sites of $Z$. Reject restored marks. Bound the Euler deficit allowing the outstanding deletions. Test $L$ locally. Record the seals of $P$ and, if $e$ is absent from $U$, those of $U$ with holes $xb,f$. The construction of $R$ is identical.

Twin transpositions preserve the edge set. At each marking take the first unused member of a twin class, respecting fixed sites and membership in $Z$. For subsets choose counts per class. Unordered endpoints may be sorted after taking the first available members. A representation of a given graph by an earlier construction may stay fixed under later graph symmetries. All necessary tests need only one genuine witness for the claimed subgraph.

| Stage | Count |
|---|---:|
| Markings after the first capacity and nine-clique tests | 277,588 |
| After preliminary local and exterior checks | 7,363 |
| After the conditional shortcut test | 7,081 |
| After detailed exterior checks | 3,965 |
| Additional right sides for case 2 | 92 |

The last row uses the [one-join arm generator](../2026-12-13-hajos-parents/README.md) with $c$ outside $e$, since $c$ belongs to $f$.

### Matching the two sides

In case 1 the common sites must include $Z,a,x$. Match $r,a,s,x$ to their counterparts, try both orientations of $e$, and match the remaining ordinary sites of $Z$ within that set. In case 2 require $x,c$ and both ends of $e$ in common, allowing $x$ on $e$. Require at least four common sites, including at least four from every support sealing $e$ on either side. In both cases try all additional common subsets up to twin counts and match them injectively. Keep tails distinguished. Partition the free vertices by zone and twins on each side. Within each right class choose destination classes in nondecreasing order and use the first unused left member. Permutations on the two classes put any matching in this form. Remaining right sites receive distinct fresh labels. Respect unequal tails and exclude restored marks.

Let the chosen subsets have size $k$, with induced edge counts $l,j$. Write $d_L,d_D$ for the full arm deficits and $m_L=6k-12-l$, $m_D=6k-12-j$. The deficit bounds 11 for either enlarged arm and 6 for an ordinary one-join arm are checked. Before adding any bridge, at least $6k-12-d_L-d_D$ duplicates are necessary. In particular both $m_L,m_D$ must be at most $d_L+d_D$. If $b'$ right edges are absent on the left, $j-b'$ are duplicates and $l-j+b'$ left edges are absent on the right. Euler on the two induced sides and on the union gives
$$
b'\le\min(d_L,\ d_L+d_D-m_D,\ d_D+m_L-m_D).
$$
Count each mismatch upon assigning its second endpoint. An excess of still unassigned right neighbours over available left neighbours at one vertex is a lower bound on further mismatches. Recompute the actual union with the correct bridge, then run the local and substitution tests.

Case 1 gives 42,359 completed matchings in the fast run and **780** residual records. In case 2 there are 10,792 compatible pairs of subsets before bijection testing and **zero** completed matchings. The audit build removes the degree bound, uses only the union budget during matching, checks the two induced capacities at completion and omits the early four-site support filter in case 2. It reaches 46,835 completed matchings in case 1 and tries 11,399 subset pairs in case 2. Both labelled outputs agree byte for byte between builds.

## Independent replay of the last 107 types

[leaf.py](leaf.py) reconstructs the marked arms from their integer labels and the full $A,H,G$ from each output matching. It checks edge equality and the seal witnesses. The [isomorphism routine](../2026-12-13-hajos-parents/three.py) requires a lifted permutation taking the entire edge set onto the representative before any skip. We replay all remaining types locally, including types seen in earlier calculations.

| Reason | Types | DRAT traces |
|---|---:|---:|
| [Four-contact deficit bound](DEFICIT.md) | 39 | 0 |
| No exterior return paths to sealed gaps | 45 | 45 |
| Connectivity after deleting a pair at deficit zero | 8 | 8 |
| Face conditions at deficit zero | 6 | 6 |
| Face conditions at deficit one | 8 | 8 |
| [Locked bridge and exterior connectivity](DEFICIT.md#an-extra-constraint-when-there-is-a-locked-bridge) | 1 | 2 |
| **Total** | **107** | **69** |

Use the [return-path and face clauses](../2026-12-13-hajos-parents/README.md#necessary-formulas) and [connectivity and four-contact clauses](../2026-12-13-hajos-four/four.py). In particular a layer triangulating the sphere is 3-connected at these orders. The connectivity encoding eliminates one vertex at a time, requiring a remaining neighbour and permitting a fill edge only for an old edge or a path through the eliminated site. In a connected graph taking all these fill edges gives a legal assignment. At deficit one the unique exceptional face on one layer is a quadrilateral. The layers do not have to agree on rotations or faces.

For record 40 the frame has tips $0,2$, hinges $3,4$ and private sites $11,\ldots,16$. The edge from 2 to 17 is locked by a seal of the pair $0,17$ away from the private sites and 2. The [previous contact lemma](../2026-12-13-hajos-four/CONTACTS.md) gives two choices for the tip allowed negative exterior edges. For tip 2 those clauses suffice. For tip 0 also impose connectivity of the negative layer on that tip and the exterior, proved above. Free twin permutations in the formula fix these marked sites and preserve the private set (the latter has no twin outside it on this input). The two DRAT refutations cover both choices.

An exploratory conflict limit on record 208 left the face search UNKNOWN. The deficit theorem settles it directly, as a frame with four contacts at total deficit one. No solver cutoff is used as evidence. Strategy tables only select necessary conditions to refute. No satisfying assignment of the relaxations would certify planarity.

## The remaining chain

In the same notation take $U$ to have two joins and $V,Z$ to be leaves. Then $b\notin V$ since otherwise $xb$ would be restored. We can narrow the chain further.

1. **The edge $f$ cannot equal $bc$.** If it did, $V$ does not supply it, so $V-xc$ contains $e$. The frames on $V,Z$ have gaps $xc,e$ and $rs,e$. If their sites coincide then $xc=rs$. Since $b$ is outside $V$, we get $r=c$, $s=x$, $a=b$, and $as$ restores $xb$. If distinct, the [frame theorem](../2026-12-13-hajos-four/STARS.md) makes $xc,rs$ disjoint with one tip of each in the other frame. Thus $r=b$, $a=c$ is outside $Z$, and $x$ is in $Z$ distinct from $s$. Now $Z-rs$ restores $xb$.
2. **The edge $f$ must occur in $U-xb$.** Otherwise it is contributed only by $V-xc$. Joining $V$ to $Z$ first gives the excluded $1+2$ split. If $V$ omits $f$, the two frames on $V,Z$ coincide or meet on eight or nine sites in the configuration above. If $V$ contains $f$, then $(V-f)\cup(Z-rs)\cup\{as\}$ is a one-join graph viable after deleting $xc,e$, since its remainder embeds in $G$.
3. Write $U=(F-yd)\cup(Y-yl)\cup\{dl\}$, with $F$ a one-join graph and $Y$ a leaf. **The inner mark $xb$ belongs to $F-yd$ or is the bridge $dl$ rooted at $d$.** For a mark supplied just by $Y-yl$, join $Y$ to $V$ first and then to $F$. For $xb=dl$ supplied only by the bridge with $x=l$, join $Y$ to $V$ on $ly,lc$ and use $yc,yd$ to supply $cd$. The case $c=y$ restores $yd$ in $A$ and is already excluded. Both reorderings give a subgraph of $A$ with split $1+1$. If it misses $f$ it survives in $H$, otherwise reattach $Z$ to get the case just proved. When $V$ omits $f$, we can also attach $Z$ to $U$ before $V$, since $f$ occurs only in $U-xb$. The same restriction then holds for $f$ with root $r$. As throughout, a reordered construction giving a subgraph suffices.

These tests leave open the case of repeated contributions and multiple identification classes along a chain. They do not imply that a chain works.

## Replay

Use the [preceding replay and its prerequisites](../2026-12-13-hajos-four/README.md#replay), Python 3.12 with NetworkX 3.4.2 or 3.5, a C++20 compiler and [drat-trim](https://github.com/marijnheule/drat-trim). From this directory in a POSIX shell, set `DRAT_TRIM` in the shell to its executable path and keep assertions enabled.

~~~sh
work=$(mktemp -d)
g++ -std=c++20 -O3 leaf.cpp -o "$work/leaf"
"$work/leaf" "$work/arms" > "$work/census"
sha256sum "$work/arms" "$work/census"
python leaf.py "$DRAT_TRIM" "$work/census" "$work/arms"
g++ -std=c++20 -O3 -DHAJOS_LEAF_AUDIT -fsanitize=undefined -fno-sanitize-recover=undefined leaf.cpp -o "$work/audit"
"$work/audit" "$work/arms2" > "$work/census2"
cmp "$work/arms" "$work/arms2"
cmp "$work/census" "$work/census2"
~~~

| LF file | SHA-256 |
|---|---|
| arms | e10dd52a710aa44d9c02065877e7621cd19e72cb95c30a66e2af61fa63dd272d |
| census | 177bfe1b63a196cfd2815d400d3c6e022cfe9c9bc6c8fcb3bf01fa5b09d8febe |

The [proof reader](../2026-12-13-hajos-four/proofs.py) checks the DIMACS digest for each named trace in the local archive and requires successful DRAT verification. Replay needs no SAT solver. To regenerate the archive add `--generate` with PySAT Glucose4 installed. Failure to verify any input or proof aborts the calculation.
