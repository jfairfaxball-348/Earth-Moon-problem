# Minimising the number of replacements

Use [the case of two isolated triangles](TWO.md). Among the states
with the earlier priorities, minimise one more integer. For a
triangle $D$ write $S(D)$ for the eligible vertices seeing all
of $D$. Eligibility means degree twelve and no neighbour in the
remainder $R$ of the three-colour set outside the two triangle
components. Minimise
$$
  u(T)+|S(E)|.
$$
Here $T$ is the active four-clique, and $E$ is the other triangle
component. As before the objective uses **all** eligible common
neighbours, whether or not they can become omissions.

**Proposition.** In the two-component case there is a seven-clique
of degree-twelve vertices, all missing $R$. This conclusion will
also follow from the stronger [two-clique reduction](PAIRS.md).
Neither result covers higher maximum degree or a minimum number
of triangle components greater than two.

## 1. Two cliques of possible omissions

Choose a clean start $x\in T$ as in [section 1](TWO.md#1-clean-starts),
put $F=T-x$, and use $H=G[B+x]$. Thus
$S(F)=\{x\}\cup U(T)$. A vertex $v$ is available if $H-v$ takes
eight colours. It has degree eight or nine in $H$. If it has
degree nine, it sees exactly one entire triangle component on the
other side by [the primary minimum](TRIANGLES.md#1-four-interchangeable-omissions).
It is eligible and belongs to either $S(F)$ or $S(E)$.

For such a $v$, use an eight-colouring of $H-v$ to omit $v$.
The three-colour set is fixed and so are both optimal edge counts.
If $v$ sees $F$, the new active four-clique $F+v$ has common
neighbours in $S(F)-v$ only. Equality in the last minimum forces
$v$ adjacent to **every** other member of $S(F)$. If $v$ sees
$E$, the new objective is bounded above by
$$
 |S(E)|-1+|S(F)|=|S(E)|+u(T).
$$
Again equality forces $v$ adjacent to every other member of $S(E)$.
Both changes keep $R$ fixed. This argument permits arbitrary
recolourings inside $H$.

Thus the available degree-nine vertices partition into two cliques
$P,Q$, respectively complete to $F,E$. There can be edges between
$P,Q$. Their sizes $p,q$ satisfy $1\le p,q\le5$. The first is
nonempty since $x\in P$ and the second by [the move from every
start](MOVES.md). The upper bounds follow from the nine-clique
exclusion. Moreover $F\cup P,E\cup Q$ are cliques of eligible
vertices.

## 2. Seven or more degree-nine omissions are needed

We first prove the following statement under the additional
assumption $p,q\le4$.
$$
 p+q\ge7.
$$
Suppose otherwise. In any colouring of $H-x$ the omitted vertex
sees at least seven single neighbours. At most $p+q-1\le5$
of these can have degree nine because they are available. Any
other single neighbour lies in a component $C$ of degree-eight
vertices. Every vertex of $C$ can pass the omission to every
neighbour. Thus its boundary $Z$ consists of available degree-nine
vertices and lies in $P\cup Q$.

The [small-boundary table](FIVE.md) excludes $|Z|\le5$ since
four vertices in two cliques induce at least two edges.
Consequently $|Z|=6$ and $Z=P\cup Q$. Each clique has at least
two members, so [the six-site lemma](SIX.md) implies $C$ is
a triangle seeing all of $Z$, which consists of two disjoint
cliques with no cross edges. In particular these are $P,Q$.
No other such component can occur, since an exterior vertex cannot
touch both cliques by the complementary list assertion. Now $x$
has at most three neighbours within $Z$ and three in $C$. This
does not account for seven single neighbours, a contradiction.

Finally if $p$ or $q$ is at least four, one of $F\cup P,E\cup Q$
gives the asserted seven-clique immediately. Otherwise $p+q\le6$,
which we just ruled out.
