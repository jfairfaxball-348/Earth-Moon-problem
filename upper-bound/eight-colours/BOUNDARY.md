# Following a seven-neighbour exchange

Keep the [optimal eight-colourable set](README.md) and an ordinary
four-clique $T$ of $R$. Let $xy$ be a single incidence with $x\in T$
and $d_B(y)=7$ as in the proposition. Put $H=G[B\cup\{x\}]$ and
let $L$ be the component of $y$ induced by vertices of degree eight
in $H$. Let $Z=N_H(L)\setminus L$. All degrees below indicate the
ambient graph to which they refer.

**Claim.** Every vertex of $Z$, including $x$, has degree nine in
$H$, degree twelve in $G$ and precisely three neighbours in $R-x$.
These three form an ordinary triangle component of $R-x$. Moreover
$|Z|\ge5$ with just one possible exception.

In the exception $|Z|=4$, $L$ is a clique of order eight and $Z$
is independent. The eight vertices of $L$ are partitioned into four
pairs, each joined to its corresponding vertex of $Z$ and to no
other vertex of $Z$. All four vertices of $Z$ have the same colour
in every eight-colouring of $H-L$.

Thus, unless this specific eight-clique occurs, the single exchange
gives at least four **other** choices of omitted vertex in $H$ that
retain the four priorities. They can require changes in more than
one colour. The choices can use the same triangle in $R-x$.

## 1. Reachability and criticality

$H$ needs nine colours by maximum size. Call $u$ reachable here if
$H-u$ has an eight-colouring. Both $x$ and $y$ are reachable.
Every reachable $u$ has $8\le d_H(u)\le9$. The lower bound is needed
to prevent extension, and the upper follows from
$e(H-u)\ge e(H-x)$ by priority 2.

At a reachable vertex of degree eight any neighbour can be made the
new omitted vertex, since the eight neighbours have distinct colours.
Propagate this through $L$. All of $L\cup Z$ is reachable, so the
degrees on $Z$ are nine. Using any $z\in Z$ in place of $x$ as omitted
vertex now keeps the edge count. As in the one-step lemma, priority
3 makes $z$ ordinary and priority 4 forces an ordinary four-clique
through $z$ in $(R-x)+z$. This also holds directly for $z=x$.
It proves the degree and triangle assertions.

Choose a 9-critical subgraph $J$ of $H$ minimal under both edge and
vertex deletion. It contains every reachable vertex. Every edge of
$H$ incident to $L$ belongs to $J$ by minimum degree eight. Thus
$L$ is a connected induced subgraph on low vertices in $J$.
By [Gallai's low-vertex theorem](../../research/S006_CRITICAL_DENSITY.md)
it is a tree of blocks, each complete or an odd cycle, allowing a
single vertex. There is at least one vertex of $J$ outside $L\cup Z$
if $|Z|\le4$. Otherwise the degree excess above eight in $J$ totals
at most four. [Dirac's bound, discussed by Kostochka and
Stiebitz](https://kostochk.web.illinois.edu/docs/2000/dm1998Stieb.pdf)
requires at least six for a noncomplete 9-critical graph. $K_9$ is
excluded.

## 2. The four-vertex boundary

Assume $|Z|\le4$. Apply the [mixed cut theorem](../mixed-cuts/README.md)
in $J$ with $q=8$, sides $L$ and $V(J)-(L\cup Z)$, separator $Z$.
Each member has weight at most two. There must be exactly four,
all of degree nine in $J$, and equality holds. All their edges in
$H$ belong to $J$.

Assign these four vertices to the sides by the equality procedure.
Each adds exactly two crossing edges at the time it moves and both
edges remain crossing to the end. The rainbow side cannot contain
either edge pair's common endpoint, so **all four** move to the
monochromatic side. They are independent and each has two neighbours
on the rainbow side and seven on its own original side, meaning the
side before the four assignments. The eight crossing endpoints on
the rainbow side are distinct.

Suppose first that $Z$ moved away from $L$. Then
$8|L|-2e(J[L])=8$. Every block $C$ of $L$ satisfies
$2e(C)\le8(|C|-1)$, with equality only for a clique of order eight.
The block quantities $|C|-1$ add up to $|L|-1$. Equality is therefore
necessary in every block. Two such cliques cannot share a cut vertex
of degree eight, and the eight distinct endpoints exclude a singleton.
Thus $L=K_8$. The monochromatic condition holds on $J-L$, and hence
on $H-L$ by restriction. This is precisely the stated exception.

## 3. Why the other direction cannot occur

Suppose instead that $Z$ moved to $L$. Then $J[L\cup Z]$ forces all
four members of $Z$ to have one colour in every eight-colouring.

Each vertex of $L$ sees at most one member of $Z$. Otherwise give
two of its contacts the same colour and assign the rest of $Z$ so
that the four are not monochromatic. This is proper since $Z$ is
independent. In $L$ every remaining list has size at least the
internal degree and one has strictly more. Colour towards that vertex
along a spanning tree, finishing there, to get a contradiction.

Now the minimum internal degree in $L$ is at least seven. It cannot
be a single block, since that would give a clique of order eight
with eight edges out, whereas $Z$ sends 28 edges to $L$. A leaf
block must be $K_8$. Let $u$ be its cut vertex. Its seven noncut
vertices each have one neighbour in $Z$. If two of those neighbours
differ, give all four members of $Z$ distinct colours. Greedily
colour the rest of $L$ towards $u$, including $u$ before its seven
leaf neighbours. Each of those seven then has at least six available
colours and the union of their lists has at least seven. Hall's
theorem finishes the leaf clique, a contradiction.

Thus all seven see the same $z\in Z$. These exhaust its neighbours
on this side. Start with any eight-colouring of $J[L\cup Z]$ and
erase the leaf clique including $u$, and also $z$. Vertex $u$ has
just one neighbour outside the leaf clique, and it belongs to $L$
since $u$ is a cut vertex. Give $u,z$ a common colour avoiding that
neighbour and the shared colour of the other three members of $Z$.
Colour the remaining seven clique vertices with the seven other
colours. This contradicts the required equality on $Z$ and finishes
the proof.
