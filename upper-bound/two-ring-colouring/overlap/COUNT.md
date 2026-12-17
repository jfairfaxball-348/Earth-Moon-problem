# Counting overlaps at degree twelve

Use the [notation and sources](README.md). The first two lemmas use
criticality alone. All palettes have eleven colours.

## 1. A diamond forces two identical palettes

Suppose $a,b$ are adjacent degree-twelve vertices, and $v,w$ are
nonadjacent low vertices adjacent to both. Delete these four vertices
to get $E$. Put $B_a=N(a)\cap E$ and define $B_b$ similarly. In
**every** colouring of $E$, both nine-sets are rainbow and use the same
colours.

Indeed the four vertices each have a list of at least two colours.
If the tips $v,w$ have a common colour, assign it to both. Failure at
$a,b$ requires identical two-element lists there containing that
colour. If the tips have disjoint lists, try four distinct colours.
Only a three-set can violate Hall's condition, since the tip lists
together have size at least four. Such a triple contains $a,b$ with
identical two-element lists. In either case exactly nine distinct
colours are excluded at each of $a,b$, with identical excluded sets.

A vertex $u\in B_a-B_b$ has no legal single-vertex recolouring in $E$.
It would change the palette at $a$ while leaving the one at $b$ fixed.
If $u$ is low and sees neither tip then it has degree ten in $E$. Its
neighbours there use the ten other colours exactly once in every
colouring. Consequently none of those neighbours can change colour alone
either.

## 2. Only one pair may use a repeated edge at a given site

Take an independent set $T$ of low vertices. At some degree-twelve
vertex $a$ consider the edges $ab$ to other degree-twelve sites that
are used in a count. Each such edge has at most two common neighbours
in $T$. Suppose also that whenever $v\in T$ sees $a,b,c$ with $ab,ac$
counted, then $bc$ is present. We will apply this when the relevant
degree-twelve neighbours of $v$ form disjoint cliques.

**Claim.** All counted edges at $a$ with two common neighbours in $T$
have the same pair of common neighbours.

Fix $ab$ with pair $v,w$. Use the exterior $E$ of section 1.
Suppose $ac$ has a different pair. Every new tip $u$ outside $\{v,w\}$
misses $b$, since otherwise $ab$ has a third common neighbour in $T$.
So $u$ has the degree-ten property above. Its neighbour $c$ must see
all ten other colours in $E$.

If one tip is shared, $c$ sees $a,b$ and that tip, so its degree
in $E$ is at most nine. If neither is shared, call the new tips $u,u'$.
The three vertices $u,c,u'$ have distinct colours since they belong to
$B_a$. Vertex $c$ has degree at most eleven in $E$, so at least one
of the two tip colours occurs just once among its neighbours. Say this
is the colour at $u$. Exchange the colours of $u,c$ and give $u'$ the
old colour at $c$. These moves together are proper, by uniqueness at
$c$ and at both tips and nonadjacency of the tips. Now $B_a$ is no
longer rainbow. This proves the claim.

In particular no assumption that two entire cliques can be protected
simultaneously is needed.

## 3. What a neighbour identification preserves

At a low root $v$, delete $v$ and identify two nonadjacent neighbours.
The quotient has no eleven-colouring, since lifting would leave a colour
for $v$. Choose a 12-critical subgraph. It contains the merged site by
criticality. A choice **protects** specified neighbours of $v$ if they
are not terminals and survive in the critical subgraph. Every protected
degree-twelve neighbour becomes low and retains every edge left after
losing $v$. A protected low neighbour is impossible.

We use two settings.

* In the whole graph count, take a 12-critical $K_{10}$-free graph with
  a biplanar lift in which at most one vertex was split. This includes
  the unsplit biplanar case. Take $T$ to consist of unsplit low roots
  for which **each** nonedge in the neighbourhood has at least one
  spanning critical choice. Any one or two neighbours can be protected,
  since the other nine cannot form a clique with $v$. In particular
  no vertex in $T$ has a low neighbour. A path of length two in $N(v)$
  with middle site in $M$ has adjacent ends, since identifying them
  would force the middle site to lose two edges. Thus the $M$ neighbours
  form disjoint cliques. A high neighbour touching a clique sees it all.
* For the local count, $G$ is 12-critical and biplanar, $P=V-S$ has
  at least ten vertices and we restrict $L,M,R,Q$ to $P$, using degrees
  in $G$. Take $T=L$. Assume every $P$ site has at most five neighbours
  in $S$ and no addition of a clique of at most eight $P$ sites to $S$
  decreases its potential. Allow nonedges of $N(v)$ with both ends in
  $P$, and mixed nonedges whose $P$ end has at most four neighbours
  in $S$. Assume that for each allowed pair there is a critical choice
  retaining every $P$ vertex except $v$ and the terminals individually.
  Then the same shortcut through $M$ applies between two $P$ neighbours,
  and also for any allowed mixed nonedge. In particular $M$ still
  induces disjoint cliques inside $N(v)$. A site in $S\cap N(v)$ next to
  a member of such a clique sees each member with at most four
  neighbours in $S$. Members with five already have at least two
  neighbours outside $L\cup M$.

