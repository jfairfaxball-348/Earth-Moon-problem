# Degree-eight components with a small boundary

**Proposition.** Suppose $H$ is a finite simple graph needing nine
colours, with no nine-clique. Let $C$ be a component of its induced
subgraph of degree-eight vertices, and suppose $H-v$ takes eight
colours for some $v\in C$. Assume all vertices in
$Z=N_H(C)-C$ have degree nine in $H$.

If $|Z|\le5$, then $C$ is a clique. The following table gives
necessary conditions. A full contact sees all of $C$.

| $\lvert Z\rvert$ | $\lvert C\rvert$ | Numbers of neighbours in $C$ at the boundary | Edges allowed within $Z$ |
| --- | --- | --- | --- |
| 4 | 8 | 2,2,2,2 | None |
| 5 | 6 | 6,6,2,2,2 | Only the edge between the two full contacts, which is required |
| 5 | 7 | 7,2,2,2,1 | At most the edge between the full contact and the one with a single neighbour in $C$ |
| 5 | 8 | 2,2,2,1,1 | None |

In particular **two edges in the boundary force at least six boundary
vertices**. The result applies to any degree-eight component reached
by a single move of the omission in the
[triangle argument](TRIANGLES.md). It does not require planarity.

## 1. Preliminary facts

Each vertex of $C$ can pass the omission to any neighbour. Consequently
all vertices of $C\cup Z$ occur in any 9-critical subgraph $Q$ of $H$,
and all edges at $C$ occur there. Thus $C$ is a Gallai tree, by
[the low-vertex theorem](https://kostochk.web.illinois.edu/docs/accepted/dm-rs.pdf).
If $|Z|\le5$, the degree excess above eight on $C\cup Z$ in $Q$ is
at most five, and [Dirac's bound](https://kostochk.web.illinois.edu/docs/2000/dm1998Stieb.pdf)
forces a further vertex. The [separator inequality](../mixed-cuts/README.md)
requires $|Z|\ge4$. At four the [earlier argument](BOUNDARY.md)
gives the first row. Its proof after establishing the degree
conditions uses only the hypotheses here. Assume henceforth $|Z|=5$.

Write $a_z=|N_H(z)\cap C|$ for $z\in Z$. Fix any eight-colouring of
$H-C$. At each vertex of $C$ the colours of its neighbours outside
$C$ are distinct. Otherwise the lists on $C$ have size at least
the internal degree and one strictly larger. Colour towards that
vertex along a spanning tree to finish.

Suppose $P$ is the set of noncut vertices in a leaf clique block
of $C$, or is all of $C$ when $C$ is a clique. In either case
the sets of colours used by neighbours in $Z$ are identical at
every vertex of $P$. For a single clique this follows by Hall.
For a leaf block with $t=|P|$ and cut vertex $c$, colour $C-P$
towards $c$, finishing at $c$, which has neighbours still uncoloured.
The lists on $P$ had size $t$ before removing the colour of $c$.
Failure on this clique requires identical lists of size $t-1$
after removal, hence identical lists before removal.

We use three consequences.

* If $z$ sees some but not all of $P$, it cannot be recoloured
  alone in $H-C$. This would change one of these colour sets or
  give a repeated colour, leaving another set unchanged. Thus
  $z$ has at least seven neighbours in $H-C$, and **$a_z\le2$**
  even counting contacts in other blocks.
* If two boundary vertices touching the same member of $C$ have
  $a_z+a_{z'}\ge11$, they are adjacent. Otherwise each has at least
  $a_z-1$ or $a_{z'}-1$ choices with the rest of $H-C$ fixed, and
  the two lists intersect. Giving them the same colour is impossible.
* At a leaf with $t\ge5$, a site $z\in Z$ seeing all of $P$ must
  see $c$. In a colouring of $H-P$, vertices $c,z$ have at least
  $t,t-1$ choices with the rest fixed. If they are nonadjacent
  they can repeat a colour. The clique $P$ then has lists of size
  at least $t$ and can be coloured.

## 2. Excluding several blocks

Let $b=e(C,Z)$. Summing block contributions gives
$$
 b=8|C|-2e(C)
 =8+\sum_{\text{blocks }D}\big(8(|D|-1)-2e(D)\big).
$$
Each term is nonnegative, with $(s-1)(8-s)$ for a clique of
size $s$. Since every vertex has degree at least three in $C$,
if there is more than one block, there are at least two leaf
cliques of sizes four through eight.

At a leaf with $t$ noncut vertices each of these sees $8-t$
members of $Z$. For $t\ge5$, the cut vertex already sees $t$
members of the leaf and at least one vertex in a different block.
It can therefore see at most $7-t$ members of $Z$. By the third
consequence above at least one of the $8-t$ contacts at each
noncut vertex must be partial on $P$. Thus this leaf needs at
least $t$ incidences at sites with $a_z\le2$.

Two such large leaves would need at least ten of those incidences.
If the demand exceeds ten this is impossible, and if it is ten,
both have $t=5$ and all five sites have $a_z\le2$. The block
formula gives $b\ge8+10+10>10$. With just one large leaf and
another leaf having $t=3$ or $4$, the latter contributes twelve
to the block sum. For $t=5$ or $6$ at the large leaf, at least
three sites have $a_z\le2$, giving $b\le24$ while
$b\ge8+6+12=26$. At $t=7$ at least four such sites are needed,
giving $b\le17$ while $b\ge20$.

It remains to consider two leaves with $t=3$ or $4$.
Now $b\ge32$, so at most one site has $a_z\le2$, since
$2+2+3\cdot9=31$. There are no partial contacts on either leaf.
Indeed if its sets of contacts differed, equal cardinality would
give at least two partial sites. The two leaves have respectively
$8-t_1$ and $8-t_2$ full contacts on their noncut vertices.
At least $11-t_1-t_2$ of these are common to both.
Each common site has $a_z\ge t_1+t_2\ge6$, so these sites form
a clique by the second consequence. Their degrees are at least
$t_1+t_2+(11-t_1-t_2)-1=10$, impossible. This proves that $C$
is a single clique.

## 3. The clique calculation

Write $s=|C|$. The minimum degree in $C$ gives $4\le s\le8$.
Each vertex sees $9-s$ distinct colours from $Z$, the same set
everywhere. Every full contact accounts for one such colour.
For each remaining colour the partial contacts of that colour
partition $C$, each covering at most two vertices, so they use
at least $\lceil s/2\rceil$ different sites.

For $s=4$ all five sites are full and must always have distinct
colours. Fix a colouring outside $C\cup Z$. At $z\in Z$ the
list has size at least $3+d_Z(z)$. For a nonadjacent pair of $Z$
these lists must be disjoint. A common colour could be given
to both and extended greedily on $Z$. Therefore every nonadjacent
pair has degree sum at most two in $Z$. A vertex of degree at
least three must be universal. If there is a universal vertex
then every degree is at least one. Every vertex of degree at
least two is then universal as well, giving either a complete
graph, forbidden by $K_9$, or a star. In a star three leaves have
pairwise disjoint lists of size at least four, impossible. Without
a universal vertex, a degree-two vertex must have two isolated
nonneighbours, both with lists disjoint from its list of size
at least five and from each other, impossible. Finally a graph
of maximum degree one on five vertices has three independent
vertices with pairwise disjoint lists of size at least three.

For $s=5$ four full contacts leave no room for another site, and
replacing one by at least three partial sites would require six.
For $s=6$ there must be two full contacts and three partials
of the same colour, each covering two vertices. The full contacts
are adjacent by the second consequence. A partial with two
contacts has degree seven in $H-C$. All seven other colours
occur once in its neighbourhood, in every colouring, since the
partial itself cannot change colour. So none of those neighbours
can change colour alone. This excludes adjacency to a full
contact, which can change colour since $a_z\ge6$. For $s=7$
there must be one full contact and four partials of the same
colour. Three cover two vertices and again cannot see the full
contact. At $s=8$ all five partials have the same colour. This
gives the table.
