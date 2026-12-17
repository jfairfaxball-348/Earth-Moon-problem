# At least five choices away from one triangle

**Proposition.** Let $G$ be vertex-critical of chromatic number twelve
with no nine-clique and maximum degree at most twelve. Take an induced
subgraph $H$ needing more than eight colours, an omitted vertex $x$
and an eight-colouring of $H-x$. From a current omitted vertex, transfer
the colour of any neighbour whose colour occurs exactly once in its
neighbourhood, leaving that neighbour uncoloured. Use only moves in $H$.

Let $P$ be all vertices that can be omitted by a sequence of these
moves from the specified colouring, including $x$. Assume
$d_H(v)\le9$ for all $v\in P$. Then for **any triangle** $F$ disjoint
from $H$, at least **five distinct** members of $P$ miss at least one
vertex of $F$.

There is no restriction on the order. Only the vertices of $P$ and
$F$ need the ambient degree bound. Two applications below explain
how the degree hypothesis on $H$ is obtained. The proposition does
not assert that a new omission preserves every optimisation criterion.

## 1. Lists left by the fixed exterior

All vertices outside $P$ keep their initial colours. At an omission
$v$, all eight colours are present on its neighbours, since $H$ is
not eight-colourable. There are at least seven single occurrences
and each is in $P$, by the definition of the moves. If there is a
neighbour in $H-P$, its colour has to be the unique repeated colour.
In particular

$$
  7\le d_P(v)\le9,\qquad
  |L(v)|\ge7,\qquad d_P(v)=9\ \Longrightarrow\ |L(v)|=8 ,
$$

where $L(v)$ removes the fixed exterior colours from the eight.
A colouring from these lists would colour all of $H$.

There is a quick biplanar obstruction to $P$ seeing all of $F$.
The $p=|P|\ge8$ vertices would contribute at least
$7p/2+3p+3>6(p+3)-12$ edges on $P\cup F$.
The next steps give the stronger assertion without using planarity.

## 2. A small set of omissions contains an eight-clique

Suppose $p\le14$. If $G[P]$ is seven-colourable, refine its colour
classes to seven nonempty parts and add all edges between parts.
This seven-chromatic graph on at most fourteen vertices is
seven-choosable by [Noel, Reed and Wu's proof of Ohba's
conjecture](https://arxiv.org/abs/1211.1999). This contradicts
the lists above. Take an 8-critical subgraph $J$ of $G[P]$, minimal
under edge and vertex deletion.

By [Gallai's decomposition theorem](https://kostochk.web.illinois.edu/docs/2008/book06.pdf),
$J$ is a complete join of at least two smaller critical graphs.
Split the factors as long as their complements are disconnected.
Each factor is critical since chromatic numbers add under the join.
A nonsingleton factor has chromatic number $k\ge3$ and order at
least $2k-1$. Indeed a 2-critical graph is an edge and decomposes
further. There can be at most two nonsingleton factors.

If there is no singleton, the two chromatic numbers add to eight.
The smaller one is $k\le4$. A vertex in its factor has degree at
least $(k-1)+2(8-k)-1=14-k\ge10$, impossible.
So there is a singleton, and its degree bounds $|J|\le10$.
At most two vertices beyond the chromatic number are available.
Hence $J$ is $K_8$ or the join of $K_5$ and a five-cycle. In the
second case the unique nonsingleton factor is 3-critical on five
vertices.

Assume there is no eight-clique. The five-cycle has no chord, and
the five universal vertices of $J$ already have degree nine in $P$.
If there are $r=1,\ldots,4$ further vertices in $P$, they require
at least $r(8-r)$ edges to the cycle. For $r=1,2$ each requires
more than five neighbours there. For $r=3,4$ the total exceeds the
ten slots remaining on the cycle. Thus $P=V(J)$.

Every clique vertex now has all eight colours available. Choose
three colours in the list of one cycle vertex and give the other
five to the clique. Every cycle list retains at least two colours
and the chosen one retains three. Colour the cycle ending there,
a contradiction. Thus **$p\le14$ forces an eight-clique in $P$**.

## 3. Applying the overlap restriction

At most ten sites see all three members of $F$, by their degree
bound. If at most four members of $P$ fail to see the whole triangle,
then $p\le14$. At least four members of the resulting eight-clique
see all of $F$. This contradicts the [seven-clique overlap
lemma](OVERLAP.md). The proposition follows.

## 4. Consequences for the choice of partition

**Maximum eight-colourable set.** Use the [four priorities](README.md)
and an ordinary four-clique $T$ of $R$. Take $x\in T$, $F=T-x$,
$H=G[B\cup\{x\}]$. The graph $H$ needs nine colours by priority 1.
Every omission $v$ gives $e(H-v)\ge e(H-x)$ by priority 2, hence
$d_H(v)\le9$. Thus at least five choices miss part of $F$.
For each of them of degree nine in $H$ all four priorities still
hold and the new four-clique must use a **different** ordinary
triangle component of $R$. If no such component exists, at least
five of the omissions have degree eight in $H$. They have one
more edge in the coloured set. This conclusion applies separately
at each $x$ and each starting colouring.

**A partition with one omitted vertex.** We can also start directly
from twelve-criticality, regardless of how many four-cliques the
maximum-set construction leaves. Among all partitions into a
three-colourable set $A$, an eight-colourable set $B$ and one
omitted vertex $x$, first minimise $e(A)$ and then $e(B)$.
Such partitions exist by vertex criticality. Put $H=G-A$. It
requires nine colours. For every $v$ with $H-v$ eight-colourable,
the secondary priority gives $8\le d_H(v)\le d_H(x)$.
If $d_H(x)=8$, the omission can traverse the whole component of
$x$, which is then eight-regular. Brooks' theorem and exclusion
of $K_9$ colour that component with eight colours, impossible.
Since $x$ must see all three colours of $A$, it follows that
$d_H(x)=9$ and $d_A(x)=3$.

Whenever a vertex $v$ with $H-v$ eight-colourable has $d_A(v)=3$,
it sees exactly an isolated triangle of $A$. Indeed in $G[A+v]$
the omission can move to any of its three neighbours. Every reachable
omission there has degree at least three by nonextension and at
most three by the **primary** priority on $e(A)$, keeping $H-v$
fixed. So the component is cubic, and Brooks forces $K_4$.
In particular $x$ determines such a triangle $F$. The proposition
gives five further omissions. Each has either three contacts to a
different isolated triangle or four contacts to $A$ and degree
eight in $H$. The latter case is examined
[separately](FOUR.md).
