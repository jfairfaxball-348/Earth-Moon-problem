# Eight reachable vertices of degree nine

**Proposed theorem.** Let $H$ be a graph without a nine-clique
that needs nine colours. Start with an eight-colouring of $H-x$
and follow all single moves. A single move takes a colour seen
only once by the omitted vertex, gives it that colour and leaves
the former owner uncoloured. Assume every reachable omission
has degree at most nine in $H$. Then **at least eight distinct
vertices of degree nine are reachable**, counting the start if
applicable. [Equality requires a seven-clique](EQUALITY.md)
among those eight. The [30-vertex graph](ATTAINMENT.md) attains
eight even with two planar layers.

There is no planarity hypothesis, no degree restriction outside
the reachable set, and no ambient twelve-chromatic graph is needed.
This is a mathematical draft. The application to a maximum
eight-colourable induced subgraph is given at the end.

## 1. Setup

As in [the two-clique argument](PAIRS.md#1-the-fixed-graph-and-its-palette),
write $D$ for the reachable omissions, $M$ for those of degree
nine, and call the others low. At each omission all eight colours
are present, so the low vertices have degree eight. All their
neighbours lie in $D$. At a degree-nine omission any exterior
neighbour in $H-D$ must have the repeated colour, so freezing
the original colours outside $D$ leaves lists of size at least
seven on $M$. Assume $|M|\le7$.

Pad $M$ to seven positions with formal isolated vertices having
the full eight-colour list. They have no contacts to low vertices.
All references to $M$ below include the padding. Let $J$ be the
graph on $M$ of pairs that can repeat a colour, namely the
complement of the graph induced there. Write $f=e(J)$. Then
$$
 \sum_C b(C)\le\sum_{z\in M}(9-d_M(z))=21+2f\le63,
 \qquad b(C)=e_H(C,M),
$$
where $C$ ranges over components induced by the low vertices.
An added position contributes nine to the right side only.
We may colour any matching of $J$ in pairs, with each other
position a singleton, and distinct colours on the groups.
Indeed pairs have lists of size at least six. Assign them first
and finish greedily. We may also use a single independent triple
of the original graph as a group, since it has at least five
available colours, and give the other four positions distinct
colours.

Each $C$ is a Gallai tree. A 9-critical subgraph of $H$ contains
every reachable omission and every edge incident with a low
vertex, by its minimum degree. Apply the
[low-vertex theorem](https://kostochk.web.illinois.edu/docs/accepted/dm-rs.pdf)
and restrict to these low vertices. The block formula gives
$$
 b(C)=8+\sum_{\text{blocks }B\text{ of }C}
        (8(|B|-1)-2e(B)).
$$
A clique adding $t$ vertices contributes $t(7-t)$, and a cycle of
odd length $s\ge5$ contributes $6s-8$.

## 2. Local tests that do not need two cliques

Recall [the list argument](BLOCKS.md#1-what-prevents-extension),
up to the point where two cliques are used. A colouring of $M$
that does not extend over a particular $C$ must satisfy both
conditions below, even before considering other components.

* At each vertex of $C$ all exterior colours seen are distinct.
* On the noncut vertices $L$ of any leaf block, the sets of
  exterior colours seen are the same. For a single block take
  $L=C$.

Each colour in this common palette comes either from a full site
seeing all of $L$, or from a group of partial sites whose contacts
partition $L$. Write $a_z=|N(z)\cap C|$. The existence of an
eight-colouring of $H-C$ and impossibility of extension imply
$a_z\le2$ at every partial site. If $a_z=2$, that site has no
edge to a high site $w$ with $a_w\ge3$. In fact changing the
partial site's colour alone would contradict a test. Its seven
neighbours in $H-C$ must therefore use all seven other colours
and none can change colour alone. A neighbour $w$ with at least
three contacts could do so.

**Two all-full exclusions.** A leaf clique with $t=|L|\ge3$
cannot have only full contacts. Its common exterior in $H-L$
is $R=X\cup\{c\}$, with $c$ the cut vertex and $X$ the $8-t$
high contacts. Fix the colours outside $R$ from a colouring of
$H-L$. As in [the leaf proof](BLOCKS.md#2-clique-leaves-with-at-least-three-noncut-vertices),
the lists on $R$ have size at least $t-1+d_R(z)$ and one more
at $c$. They exceed the degrees. A repeat would colour $L$,
so lists on an independent set of $R$ are pairwise disjoint
by prescribing a repeat and finishing $R$ greedily. Vertex $c$
has another block and misses some vertex of $X$. Extend this
nonedge to a maximal independent set $I$ in $R$. It dominates
$R-I$, hence the total list size on $I$ is at least
$$
 |R|+(t-2)|I|+1 \ \ge\ 9-t+2(t-2)+1=t+6>8.
$$
This is impossible. For a single clique of size $s\ge4$ with
only full contacts, take for $R$ its $9-s$ high neighbours.
There is a nonedge by the nine-clique exclusion. The same
argument with lists of size at least $s-1+d_R(z)$ gives a sum
at least $9-s+2(s-2)=s+5>8$.

## 3. Two disjoint missing pairs

Suppose $J$ has a matching of size two. Choose uniformly among
**all** such matchings and use five colours on $M$ in the
resulting groups. Any low component having a vertex of internal
degree at most two extends, since that vertex sees at least six
exterior sites. Thus consider only components of internal minimum
degree at least three. Their leaf blocks are cliques.

For a component to fail with just pairs and singletons, a partial
group must cover $L$ by two sets of size at most two. Combined
with the all-full exclusions, this leaves only the following.

* A single four-clique, with five exterior colours and $b(C)=20$.
* A tree with at least two leaf cliques, each with $t=3$ or $4$,
  requiring five or four exterior colours respectively. Each
  leaf contributes twelve, so $b(C)\ge32$.

Fix one leaf, or the whole single clique. Write $r$ for its
required number of exterior colours. In a failing matching the
number $j$ of partial pairs is determined by the set of sites
touching $L$. Its size is $r+j$. We have $1\le j\le2$, with
$r-j$ full sites. Fix one partial site $z$ seeing two vertices
of $L$. Such a site exists since $|L|\ge3$, and its choice
depends only on the contacts.

Every full site misses $z$ in $H$ by section 2. For each full
site $w$ not already in the other matched pair, replace the pair
of $z$ by $zw$. The new matching gives a repeat at a noncut
vertex, so it passes the test for this component. These images
are all distinct even across the failing matchings. To invert,
locate the pair of $z$ and retain the other pair. If $j=1$,
the original partner is the only other partial site. If $j=2$,
the retained pair accounts for two of the four partial sites,
again determining the original partner.

For $j=1$ the other pair uses at most one full site, since two
would give a repeat. For $j=2$ it uses none. Thus there are at
least $r-2$ images per failure. The fraction of failing matchings
is at most $1/(r-1)$, at most $1/4$ for a single four-clique
and at most $1/3$ for the other case. With budget 63 there are
at most three single four-cliques, or one larger case and at
most one single four-clique. The sum of failure bounds is below
one. Some matching therefore permits extension everywhere.

## 4. No two disjoint missing pairs

All edges of $J$ now intersect pairwise. Thus $J$ is empty, a
triangle with isolated vertices, or a star with isolated vertices.

**Triangle.** Use the three vertices of the triangle as one
colour group. As above only components of minimum degree at least
three need attention. The budget is 27, below the minimum
$8+2\cdot10$ for a tree with multiple blocks and such minimum
degree, provided the contributing leaves have $t\le5$. More
directly, a partial group can cover at most six vertices, and
a leaf with $t=6$ would require all three partial sites to see
two each. Each is adjacent in $H$ to the full contact for the
other exterior colour, which is impossible. A leaf with $t=7$
has no possible partial group. Hence the contributing leaves
each cost at least ten. For a single clique of size at least
four a partial triple must have a double contact. It would need
another full contact for the other colours, impossible for the
same reason. At order seven or eight the triple cannot cover the
clique at all. This contradicts failure.

**Nonempty star.** The centre is denoted by $z$. The other six
positions form a clique in $H$, so they have at most four contacts
each to the low vertices. Use one pair from the star, giving six
colours. Any vertex of internal degree one now suffices to extend.
The budget is at most 33.

A single long odd cycle would need at least five contacts at
some site other than $z$, since partial pairs cannot cover five.
A long leaf cycle would cost at least 22 in the block sum and
some other leaf at least ten, in addition to the initial eight.
Here clique leaves with $t\ge5$ are impossible by section 2 and
the size of a partial pair. A single clique of size four would
need two double partial sites. They cannot both miss all four
full sites, since at least one double site and at least three
full ones are in the six-clique. Larger single cliques cannot
use a partial pair.

A single triangle costs 18. If its contacts are all full, its
six sites cannot be the six-clique by the nine-clique exclusion.
They include the centre, so at most one choice of partner for
$z$ misses this six-set. If it has partial contacts, the pair
of partial sites is specified and only that pair can fail.

A multiblock component still at risk costs at least 28. It has
just two leaves. It cannot have a leaf with $t=3,4$ together
with a leaf triangle. The former requires a partial pair, both
sites having at most two contacts to the component. On a leaf
triangle with six full sites each uses two contacts, leaving
at most one site for the required partial pair. With a partial
pair on the leaf triangle, all seven sites are used, leaving
none for a double contact on the other leaf. Two leaves with
$t=3,4$ are also impossible. On each the double partial site
must be $z$ since it misses the full sites, and cannot use two
contacts on each leaf.

This leaves two leaf triangles. A partial pair on either
specifies the only pair that can fail. A full six-set including
$z$ allows at most one failing choice as before. If both are
full and both omit $z$, the two leaves use 24 slots of the six
sites, the maximum possible. The two leaves must share their
cut vertex, since there is no room for an intervening positive
block contribution ($28+6>33$) and an eight-clique would give
degree at least $7+2>8$ at that vertex. The cut vertex needs
four more neighbours, impossible with only $z$ available.

At most one of the single triangle and multiblock cases can be
present, by the budget. When $f\ge2$ we can therefore choose a
pair that works. At $f=1$ the budget is 23, ruling out the
multiblock case. A partial pair on a single triangle requires
a double site missing five full sites, impossible. For six full
contacts the six-set contains a nonedge by the nine-clique
exclusion, so the unique pair works.

**Empty graph.** Now $M$ is a seven-clique. Use seven distinct
colours. No partial contacts can obstruct extension. A singleton
would need eight sites, a single edge or triangle would give a
nine-clique, and larger single cliques were excluded in section 2.
A long cycle needs more contacts at each of six sites than the
three available. The budget is 21. A multiblock component can
have only two leaves, both edges, since every other possible
leaf contributes at least ten and every edge contributes six.
Any further blocks must be eight-cliques. Two such blocks cannot
meet and no further edge block is affordable. Thus $C$ is a
three-vertex path or an eight-clique with two pendant edges at
different vertices. Both pendant vertices must receive the one
unused colour. On a path the centre sees a repeat, so extends.
In the second case the eight-clique now has eight lists of size
seven. The two attachment sites miss the unused colour, and the
other six miss colours on $M$. Their union therefore has size
eight, and Hall finishes the clique.

All cases give an eight-colouring of $H$, proving the assertion.

## 5. Application with no bound on the ambient maximum degree

Let $G$ have no nine-clique. Choose a largest eight-colourable
induced set $B$, then minimise its number of edges. Whenever
$x\notin B$ has exactly nine neighbours in $B$, put $H=G[B+x]$.
Then $H$ needs nine colours and any reachable omission $v$
satisfies $d_H(v)\le9$, by comparing $e(H-v)$ with $e(B)$.
The theorem gives at least eight choices of $v$ including $x$
for which $H-v$ attains both original priorities, starting from
**any** fixed colouring of $B$.

With the [two further priorities](README.md) and $x$ in an
ordinary four-clique outside $B$, all eight choices are ordinary
degree-twelve vertices making a new ordinary four-clique.
This follows by the same priority comparison as for a direct
exchange. The changes can require more than a single transfer.
