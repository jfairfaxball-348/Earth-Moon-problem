# Counting distinct exchanges

Use the [priorities and one-step lemma](README.md). We start from an
arbitrary fixed optimal $B_0$ with any fixed colouring, and write
$R_0=G-B_0$. During the proof, $B,R$ denote the current sets. An
exchange is used only at a single incidence $xy$ with $d_B(y)=8$.
The vertex $x$ enters $B$ with the colour of $y$.

## 1. How many choices can stay at the same clique?

In any current ordinary four-clique $T$ of $R$, for each $x\in T$ let
$U_x$ be the vertices $y$ allowing an exchange at $x$ that see all
of $T$. For different $x,z\in T$, distinct $y\in U_x$, $w\in U_z$
must be adjacent. Indeed exchange at $x$ using $y$. The multiset of
colours seen from $z$ in $B$ is unchanged. If $y,w$ are nonadjacent,
then $w$ acquired $x$ in its coloured neighbourhood and lost no
neighbour there. It now has nine coloured neighbours while still
single at $z$, contradicting the one-step inequality.

Call a member of the union exclusive if it belongs to just one $U_x$.
All vertices in the union have eight neighbours in $B$ and see all
of $T$. Hence an exclusive member consumes a repeated incidence at
each of the other three vertices. There are only eight repeated
incidences, so there are at most two exclusive members.

If the union is a clique it has order at most four by $K_9$-freeness.
Otherwise a nonadjacent pair consists of both exclusive members,
assigned to the same vertex. The remaining members form a clique
complete to this pair, so there are at most three of them. Consequently
for **any** $X\subseteq T$ with $|X|\ge2$,

$$\sum_{x\in X}|U_x|\le \max(4|X|,3|X|+2)=4|X|.$$

## 2. Paths and choices to count

Choose one original ordinary four-clique $T_0$ as the starting component.
A path starts there. At each step exchange at a vertex of the current
clique which belongs to $R_0$. Use only a single incidence $xy$ such
that

* $y$ is in $B_0$ and $xy$ was already single in the initial colouring,
* $d_B(y)=8$ now, and $y$ sees only $x$ in the current clique,
* the triangle used to form the next clique is an as yet unvisited
  ordinary triangle component of $R_0$.

After such a step the old clique leaves a triangle component. This is
three original vertices for $T_0$, or two original vertices and the
vertex that previously joined them for a visited original triangle.
Unvisited original components are unchanged. These assertions follow
inductively from the one-step lemma. In particular no vertex moves twice.

For each original triangle reachable by any such path, fix **one**
arrival path, independently of the paths chosen for other triangles.
Let $m$ be the number of reachable triangles. Count at $T_0$ in the
initial state and at each reachable triangle $F$ in its chosen arrival
state. At $T_0$ use all four vertices as sources. At $F$ use just
its three original vertices.

At a first arrival at $F$, the neighbours in $B$ of each original
vertex of $F$ are precisely its neighbours in $B_0$ less the vertex
just used to enter $F$. Indeed earlier departing original vertices
belong to other components of $R_0$. Earlier vertices taken out of
$B_0$ were put in isolated four-cliques while $F$ was still untouched.
All surviving original colours are unchanged.

Each original vertex of $F$ has total degree twelve since it now
belongs to an ordinary four-clique. Initially it thus saw ten
neighbours in $B_0$, using all eight colours. At most four incidences
were repeated. The entering vertex was repeated there, since all
eight colours remain present after its removal. All at least six
original singles persist. At $T_0$ there are seven singles per vertex.

Count all these original singles at the specified states. Let $b$
be the total number with **current** $d_B(y)=7$. Of the others,
at most sixteen at the root and twelve at each arrival can use all
of the current clique, by section 1. This leaves at least

$$28+18m-b-16-12m=12+6m-b$$

exchanges to a different triangle. Count them even when that triangle
was left earlier on the chosen path. They need not all extend the path.

## 3. Each counted exchange uses a different vertex of the original $B_0$

If $xy$ and $zy$ were counted from different original components,
$x,z$ would be nonadjacent. Both incidences were single initially.
Replacing $y$ by **both** $x,z$ in its colour would contradict
priority 1. Within one original component the count uses a single
state, and $y$ sees only one vertex of its current four-clique.
This proves distinctness. It is why we use only original singles.

## 4. Charging the destination

For each counted exchange send its vertex $y$ to the original component
underlying its destination triangle. This is either an untouched
original triangle, which is reachable by appending this step to the
chosen path, or a previously visited component including possibly
$T_0$. In every case this original component is different from the
source component.

The vertex $y$ sees all three original vertices of an untouched
destination, three of $T_0$ for a return to the start, and at least
two original vertices for a return to a visited triangle. Each such
original contact was **repeated** in the initial colouring. Otherwise
it and the original single source could both replace $y$, as in
section 3.

At $T_0$ the eight repeated incidences pay for at most two arrivals
of this kind. At any original reachable triangle the three vertices
together have at most twelve repeated incidences. At least one vertex
sent there consumes three, namely the vertex used on the last step
of **some** arrival path, if that step is in the count.

There is a small path-choice issue in the last sentence. The chosen
path to the destination need not extend the chosen path to its
predecessor. Even if its last step is absent from the count, its
entering vertex $p$ is in $B_0$ and repeated at all three destination
vertices, by section 2. If $p$ is sent there by any counted exchange,
charge three for it since all three contacts are present. Otherwise
reserve its three incidences unused. Either way the number paid for
at that destination is at most $1+\lfloor(12-3)/2\rfloor=5$.
Distinctness in section 3 ensures that repeated incidences cannot
be charged twice.

Combining the two estimates gives

$$12+6m-b\le 2+5m,\qquad b\ge 10+m.$$

There are $1+m$ states in the count. Since $10+m>1+m$, at least
one state contributes two or more of the stated incidences. The
paths never revisit a triangle, proving the length bound as well.

## Scope

An exchange at $d_B(y)=7$ has a different edge count even though
the new set still has maximum size. In particular it is unjustified
to treat all the singles as exchanges to four-cliques. A method to
control the seven-neighbour case, and a method to handle a critical
residual subgraph containing vertices of degree at least thirteen
in $G$, would be needed to use this approach for the unrestricted
upper bound.
