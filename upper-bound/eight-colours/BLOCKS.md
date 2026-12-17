# Low components with a boundary in two cliques

This proves the table in [section 3 of the two-triangle argument](PAIRS.md#3-the-components-to-satisfy).
Use the notation of that argument. In particular $H$ needs nine
colours, every low vertex has degree eight in $H$, and all its
neighbours outside its low component $C$ belong to $M=P\cup Q$.
Both $P$ and $Q$ are cliques of size at most five. Write
$a_z=|N_H(z)\cap C|$ at $z\in M$. Each such $z$ has degree nine
in $H$. We call these the high vertices in this note.

## 1. What prevents extension

There is an eight-colouring of $H-C$, since an omission can reach
$C$. Take **any** such colouring. Delete colours seen outside $C$
from the lists at vertices of $C$. Each remaining list has size
at least the degree in $C$. If one is strictly larger, greedily
colour towards it on a spanning tree, finishing there. Thus every
vertex of $C$ must see distinct colours outside $C$.

By the Gallai tree property the blocks are cliques or odd cycles.
In a leaf block let $L$ consist of the noncut vertices and write
$c$ for its cut vertex. If $C$ has only one block take $L=C$.
Every vertex of $L$ sees **the same set of colours** outside $C$.

* On a single clique this follows from Hall's theorem. In a leaf
  clique with $t=|L|$ colour $C-L$ towards $c$, which has at least
  $t$ uncoloured neighbours. The lists on $L$ had size $t$ before
  removing the colour of $c$. Failure to colour the remaining
  clique requires identical lists of size $t-1$ afterwards, hence
  all were identical before.
* On a single odd cycle unequal consecutive two-lists suffice to
  colour it. Begin at one with a colour absent at the other and
  finish at the other. In a leaf cycle colour towards $c$ as above,
  keeping at least two choices at $c$. From either choice, follow
  the path through $L$ towards the other neighbour of $c$. At each
  step the preceding colour must be in the next two-list. Otherwise
  both colours remain possible at that vertex, and then at each
  subsequent vertex of the path before imposing the final edge to
  $c$. This would permit an extension. So the two choices at $c$
  force those same two colours in the first list, and then in every
  list on the path by induction.

These tests also work constructively once colours have been given
to $M$. A repeated exterior colour at a vertex of $C$, or two
different exterior palettes on $L$, suffices to colour $C$ without
any reference to other components.

A site in $M$ touching $L$ is **full** on $L$ if it sees all of
$L$, and **partial** otherwise. A partial site $z$ cannot change
colour alone in any eight-colouring of $H-C$. That change would
cause a repetition or distinguish the palettes on $L$. Thus
$a_z\le2$, counting contacts in all of $C$. At $a_z=2$ its seven
neighbours in $H-C$ must have all seven other colours. No such
neighbour can change colour alone. In particular $z$ cannot be
adjacent to any high site $w$ with $a_w\ge3$, since $w$ has at
most six neighbours in $H-C$.

For each colour in the common exterior palette, the sites of that
colour touching $L$ partition $L$ by their contacts. There are
at most two such sites since $M$ is covered by two cliques. Thus
each colour is supplied by one full contact or by two partial
contacts in opposite cliques, each covering at most two vertices.
In particular partial contacts are impossible at $|L|\ge5$.

## 2. Clique leaves with at least three noncut vertices

Suppose first that a leaf clique with $t=|L|\ge3$ has only full
contacts. Its noncut vertices have the common neighbourhood
$R=X\cup\{c\}$ outside $L$, with $X\subseteq M$ of size $8-t$.
In any eight-colouring of $H-L$, which exists by omitting a vertex
of $L$, all of $R$ must have different colours. A repeat would
leave at least $t$ colours for $L$.

Fix the colours outside $L\cup R$. The available lists on $R$
have sizes at least
$$
 t-1+d_R(z)\quad(z\in X),\qquad t+d_R(c)\quad\text{at }c.
$$
They exceed the degrees in $R$, so a common colour on a nonedge
can be prescribed and the rest coloured greedily. Consequently
lists on any independent set in $R$ must be pairwise disjoint.

Vertex $c$ misses at least one member of $X$, since it has a
neighbour in another block. If it misses two nonadjacent sites
$u,w$, those sites lie in opposite cliques and have degree sum
at least $|X|-2=6-t$ in $R$. The lists on $c,u,w$ have total size
at least $3t-2+6-t=2t+4>8$. Thus the sites missed by $c$ form
a clique. For any missed site $u$ we now have
$d_R(c)+d_R(u)\ge |X|-1=7-t$, so their two lists have total
size at least $2t-1+7-t=t+6>8$. This rules out all-full leaves
in this range.

There can be no leaf clique with $t\ge5$. At $t=4$ a partial
pair covers two vertices each. Neither can be adjacent to a
full contact by section 1, and together they meet both cliques.
Thus all four exterior colours would require partial pairs.
These eight sites have exhausted their two contacts to $C$ on
this leaf. Only two more sites are available, whereas every
other leaf needs at least four sites, since larger clique leaves
were excluded. So $t=4$ is impossible too. At $t=3$ there must
be a partial site.

## 3. Longer odd cycles

A single cycle of length at least five, or a leaf cycle of that
length, requires six exterior colours. Even at $|L|=4$ there
cannot be a partial pair. Both sites would have two contacts and
exclude full sites as before, requiring twelve sites. Thus there
are six full sites $X$, with $a_z\ge4$ for each.

Fix a colouring outside $C\cup X$ inherited from $H-C$. The
lists on $X$ have size at least $a_z-1+d_X(z)$, exceeding the
internal degrees. A nonedge has degree sum at least four in $X$
by the two cliques. Its lists overlap, giving a forbidden repeat
by greedy completion. Hence $X$ is a clique, leaving at most four
contacts per site. This forces $|L|=4$ and all six sites are
saturated. They meet both cliques, so $M=X$ since each further
site would touch one of them. The block formula gives at least
$8+(6\cdot5-8)=30$ edges to $M$, greater than the 24 available.

## 4. Single cliques

Let $s=|C|\ge3$. When all contacts are full, $X=N_H(C)-C$ has
size $9-s$. As above its available lists have sizes at least
$s-1+d_X(z)$. A nonedge has degree sum at least $|X|-2=7-s$.
At $s\ge4$ the list sizes therefore sum to at least $s+5>8$,
so $X$ is a clique. This would give a nine-clique with $C$.
Thus $s\ge5$ is excluded. For $s=4$ there must be a partial
pair, both sites with two contacts, excluding all full sites.
Five partial pairs use all ten sites. Using at least six colours
on $M$ therefore permits extension.

For $s=3$ a partial pair has a double and a single contact. The
double cannot see any full contact. If any full contact exists,
all full contacts and all the single members of partial pairs
must therefore lie on one side. This would put six sites in a
clique of size at most five. If all contacts are partial we
need twelve sites. Hence all six contacts are full.

Some nonedge of $X$ exists by the nine-clique exclusion. Now
the two list sizes on a nonedge sum to at least eight, and
equality is required by disjointness. Both endpoints have no
cross edges in $X$. Repeating across their nonedges gives two
anticomplete cliques $X\cap P,X\cap Q$ with uniform complementary
lists. No vertex outside $C\cup X$ can touch both cliques,
since its fixed colour would have to be absent from both lists.
Thus even in $M$ a clique containing a vertex of $X$ stays
within one side. Outside $X$ at most four sites remain. This
proves $h\le5$. The six-set $X$ is the required mark.

## 5. Choosing one test per remaining component

For a singleton mark its eight neighbours. If any vertex has
degree one in $C$, mark its seven high neighbours. In the latter
case the edge block already contributes six to the block formula,
giving $b(C)\ge14$.

The remaining case has at least two leaf blocks. Each is a clique
with two or three noncut vertices, contributing at least ten to
the block formula. Thus $b(C)\ge28$. If a leaf has a partial site,
leave that site unpaired and use a distinct colour for every
matching group. A colour unique on $M$ at this site distinguishes
the exterior palettes of two noncut vertices on that leaf.

Otherwise all leaves are triangles with two noncut vertices
and six common high contacts. If a six-set contains a nonedge,
prescribe that pair. To see that such a nonedge exists, suppose
two leaves have contact sets $X,Y$ which are both cliques.
They overlap since $|M|\le10$. A common site sees four noncut
vertices and at least $|X\cup Y|-1$ high sites. Its degree of
nine forces $X=Y$. These six high vertices are saturated and meet
both sides, hence again $M=X$. They allow at most 24 incidences,
contradicting $b(C)\ge28$. This finishes the table.
