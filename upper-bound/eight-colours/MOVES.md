# Moving to a different triangle

Continue with the [partition and notation](TRIANGLES.md). Choose
$A,B,x$ minimising $e(A)$, then the number $k$ of triangle
components of $A$, then $e(B)$. The previous argument gives $k\ge2$.
Write $T$ for the four-clique containing the omitted vertex, and
$A_0$ for the rest of the three-coloured side. The $k-1$ triangle
components of $A_0$ are possible destinations. Fix **any** proper
eight-colouring of $B$.

For a start $x\in T$, use $H_x=G[B+x]$ and $A_x=A_0\cup(T-x)$.
Follow single moves in $H_x$ starting at $x$. At an omitted
vertex, transfer to it a neighbour's colour that occurs just once
on its neighbours, leaving that neighbour omitted. A move to a
different triangle succeeds upon reaching an omitted vertex $z$ of
degree nine in $H_x$ whose three remaining neighbours form a
triangle component $E$ of $A_0$. Then $E+z$ is the new four-clique,
and $T-x$ is an isolated triangle. All priorities are retained since
$A_x$ does not change and $d_{H_x}(z)=d_{H_x}(x)$. Call a move to
another triangle direct if it takes just one step.

**Proposed result.**

* At least two of the four starting vertices admit a move to a
  different triangle with all intermediate omissions of degree
  eight. This includes direct moves.
* If $k=2$, all four starts admit such moves to the other triangle.
  At least one of the four requires more than one step.
* More generally, a start without such a path forces at least
  four direct moves from other starts, going to at least two
  distinct destinations.

Here a degree-eight omission refers to degree in the **fixed**
graph $H_x$. There is no assertion that a long sequence between
triangles must avoid returning to an earlier triangle.

## 1. A destination accepts at most three direct moves

If $z$ gives a direct move from $w\in T$ to $E$, then $d_B(z)=8$
and its remaining four neighbours are exactly $w$ and the three
vertices of $E$. It is single at $w$. Thus it cannot give a
direct move from another start.

Every $u\in E$ sees all eight colours on $B$. Otherwise put $u$
into $B$, leave the original omission unchanged and decrease $e(A)$.
If $z$ were single at $u$, we could put both $u,w$ into $B-z$ in
its colour and omit $z$, decreasing $e(A_w)$ again. Consequently
each direct move to $E$ uses a repeated incidence at each $u$.
There are ten neighbours in $B$ at $u$ since $E+z$ can serve as the
active four-clique. Equivalently, we may transfer the omission from
$z$ to $u$ with the same eight-coloured set, and section 1 of the
partition proof gives degree twelve at $u$.

If there are three or more direct moves to $E$, two must use the
same colour $c$, since only two excess colour occurrences are
available at $u$. Call these neighbours $z,z'$, from distinct
starts $w,w'$. The colour $c$ must occur **three times** at every
$u\in E$. Otherwise transfer from $z$ to $w$, placing $w$ in
the eight-coloured set instead of $z$. Now $E+z$ is active and
we may omit $u$ with this new eight-coloured set. Vertex $z'$ is
single at $u$ since $u$ misses $w$. Transfer from $z'$ to $u$.
The new omission $z'$ has degree nine on the eight-colour side
including itself. Indeed it missed both $w$ and $z$ and gained
$u$. Its remaining neighbours are the two other members of $E$
and $w'$. These do not form a triangle, contradicting section 1
of [the partition proof](TRIANGLES.md).

Thus the three occurrences of $c$ use all repetitions at $u$.
There are at most three direct moves to $E$ and, if three, they
all use $c$.

## 2. A failed start forces two direct moves at a missed vertex

Say a start succeeds if it admits either a direct move to a
destination or one whose intermediate omissions all have degree
eight in $H_x$. Fix a start $x$ that does not succeed. Suppose
$y$ is single at $x$ and misses $w\in T-x$. It is reachable
and has degree eight in $H_x$. Indeed at degree nine it would
see some triangle component of $A_x$, necessarily a destination.

Take the component $C$ of $y$ in the graph induced by the vertices
of degree eight in $H_x$ missing $w$. Every vertex in it can receive
the omission, since all neighbours at a degree-eight omission
are single. The same holds for its boundary $Z$ in $H_x$, by
taking the last step from $C$. Thus each boundary vertex has degree
at most nine there. Every boundary vertex sees $w$, since a miss
of degree eight belongs to $C$ and a miss of degree nine would
give success. Note $x\in Z$.

A member $z\in Z-x$ single at $w$ must yield a direct move from $w$
to a destination. Indeed $d_B(z)=7$ would let the omission travel
from $w$ through $z$ and into $C$ up to a vertex of degree seven.
At $d_B(z)=8$, if $z$ sees $T-w$ we can again produce a degree-seven
omission by swapping $w$ and $z$. These are exactly the two path
arguments of [section 2](TRIANGLES.md#2-avoiding-one-vertex), which
only need the fixed miss at $w$ throughout $C$. The remaining
possibility is $d_B(z)=8$ and $z$ sees a different triangle,
as claimed. Here $z$ misses $x$, so $d_{H_x}(z)=8$.

Take a 9-critical subgraph $Q$ of $H_x$. As in [section 3](TRIANGLES.md#3-the-separator-contradiction)
it contains $C\cup Z$, with all edges at $C$. The only possible
degree-nine vertices in this union are $x$ and the at most two
repeated sites at $w$. The excess bound of six therefore requires
some vertex outside the union. Apply the
[mixed separator inequality](../mixed-cuts/README.md) at $Z$.
The three possible degree-nine vertices contribute at most six,
and each remaining site contributes at most one. At least two
single sites at $w$ are needed. These give two direct moves.

## 3. Counting starts

Every $x\in T$ has a single neighbour missing part of $T-x$.
Otherwise seven common neighbours are single at $x$. At most two
of them can be repeated at all three other vertices. At least
five are single at two or more vertices of $T$ and hence form a
clique by the [direct recolouring](TRIANGLES.md#4-a-direct-recolouring).
This would give a nine-clique.

Each such single neighbour $y$ misses at least two members of $T-x$.
Indeed, if it sees just two, its contacts outside $T$ on the
three-colour side number at most two since $d_{H_x}(y)\ge8$.
Colour $A_0+y$ by first colouring $A_0$ and then $y$, and choose
a permutation on the separate triangle $T-x$ allowing the colour
of $y$. This contradicts nonextension with $y$ omitted in $H_x$.

Consequently a failed start forces at least two different other
starts with at least two direct moves each. These are four distinct
direct moves, which cannot all have the same destination by
section 1. This proves the assertions for arbitrary $k$ and forces
success at all four starts when $k=2$. In that case at most three
have any direct move, also by section 1.
