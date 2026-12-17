# Avoiding a prescribed departure and arrival

Use the [moves between triangle components](MOVES.md). Work with a
fixed optimal partition and a fixed eight-colouring of $B$. Let
$D_x$ be the set of possible last omitted vertices $z$ for a move
starting at $x\in T$, requiring degree eight in $H_x$ at all
intermediate omissions. The last omission has degree nine there,
and sees an entire triangle component of $A_0$.

**Proposition.** Either at least three starts have direct moves, or at
least two starts each have at least two distinct possible last
vertices. In particular, for any prescribed $a\in T$ and $b\in B$,
one can choose a start $x\ne a$ and a vertex $z\in D_x$ with $z\ne b$.

The proof uses the equality case in the separator estimate. In
particular it works when no start admits a direct move.

## 1. A pair with only one possible last vertex

Suppose $D_x$ consists of just one vertex $z$. Suppose a single
neighbour $y$ of $x$ has degree eight in $H_x$, misses $w\in T-x$
and $w$ has no direct move. We claim the following.

* $x$ has no direct move either.
* There are two vertices of $B$ seeing all three members of $T-x$
  and missing $x$. They are the two repeated contacts of **every**
  member of $T-x$.

Take the component $C$ of $y$ on degree-eight vertices of $H_x$
missing $w$, as in [the earlier argument](MOVES.md#2-a-failed-start-forces-two-direct-moves-at-a-missed-vertex).
Every boundary vertex is reachable. Besides $x$, those seeing
$w$ have to be repeated at $w$, since otherwise there would be
a direct move at $w$ or a contradiction by the two path arguments.
Those missing $w$ have degree nine in $H_x$ and hence are in $D_x$.
Thus the boundary has at most four vertices, namely $x,z$ and at
most two repeated contacts at $w$.

In the 9-critical subgraph used there, the excess bound ensures
there is a vertex beyond this boundary. Its four members are
necessary by the separator inequality and each has degree nine in
the critical subgraph. They are independent. Indeed the argument
in [the four-vertex boundary lemma](BOUNDARY.md#2-the-four-vertex-boundary)
applies verbatim. Here is the independence step explicitly.
At equality, assign the four vertices to the two sides with each
assignment contributing two crossing edges. The crossing endpoints
in every side colouring are monochromatic on one side and rainbow
on the other. Each moved vertex is the common end of two crossings
and is therefore on the monochromatic side. All four are on that
side and no two are adjacent. Their degree nine implies that every
edge incident to them in $H_x$ is in the critical subgraph.

In particular $z$ misses $x$ and cannot be a direct move. The two
repeated contacts at $w$ also miss $x$. Since they see $w$, their
three-colour contacts are the whole of $T-x$. They have degree
nine in $B$. Each of them must be repeated at every member of
$T-x$ or transferring to that member would give an omission of
degree ten. This proves the two conclusions for the stated
degree-eight choice of $y$.

## 2. When a suitable neighbour exists

Call a start direct if it has at least one direct move. Let $d$ be
the number of direct starts. A single neighbour at $x$ that misses
part of $T-x$ misses at least two vertices there, as proved in
[section 3](MOVES.md#3-counting-starts).

If $d\le1$, at least three starts are not direct. At each such
start $x$ there is a single neighbour missing at least two other
members of $T$, one of which is not direct. This neighbour has
degree eight in $H_x$ since the start is not direct. No start can
have $D_x$ empty since [a failure forces two direct starts](MOVES.md).
At most one of the nondirect starts can have $|D_x|=1$. Indeed, if
two did, take a third vertex of $T$. Its two repeated contacts
would have to see all of $T$ except the first start, and also all
except the second, missing a different vertex each time. This is
impossible. At least two starts have the required two choices.

Suppose $d=2$. Consider a direct start $x$ with $|D_x|=1$.
Any other single neighbour missing a nondirect start $w$ would have
degree eight in $H_x$ and section 1 would rule out the direct move
at $x$. Hence every single neighbour of $x$ except its direct
move vertex sees every nondirect start. These six must see the whole
of $T$ because they see at least two other members. At most two
of the six can be single only at $x$, since each of those uses
three repeated incidences. Thus at least four are single at two
or more members. These four form a clique and see each of the
other two by [the same recolouring](TRIANGLES.md#4-a-direct-recolouring).
For any pair involving one of the four, the two single incidences
can be chosen at different vertices of $T$. This gives a
nine-clique, a contradiction. Thus both direct starts have at
least two choices.

## 3. Consequence for a succession of moves

With $d\ge3$ choose a direct start different from $a$ and with
a direct move vertex different from $b$. This is possible since
a direct move vertex belongs to just one start. In the other
cases choose one of the two starts different from $a$ and then
one of its two last vertices different from $b$.

After such a move the hypotheses on the partition still hold.
For the next move one may therefore avoid departing from the
vertex that just arrived and avoid taking back the vertex that
just left. This rules out a forced immediate reversal. It does
not rule out longer cycles.
