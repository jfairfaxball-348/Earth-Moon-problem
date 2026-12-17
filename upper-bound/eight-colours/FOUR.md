# Alternatives after changing the omitted vertex

Use the last partition in [the five-choices argument](ESCAPE.md).
Thus $G$ is vertex-critical of chromatic number twelve, without a
nine-clique and of maximum degree at most twelve. First minimise
$e(A)$ over all partitions with three colours on $A$, eight on $B$
and one omitted vertex, then minimise $e(B)$. Let $H=G-A$, and let
$P$ consist of the omissions reachable inside $H$ by moving from a
fixed colouring of $B$. Write $F$ for the isolated triangle of $A$
seen by $x$.

## 1. If no other isolated triangle can be reached

Suppose all members of $P$ of degree nine in $H$ see the **same**
triangle $F$. Then

$$
 |P|\ge15,\qquad
 |U|\ge\max(5,|P|-10),\qquad U=\{v\in P:F\not\subseteq N_G(v)\}.
$$

Every member of $U$ has degree eight in $H$, all eight neighbours
there in $P$, and degree twelve in $G$ if $A$ has only one isolated
triangle. In that last case $G[U]$ is a Gallai forest.

For the order bound suppose $|P|\le14$. There is an eight-clique $K$
in $P$ by [section 2](ESCAPE.md#2-a-small-set-of-omissions-contains-an-eight-clique).
At least five of its vertices are in $U$ by [the overlap lemma](OVERLAP.md).
These have degree eight in $H$, and all their neighbours in $H$
belong to $P$ by the single moves. The other three have degree at
most nine there. Thus $K$ has at most eleven edges to the
$r=|P|-8$ other sites. As each of those has degree at least seven in
$P$, we need $r(8-r)\le11$. This excludes $2\le r\le6$. Zero is
impossible since a member of $K\cap U$ needs eight neighbours in $P$.

If $r=1$, its one vertex sees exactly seven sites in $K$ by the
nine-clique exclusion. Use the fixed lists from section 1 of the
five-choices argument. The two nonadjacent sites can repeat a colour
since each list has at least seven of eight colours. The seven common
neighbours now have at least six choices each. At least one of them
has seven remaining, since the members of $K\cap U$ have all their
neighbours in $P$ and hence full lists before the repeat. Hall
colours the seven, a contradiction.

The size bound for $U$ follows from the degree bound at $F$. If $F$
is the unique isolated triangle then a member of $U$ must have four
neighbours in $A$ by [section 4](ESCAPE.md#4-consequences-for-the-choice-of-partition).
For the Gallai assertion take any 9-critical subgraph of $H$. It
contains every reachable omission and all edges of $H$ at each
member of $U$ by minimum degree. Apply
[Gallai's low-vertex theorem](https://kostochk.web.illinois.edu/docs/accepted/dm-rs.pdf)
and restrict to $U$. In fact this last argument uses only degree
eight in $H$.

## 2. Four contacts on the three-colour side

Let $y\in U$ have four contacts to $A$, so $d_H(y)=8$. Fix any
three-colouring of $A$ and put $J=G[A+y]$. The graph $J$ needs four
colours, since $H-y$ takes eight. Starting at $y$, follow single
moves in $J$ with the three colours. Every reachable omission $w$
has degree at least three in $J$ and at most four. Indeed $J-w$
takes three colours, and the primary priority, applied with the
eight-coloured $H-y$ fixed, gives

$$
  e(J-w)\ge e(A)=e(J-y).
$$

One or more of the following occurs.

1. The vertex $y$ sees an isolated triangle of $A$ different from $F$.
2. There are two disjoint triangles in $A-F$ joined by an edge.
   Vertex $y$ sees the two non-bridge vertices of each.
3. There is a different reachable omission $w$ of degree four in
   $J$. Replacing $A$ by $A'=A-w+y$ keeps the primary minimum.
   Here $w$ has degree twelve in $G$ and eight in $G-A'$.
   With $A'$ fixed a further sequence of single moves on the
   eight-colour side reaches a vertex of degree nine there, so
   $A'$ again has an isolated triangle.

To verify the third assertion, $H-y$ is eight-colourable and $w$
needs at least eight neighbours there. This exhausts its degree.
The maximum degree of any reachable omission in $G-A'$ is nine
since it needs three contacts to $A'$. Some such omission must
have degree nine by the same Brooks argument as before. The
three-contact argument uses only the primary minimum on $e(A')$.

Suppose the third case does not occur. Take a 4-critical subgraph
$Q$ of $J$, minimal under vertex and edge deletion. It contains all
reachable omissions. At least two neighbours of $y$ are reachable
since its four neighbours use all three colours. Each reachable
vertex other than $y$ has degree three and can pass the omission to
every neighbour. Now $Q-y$ is connected by criticality. Indeed at a
cut vertex one can align the colours on the different sides. Thus
all of $Q-y$ is reachable and consists of degree-three vertices in
$J$, all their incident edges in $J$ belonging to $Q$.

If $d_Q(y)=3$, Brooks gives $Q=K_4$. The triangle $Q-y$ is isolated
in $A$, proving the first case. Otherwise put $L=Q-y$. By Gallai
its blocks are edges and odd cycles, excluding a four-clique by
criticality. It has minimum degree two, maximum degree three and
$3|L|-2e(L)=4$. In a connected block tree with $b$ bridges and
cycle lengths $s_1,\dots,s_m$, this last expression is
$3+b+\sum_j(s_j-3)$. Hence there is one bridge and every cycle
is a triangle. Two cycles cannot meet at a vertex by the degree
bound. Minimum degree two forces one triangle at each end of the
bridge. Neither triangle can be $F$, which is isolated in $A$.
This proves the second case.

## 3. A consequence independent of the order of the graph

Suppose the only triangle of $A$ is $F$, even counting triangles
that are not components. Then every one of the at least five
omissions in $U$ admits the third move, and **none sees any vertex
of $F$**. Indeed $w\notin F$ because a vertex of $F$ has at most
three neighbours in $J$. Also $y$ has at least three neighbours
in $A'$ and cannot lie in its isolated triangle. That triangle
must already have been present in $A$ and can only be $F$. So $F$
remains isolated, as claimed.

These are alternatives, not an exclusion of the maximum-degree-twelve
case. In particular the move in item 3 need not decrease the secondary
edge count, and nothing here prevents returning to a previously used
partition.
