# Reaching at least three triangles from a fixed colouring

Here is a stronger use of the [two-clique argument](PAIRS.md).
This version does not need the small-separator theorem, the
small-boundary classifications, or the assumption that there
are only two triangles. The degree bound on the whole graph is
still needed.

**Proposed theorem.** In a vertex-critical twelve-chromatic
graph of maximum degree twelve without a nine-clique take a
partition into $A,B,x$ as in [the first step](TRIANGLES.md#1-four-interchangeable-omissions).
Minimise $e(A)$, then the number of isolated triangles in $A$,
then $e(B)$. One further minimum below gives a partition with the
following properties.

1. From any eight-colouring of $B$ the omitted vertex in $H=G-A$
   can reach degree-nine omissions belonging to **at least three**
   different triangle components of $A$. Each such omission sees
   all of its triangle and no other vertex of $A$.
2. At any such arrival we can exchange a member of that triangle
   for the arrival vertex, changing $A$ and $H$, and retain the
   same conclusion. There is always at least one choice of a
   member to exchange. The sets consisting of each triangle and
   all its common neighbours are unchanged by these exchanges.

The starting omission in item 1 is itself counted. Thus one can
continue moving while avoiding any one prescribed other triangle.
A sequence can still revisit a triangle after intermediate moves.

## Minimising common neighbourhoods

For a clique $I$ let $N^*(I)$ be the set of vertices adjacent to
every member of $I$. There is no eligibility restriction here.
Write $\mathcal F$ for the family of triangle components in $A$.
The first step cited above gives a member $F$ seen by the omitted
vertex $x$, and a four-clique $T=F+x$ with no contacts to $A-F$.
All four members may take the role of $x$, keeping $B$ fixed.
Among the optima already specified minimise
$$
 |N^*(T)|+\sum_{E\in\mathcal F-\{F\}} |N^*(E)|.
$$
This is independent of which member of $T$ we leave out of $A$.

Call $w\in T$ clean when $N^*(T-w)=\{w\}\cup N^*(T)$.
At least two members are clean. To prove this, fix any eight-colouring
of $B$. A site $y$ seeing exactly three members of $T$ must lie in
$B$. It cannot be single at any of those three. Indeed if single
at $w$, assign $w$ its colour and omit $y$. Vertex $y$ sees at
least eight neighbours on the new eight-colour side by nonextension.
It sees just two members of $T-w$, so at most two neighbours in
$A-F$. Colour $A-F$ and then $y$ with three colours and permute
the colours on $T-w$ to extend. This would colour the whole graph
with eleven colours. Hence each such $y$ uses three of the eight
repeated incidences at $T$. There are at most two, each spoiling
just one choice of $w$.

Choose the omission $x$ clean. With $A$ fixed, the final objective
is now
$$
 -1+\sum_{E\in\mathcal F}|N^*(E)|.
$$

## All the degree-nine choices

Let $v$ have degree nine in $H$ and suppose $H-v$ takes eight
colours. Nonextension and maximum degree give exactly three
contacts in $A$. By the primary minimum these constitute an
isolated triangle $E$. With $v$ omitted instead of $x$, all
earlier priorities are unchanged. The final objective is at most
the last display, since
$$
 N^*(E+v)\subseteq N^*(E)-v .
$$
Minimality forces equality. Thus $v$ sees every other common
neighbour of $E$ and is a clean member of $E+v$. In particular
the available degree-nine omissions seeing $E$ form a clique,
of size at most five by the nine-clique exclusion.

Now follow all single moves in $H$ from the chosen colouring of
$H-x$. If the reachable degree-nine omissions represent at most
two triangles, their set $M$ lies in two such cliques $P,Q$
with their designated triangles. If just one is represented,
take $Q$ empty. This fulfils every assumption used from the
definition of $D$ onward in [the two-clique proof](PAIRS.md#1-the-fixed-graph-and-its-palette).
In particular the seven- and eight-clique restrictions there use
only the designated triangle of a nonempty side. All other
vertices of $A$ play no role. That proof yields an eight-colouring
of $H$, impossible. This proves item 1.

## Repeating with new triangles

At an arrival $v$ seeing $E$, one can now choose a clean
$w\in E+v$ different from $v$. Replace $E$ by $E'=E+v-w$
in $A$, take $w$ as the omission and $H-v$ as the eight-coloured
set. The four-clique is unchanged at this step and has no edge
to the rest of $A$, so all priorities are retained. Both $v,w$
are clean, giving
$$
 E\cup N^*(E)=(E+v)\cup N^*(E+v)=E'\cup N^*(E').
$$
Other triangle components are unchanged. This proves item 2.

Thus for each triangle that is used in such a sequence, every
vertex that can occupy a triangle position or arrive there is
universal in its fixed set $E\cup N^*(E)$. The vertices that occur
in a triangle position or arrive there form a clique of at most
eight, and there are at least four for any triangle that is reached.
By [the eight-omission result](EIGHT.md), the positions reached
from any one colouring with $A$ fixed give disjoint cliques of
total order at least $3r+8$, where $r$ is their number. Indeed
each position has its three original vertices, and the at least
eight degree-nine omissions each add a vertex to one position.

These cliques of occurring vertices are pairwise disjoint, even
if the larger fixed sets overlap. Indeed at the moment of use,
each vertex of the active four-clique misses every vertex of
every other current triangle. So it is neither in any other
current triangle nor a common neighbour of one. The other fixed
sets never change, proving the claim.
