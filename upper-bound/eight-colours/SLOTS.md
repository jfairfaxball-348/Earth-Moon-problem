# Arrivals away from a four-clique

Use the [four priorities on an eight-colourable set](README.md).
There is no bound on the maximum degree of $G$, which has no
nine-clique. Suppose $T$ is an ordinary four-clique in $R=G-B$.
Choose **any** $x\in T$, put $F=T-x$, $A=R-x$ and $H=G[B+x]$.

**Proposed theorem.** From any eight-colouring of $B$, at least
one reachable degree-nine omission in $H$ sees a whole
ordinary triangle component of $A$ different from $F$. In
particular an optimal $R$ having an ordinary four-clique must
also have a separate ordinary triangle component. If $G$ is
vertex-critical of chromatic number twelve, there are at least
**three distinct** such omissions, possibly at the same triangle.

## 1. Grouping all available choices

Consider all $v$ with $d_H(v)=9$ and $H-v$ eight-colourable.
By the priority comparison in [section 5](EIGHT.md#5-application-with-no-bound-on-the-ambient-maximum-degree)
each sees exactly an ordinary triangle component $E$ of $A$,
and $E+v$ is an ordinary four-clique in the new complement.
Group these choices by $E$, writing $P_E$ for each group.

We claim that every $P_E$ induces one of the following in $G$.

* A clique of size at most five.
* A clique with one edge removed, of size at most six.
* A clique joined to an independent triple, with total size at
  most seven, or at most five in the twelve-critical case.

In particular this applies by restriction to just the reachable
degree-nine omissions for any one initial colouring.

## 2. A missing pair

Fix $v\in P_E$ and use any colouring of $B'=H-v$. The four
vertices of $E+v$ each see nine vertices of $B'$ with all eight
colours, so have only two repeated incidences each. If $z\in P_E$
misses $v$, then $d_{B'}(z)=9$. Thus $z$ must be repeated at
each of the three members of $E$, since a single incidence would
allow an exchange decreasing the edge count in $B'$. There are
at most two such $z$, and if there are two, they have equal colours
and so are nonadjacent.

Consequently the graph of missing pairs within $P_E$ has maximum
degree two, and the two neighbours of any vertex of degree two
are adjacent there. It is a disjoint union of isolated vertices,
edges and triangles.

Suppose two nonadjacent members $y,z$ of $P_E$ both see $v$.
They see all four members of $E+v$ and have degree eight in $B'$.
They cannot be single at two different members respectively,
by [the exchange argument](COUNT.md#1-how-many-choices-can-stay-at-the-same-clique).
Hence if they are both single somewhere, each is single at just
the same one member. At another member both are repeated, so
their colours agree, contradicting the single incidences.
In particular one of $y,z$ is repeated at all four members of
$E+v$. If $v$ had a nonneighbour $a$ in $P_E$, it too would be
repeated at each member of $E$. These two repeated vertices would
have the same colour. But $a$ lies in the component of $v$ in
the graph of missing pairs, whereas $y,z$ lie in a different
component. This makes $a$ adjacent to both, a contradiction.

Thus the missing pairs occupy at most one nontrivial component.
Indeed if there were two, take $v$ incident to one and $y,z$
the endpoints of an edge in the other.

## 3. Bounding the group

The clique number on $P_E$ is at most five since it is complete
to $E$. This proves the three bounds in general. In the
twelve-critical case a triple of mutually nonadjacent sites cannot
have three further sites in the group. With $E$ this gives the
join of a six-clique and an independent triple, all of degree
twelve. It is colourable from lists of internal degree minus one by
[Cranston and Rabern, Lemma 12](https://arxiv.org/pdf/1305.3526#page=15).
The exceptional independent triples there apply to joins with
four or five clique vertices. Colour the exterior with eleven
colours by criticality. The degree bound on these nine vertices
leaves lists of the required sizes, giving a contradiction.

Finally [the eight-omission theorem](EIGHT.md) supplies at least
eight degree-nine omissions, including $x$, from each fixed
initial colouring. At most seven belong to $P_F$, or six under
criticality. This proves the general claim.

## 4. A third choice in the twelve-critical case

If there are just two arrivals outside $P_F$, exactly eight
degree-nine vertices are reachable. By [the equality case](EQUALITY.md)
seven form a clique. At least five of those belong to $P_F$,
and at most five by the clique bound. Take four of these five
together with both vertices of the seven-clique outside $P_F$,
and add the three members of $F$.

This gives the join of a four-clique with a disjoint triangle and
edge, since the other two vertices have no contacts to $F$.
All nine vertices have degree twelve. This join is colourable
from lists of internal degree minus one by the same Lemma 12,
as the five-vertex remainder has clique number three. Extending
an eleven-colouring of the exterior is again impossible. Hence
there are at least three arrivals. All four priorities persist,
so the conclusion can be applied again at the resulting clique.

The same proof shows that any seven-clique of reachable
degree-nine vertices uses at most three from any one group.
Indeed there are always at least two from outside that group.
Thus eight reachable degree-nine vertices require at least
three different groups under criticality.
