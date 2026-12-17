# Six boundary sites without isolated vertices

Use the [small boundary notation](FIVE.md). Suppose $|Z|=6$ and
every vertex of $Z$ has a neighbour in $Z$. The degree-nine
assumption on $Z$ is retained.

**Claim.** The degree-eight component $C$ is a triangle joined to
all of $Z$. The graph on $Z$ is the disjoint union of two cliques
of sizes $2+4$ or $3+3$. In any eight-colouring of $H-(C\cup Z)$,
the lists on each clique are identical, and the two lists are
complementary. In particular no vertex outside $C\cup Z$ touches
both cliques.

Write $a_z=|N_H(z)\cap C|\le8$. Every preliminary observation in
[section 1](FIVE.md#1-preliminary-facts) holds with six sites.
In particular a site touching some but not all noncut vertices
of a leaf clique has $a_z\le2$. Call the sites with $a_z\le2$
small, and write $i$ for their number. Then

$$ b=e(C,Z)\le 48-6i. $$

A partial site with $a_z=2$ is frozen and has exactly seven
neighbours in $H-C$. They use all seven other colours in every
colouring of $H-C$. None can change colour alone. In particular
all its neighbours in $Z$ are small, since a site with $a\ge3$
has at most six neighbours in $H-C$.

## 1. Large leaf cliques

Assume $C$ has more than one block. Leaves are cliques of order
at least three or odd cycles, since the internal minimum degree
is at least two. At a leaf clique with $t\ge5$ noncut vertices,
at least one of their $8-t$ exterior colours is supplied by
partial sites, by the cut-vertex argument of
[the preceding note](FIVE.md#2-excluding-several-blocks).
The sites supplying this colour partition the $t$ vertices into
ones and twos, and are independent. At least one supplies two,
since $t$ singleton sites and at least $7-t$ sites for the
other colours would require seven sites. This double contact
has a neighbour in $Z$. That neighbour is small and outside
the group. Hence $i\ge\lceil t/2\rceil+1$.

If two leaves have $t_1,t_2\ge5$, then also
$2i\ge t_1+t_2$ from their disjoint demands. The block formula gives
$$
 8+t_1(7-t_1)+t_2(7-t_2)\le b\le48-6i.
$$
The six pairs $5\le t_1\le t_2\le7$ all fail these conditions.
A leaf triangle or a leaf odd cycle cannot coexist with a large
leaf, since its noncut vertices each see every site in $Z$, using
up every small site's capacity. Finally a second leaf with three
or four noncut vertices in a clique contributes twelve to the
block formula. Thus $b\ge20+t(7-t)$, greater than 24 at $t=5,6$
and greater than 18 at $t=7$. This is again impossible by the
bound on $i$.

## 2. The other leaves

For a leaf clique with $t=2,3,4$ noncut vertices, each sees $8-t$
members of $Z$. Call a site full on this leaf if it sees all its
noncut vertices. For an odd cycle of length at least five all
six sites are full on its at least four noncut vertices.

In a pair of leaves with $t_1,t_2\in\{3,4\}$ the block sum gives
$b\ge32$, hence $i\le2$. A partial group needs at least two small
sites and consumes at least $t_j$ of their slots on its leaf.
The two leaves cannot both have partial sites. If one does, exactly
two sites supply one partial group, and neither can be full on the
other leaf. Thus the number of common full sites is at least
$(8-t_1)+(8-t_2)-1-4=11-t_1-t_2$. Each has $a_z\ge t_1+t_2\ge6$
so they form a clique by the preliminary observations. This requires
degree at least ten. If one leaf is a triangle or a longer odd cycle,
it already uses up any small sites, so again neither leaf can have
partial sites.

First consider two leaf cliques with $t_1,t_2\in\{2,3,4\}$.
They now have at least $10-t_1-t_2$ common full sites with
$a_z\ge t_1+t_2$. At $t_1+t_2\ge6$ they form a clique. For
$t_1+t_2=5$ the same conclusion follows by fixing a colouring
outside $C\cup Z$. Every site has $a_z\ge2$ from the leaf triangle,
so its list size is at least $a_z-1+d_Z(z)>d_Z(z)$. At a common
full site it is at least five. If two common full sites are
nonadjacent, prescribe a common colour and extend greedily on
$Z$. This gives a forbidden repetition. The same argument works
at $t_1+t_2=4$, except that all lists have size at least
$3+d_Z(z)$. Any nonadjacent pair must then have both degrees one.
If such a pair exists, one of its vertices has four nonneighbours, all
of degree one. Among those
four are two nonadjacent vertices. The resulting independent
triple would require three disjoint lists of size at least four.

Thus the common full sites form a clique in all cases. Since each
has degree at most nine, there are exactly $10-t_1-t_2$ of them
and their exterior neighbours in $H-C$ consist precisely of each
other. If either leaf has another contact outside this clique,
in an eight-colouring of $H-C$ give a common full site that
contact's colour. This is proper since the other common full
sites all differ from that contact. It produces a forbidden
repetition. Thus all contacts at both leaves must be common,
which forces $t_1=t_2=2$. But in this case the clique of six
sites permits only 24 edges to $C$ whereas the two leaf triangles
require at least $8+10+10=28$ by the block formula.

For a longer leaf odd cycle, all sites see at least four vertices
there. If the other leaf is a clique with $t=2,3,4$, its $8-t$
full sites have $a_z\ge4+t$, hence form a clique requiring degree
at least $4+t+(8-t)-1=11$. Two longer leaf cycles likewise
require all six sites to form a clique with at least eight
contacts each to $C$. This finishes the multiple-block case.

## 3. A single clique

Write $s=|C|$. Each of the $9-s$ exterior colours is provided by
one full site or a group of partial sites of the same colour
covering $C$ in ones and twos. At $s=4,5,6,7$ precisely one
group would have to be partial. Indeed there are six sites and
each partial group needs at least $\lceil s/2\rceil$ sites.
That group has $6-(8-s)=s-2$ sites, including a double contact.
It cannot see another site of its group or any full contact, a
contradiction. At $s=8$ all sites have the same colour, again
impossible.

Thus $s=3$ and all six sites are full. Fix any colouring outside
$C\cup Z$. The lists on $Z$ have size at least $2+d_Z(z)$.
Nonadjacent sites must have disjoint lists by prescribing a common
colour and extending greedily. In particular there is no independent
triple. For a nonedge $v w$ in $Z$, the $5-d_Z(v)$ nonneighbours
of $v$ form a clique. Hence
$$
 4-d_Z(v)\le d_Z(w)\le4-d_Z(v)
$$
where the upper bound is list disjointness. Thus the clique of
nonneighbours of $v$ has no edges out. The rest is a clique as
well, since an independent pair there would give an independent
triple. A nonedge exists since a complete $Z$ would give $K_9$
with $C$. Minimum degree one gives the two stated splits.

Lists of sites in opposite cliques have minimum sizes summing
to eight, hence are complementary and uniform on each clique.
A site touching both cliques outside $C\cup Z$ would have to
avoid both lists. This proves the claim.
