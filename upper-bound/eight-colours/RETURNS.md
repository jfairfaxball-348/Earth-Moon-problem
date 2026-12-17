# Restrictions on a return to the same triangle

**Historical subcase.** The later [two-triangle argument](TRIANGLES.md)
rules out the one-triangle hypothesis used here for these minima.
The local list arguments below are retained for reference.

Continue with [the three-colour side](FOUR.md). Suppose every
partition attaining the primary minimum of $e(A)$ has just one
triangle in $A$, counting even those that are not components.
The same hypothesis restricted to partitions with the chosen size
of $A$ suffices. We derive necessary conditions for this branch.

Each of the at least five vertices $y\in U$ misses $F$ entirely.
Consider $J=G[A+y]$, with $y$ initially omitted, and follow the
single moves in the three colours. Let $W$ be the reachable omissions
of degree four in $J$, including $y$. Let $L$ be the reachable
omissions of degree three. These are the only possible degrees, by
[section 2](FOUR.md#2-four-contacts-on-the-three-colour-side).
Then

* **$|W|\ge3$** from every initial three-colouring of $A$.
* For each $w\in W-y$, replacing $A$ by $A-w+y$ preserves its
  primary minimum. In $G[U]$, every neighbour of $w$ other than
  $y$ is adjacent to $y$. Such a neighbour has no edge to any
  vertex of $U-y$ that sees $y$ but misses $w$.

Thus in the absence of another triangle there are at least two
other choices on the three-colour side for each of the five or
more omissions on the eight-colour side. The choices for distinct
omissions may overlap.

## Two choices would let us colour the graph

By [the earlier alternatives](FOUR.md), $W$ contains at least
two vertices. Suppose $W=\{y,w\}$. All moves are disjoint from
$F$ since $F$ is isolated in $J$. Both $J-y$ and $J-w$ attain
the minimum with $F$ still isolated. Therefore any triangle of
$J-F$ contains both $y,w$.

In a 4-critical subgraph of $J$, every reachable vertex is present
and every edge incident to $L$ is present. Thus $G[L]$ is a
Gallai forest by the low-vertex theorem. Each vertex of $L$ can
pass the omission to any neighbour, so all its neighbours are
in $L\cup W$. The blocks in $L$ are edges and odd cycles of
length at least five. Each vertex has at least one neighbour in
$L$ since it has degree three and $|W|=2$.

Keep the original colours outside $L\cup W$. Each member of $W$
has at least two available colours. As in the
[eight-colour argument](ESCAPE.md#1-lists-left-by-the-fixed-exterior),
at an omission the only colour that can occur on a fixed exterior
neighbour is the unique repeated one. Give $y,w$ **distinct**
available colours. The remaining lists on $L$ have size at least
the degree in $L$.

We show each component of $L$ can be coloured.

* A degree-one vertex in $L$ sees both $y,w$. Its neighbour in
  $L$ sees neither. Otherwise there is a triangle missing a member
  of $W$. In a tree component, each leaf therefore has a neighbour
  of degree three in the tree. There are two more leaves than
  degree-three vertices, so two leaves have the same neighbour.
  Give these leaves the common third colour. Delete them, forbidding
  that colour at their neighbour. Its list now strictly exceeds
  its remaining degree. Colour towards it along a spanning tree,
  finishing there.
* In a component with cycles, the same colouring argument works
  if two leaves share a neighbour. Otherwise choose an end cycle
  in the minimal subtree of the block tree linking the cycle blocks,
  or the sole cycle if there is just one. At most one cycle vertex
  leads towards another cycle. Each of the other vertices either
  sees a member of $W$ or has an attached leaf. Indeed any tree
  leading away from the cycles cannot branch. A last branch would
  give two leaves with the same neighbour, since a leaf cannot be
  next to a degree-two vertex. For the same reason a path from the
  cycle to a leaf has length one.
* At least one of these cycle vertices must see a member of $W$.
  Otherwise at least four attached leaves already use eight edges
  to $W$. With only one cycle there are at least five leaves, and
  with more cycles the other end cycle also requires contacts.
  Colour everything outside the chosen cycle towards it along a
  forest. The cycle retains lists of size at least two. Among the
  at least four consecutive vertices not leading to another cycle,
  the lists differ. An attached leaf forbids the third colour,
  while a contact to $W$ forbids one of the first two. If all
  are contacts to $W$, consecutive ones differ by the triangle
  restriction. Start at one of two consecutive unequal lists with
  a colour absent at the other, and finish at the other to colour
  the cycle.

This colours $J$, a contradiction. Therefore $|W|\ge3$.

## Contacts between the two sides

Take $w\in W-y$ and let $A'=A-w+y$ and $H'=G-A'$. The new omitted
vertex $w$ has degree eight in $H'$ by the earlier alternatives.
It can pass the omission to every neighbour there. In particular
consider a neighbour $v$ of $w$ in $U-y$. If $v$ missed $y$, it
would have degree nine in $H'$ and would see an isolated triangle
in $A'$ by the primary minimum. The only triangle is $F$, which
$v$ misses. Thus $v$ sees $y$ and has degree eight in $H'$.

Vertex $v$ in turn can pass the omission to every neighbour in $H'$.
A vertex of $U-y$ adjacent to $y$ but not to $w$ has degree seven
in $H'$. Such a vertex cannot receive the omission, since the eight
colours would then suffice. This proves the second restriction.
These restrictions leave open the possibility of cycles of exchanges.