Here is the protection detail for the local count. Put
$a_0=|N(v)\cap P|\ge6$, $b_0=11-a_0$. If no allowed pair avoids
$t=1$ or 2 specified $P$ neighbours, the remaining $P$ neighbours with
$v$ form a clique of size $m=a_0+1-t\le8$. Each has at least $b_0$
neighbours in $S$, by the mixed-pair rule or by already having five.
But $22(\binom m2+mb_0)>130m$ except at $(a_0,t)=(9,2)$.
This would decrease the potential. Thus $L$ is independent. A failed
two-site protection leaves a seven-clique among the nine $P$ neighbours.
When $h=|N(v)\cap R|\le1$, there is only one such failed pair. Two
different seven-cliques overlap in at least five sites including an
$M$ site. Shortcutting makes their union a clique, impossible with $v$.
For $h\ge2$ the two $S$ contacts and $h$ high contacts will suffice alone.

In both settings count only edges inside the $M$ cliques that can be
protected together at the root. No counted edge can have three common
neighbours in $T$. At a root protecting this edge the other two roots
are nonadjacent, survive individually and stay low with all edges.
The two protected ends also become low. This would induce a diamond
on low vertices, contrary to Gallai's theorem. Section 2 therefore
applies to these counted edges. Crucially the upper limit of two counts
all common neighbours in $T$, including ones not using the edge for
payment.

## 4. Weights and their capacity

Pay each root from its neighbours. Each $R$ or $S$ contact pays 940.
In the whole graph take $S$ empty. Use disjoint cliques of $M$
neighbours at the root, with each internal edge protectable. An $M$
site in a selected clique of size $s$ pays the following, where $t$ is
its number of neighbours in $R\cup S$ capped at two. The whole graph
uses $R$ for all vertices of degree at least thirteen.

| $t\backslash s$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 or 1 | 0 | 0 | 89 | 303 | 326 | 337 | 348 | 423 |
| 2 | 0 | 140 | 250 | 304 | 326 | 337 | 348 | 423 |

At an $M$ site each selected size-$s$ occurrence uses one low root
and $s-1$ neighbours in $M$. Occurrences with disjoint sets of those
$M$ neighbours cost $s$ separate slots each. By section 2 only one
pair of occurrences can share any slots. For that pair use the larger
size $s$ for both payments and count at least $s+1$ slots. With $12-t$
slots, the maximum of the resulting relaxation is 1000, 978 and 1000
respectively for $t=0,1,2$. The verification enumerates all multisets
of single occurrences and either zero or one pair. Thus no $M$ site
pays more than 1000.

## 5. What reaches a root

Complete the two pages to triangulations, independently. In the split
case do this before undoing the split. Each unsplit root has its eleven
original spokes across the two pages, with distinct neighbour labels in
the original graph. Between cyclically successive original spokes on a
page count a gap if a new spoke intervenes, or the rim edge between
them is new. A page with no original spokes contributes no gaps. A lone
spoke contributes one gap. The sum of gaps over the chosen roots is
at most $2D_*$, where $D_*$ is the total number of added edges. Each
new edge accounts for at most two spoke ends or at most two opposite
corners. A spoke end in $T$ precludes an opposite charge at another
member of $T$ since the two original spokes there would include an
edge between independent roots.

Write $k=|N(v)\cap(R\cup S)|$, and let $g$ be the gaps at $v$. We
claim a receipt of at least $3643-1500g$. Four exceptional neighbours
already suffice. In the failed protection case of section 3 with $k<4$,
use the $7-h$ degree-twelve sites of the remaining seven-clique.
All its pairs are protectable. This suffices even using the first row.

Otherwise take the runs of $M$ sites in each rotation, broken at
exceptional sites and gaps. Each run is a clique by shortcutting. At
zero gaps a page is empty or has length at least three. Use splits
$0+11,3+8,4+7,5+6$. On each cycle every run sees both flanking sites
when there are two or more exceptional positions, or each member has
at least two $R\cup S$ neighbours anyway, by section 3. With zero or
one exceptional position the first row suffices. The minimum receipts
for $k=0,1,2,3$, discarding runs of length above eight, are respectively
3648, 3643, 3643, 3647. With $g>0$ use only the first row and at most
$1+g+k$ runs, since at least one circle was broken. The minima at
one and two gaps are 2147 and 1474. Three gaps need no check.

## 6. The sums

At a site of degree $12+q$ in $R$, let $B$ count its neighbours in
$T$. Across all these sites,
$$\sum (B-\lfloor(12+q)/2\rfloor)_+\le 2D_*.$$
Indeed mark the positions of original spokes to $T$ in the completed
rotations, using all copies of a split high site. In a circular word,
twice the number of marked positions is at most the length plus the
number of successive marked pairs. Such pairs need added rim edges by
independence. Summing the excess above the floor costs at most the
added spoke incidences at $R$ plus these added opposite incidences.
The two types use disjoint added edges, since the opposite charges use
edges with both ends in $T$. This gives the displayed inequality.
For $q\ge1$,
$940\lfloor(12+q)/2\rfloor\le1000+4643q$.
Consequently the total receipt is bounded by
$$
  3643|T|\le1000(|M|+|R|)+4643Q+940e(T,S)+4880D_* . \tag{1}
$$

For the whole graph put $d=12n-2e=|L|-Q$ and $b=|L|-|T|$.
Then (1) gives
$$1000n+3643b\ge4643d-4880D_* . \tag{2}$$
With no split, $D_*=D$ and $d=24+2D$, proving the all-order bound
on the front page. For a single split with all choices spanning,
$b\le1$ and $D_*=d/2-6$.

For the local count put $p=|P|$, $W=e(P,S)$,
$U=e(P-L,S)$ and $D_S=6|S|-12-e(G[S])$. Since
$|L|=W+2D-2D_S+Q$ and $e(T,S)=W-U$, (1) gives
$$1000p\ge3703 W-9286 D_S+940U+4406D. \tag{3}$$
This is the count used in [the proof](PROOF.md).
