# Two triangle components require many common neighbours

Use the [two-isolated-triangle theorem](TRIANGLES.md) and the
[permitted moves](MOVES.md). Assume that the minimum number $k$ of
triangle components after minimising the three-colour edge count
is exactly two. Use the final tie-break on the eight-colour edge
count as well.

In any such state write $T$ for the active four-clique, $E$ for
the other isolated triangle, and $R$ for the remaining vertices of
the three-colour side outside these two groups. The eight-coloured
set is $B$. The three groups $T,E,R$ are pairwise anticomplete.
In a move leaving $x\in T$ and arriving at $z\in B$, the new
groups are $E+z,T-x,R$. Thus $R$ is fixed. Call a vertex eligible
here if it has degree twelve in $G$ and no neighbour in $R$.
Every member of an active four-clique is eligible.

Let $U(T)$ be the set of eligible vertices adjacent to every
vertex of $T$, and $u(T)=|U(T)|$. In this count a vertex can be
eligible without actually being a possible arrival.

**Proposition.** Every active four-clique is in an eligible
five-clique. Call a departure from $x$ clean if every eligible
common neighbour of $T-x$ other than $x$ sees $x$. At least two
of the four starts are clean. For every permitted move from a
clean start with $u(T)\le2$ to the next four-clique $T'$,
$$
 u(T)+u(T')\ge5 .
$$
In particular some reachable four-clique has at least three
eligible common neighbours. The assertion does not say that
these three form a clique.

## 1. Clean starts

All four starts admit a move by [the two-triangle case](MOVES.md).
After leaving $x$, one can return to $T-x$ on the next move using
a vertex other than $x$ by [the two-choice lemma](DIRECTIONS.md).
Hence $T-x$ has another eligible common neighbour. Such a neighbour
at the original state lies in $B$ since $E,R$ miss $T$.

A vertex of $B$ seeing just three members of $T$ cannot be single
at any of those three. At a single incidence it would receive
the omission, yet see exactly two of the active triangle, ruled
out in [the counting argument](MOVES.md#3-counting-starts).
There are at most two such vertices, as each uses three of the
eight repeated incidences. Thus at least two starts are clean.
The return observation at a clean start gives $u(T)\ge1$.
This reasoning applies afresh at every new state.

## 2. Counting possible degree-nine omissions

Suppose $x$ is clean, $1\le u(T)\le2$ and a move gives
$T'=E+z$. Assume for contradiction $u(T)+u(T')\le4$.
Choose a clean start $w$ in $T'$. Write $B'$ for the current
eight-coloured set and $H=G[B'+w]$. Its three-coloured complement
has exactly two isolated triangles $T'-w$ and $T-x$.

Every possible degree-nine omission in $H$ sees an entire
isolated triangle and no other vertices on that side, by
[the primary minimum](TRIANGLES.md#1-four-interchangeable-omissions).
By the two clean starts it therefore belongs to
$$
 P=\{w\}\cup U(T')\qquad\text{or}\qquad
 Q=\{x\}\cup U(T).
$$
Here $Q$ is computed at the preceding state. These two sets need
not be disjoint. Their sizes $a,b$ satisfy
$$
 2\le a,\quad 2\le b\le3,\quad a+b\le6.
$$
Each set contains the star from its specified vertex to all its
other members.

## 3. No small boundary works

At the omission $w$ there are seven single neighbours. At most
five are in $(P\cup Q)-w$. Every single neighbour outside this
union has degree eight in $H$ and can receive the omission.
Consider any component $C$ of degree-eight vertices containing
such a single neighbour. Its whole boundary $Z$ in $H$ consists
of possible degree-nine omissions, since moves through degree-eight
vertices can pass to any neighbour. In particular $w\in Z$ and
$Z\subseteq P\cup Q$.

An independent $Z$ containing $w$ has size at most three. It
uses no other member of $P$ and at most two further members from
the star $Q$. A five-element $Z$ has at least two edges. Indeed
if at least three vertices are from $P$ this follows at $w$.
Otherwise $Z$ uses two of $P$ and three additional vertices from
$Q$, hence the whole second star. Thus the
[small-boundary classification](FIVE.md) requires $|Z|=6$.

Equality makes $P,Q$ disjoint and $Z=P\cup Q$. This boundary has
no isolated vertex, so [the six-site lemma](SIX.md) makes $C$ a
triangle joined to all of $Z$. The two stars are precisely the
two cliques in $Z$, since each star is connected. No other
component of this kind is possible. It would also have boundary
all of $Z$, yet no outside vertex can touch both cliques by the
complementary list conclusion.

Now every single neighbour of $w$ lies in $C$ or in $Z$. There
are just three in $C$ and at most $a-1\le3$ neighbours of $w$
in $Z$. Seven are needed. This proves the proposition.

This is an all-order restriction in the specified branch. The
alternative $k\ge3$ and arbitrary degrees above twelve remain open.
