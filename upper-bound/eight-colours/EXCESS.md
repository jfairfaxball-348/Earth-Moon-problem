# Allowing two units of degree excess

**Proposed theorem.** Let $G$ be vertex-critical of chromatic number
twelve, with no nine-clique, and suppose
$$
 Q(G)=\sum_{v\in V(G)}\max(0,d_G(v)-12)\le2.
$$
Partition the graph into a three-colourable set $A$, an
eight-colourable set $B$ and one omitted vertex, minimising $e(A)$.
Then **every minimum has at least two triangle components in $A$**.

There is no order restriction. This permits a vertex of degree
fourteen or two of degree thirteen. With no excess, the stronger
[three-triangle conclusion](CLASSES.md) applies.

## 1. Priorities and rotations

Call vertices of degree at most twelve in $G$ ordinary. We will use
[Cranston and Rabern, Lemma 12](https://arxiv.org/pdf/1305.3526#page=15)
on induced joins of a clique of order at least four with another
graph. If the remainder has clique number at most its order minus
two, the join takes lists of size internal degree minus one, except
possibly for the independent triple with a four- or five-clique
and the claw with a four-clique. Consequently a join meeting the
sufficient condition cannot consist entirely of ordinary vertices.
Indeed colour its exterior with eleven colours by criticality.
Each remaining list has at least the required size.

Break ties in the stated minimum by minimising the number $k$ of
triangle components in $A$, and then $e(B)$. Denote the last minimum
by $b$. Write $x$ for the omission, $H=G-A$ and call $v$ available
in $H$ if $H-v$ is eight-colourable. Then $H$ needs nine colours.
Every available $v$ has $d_H(v)\ge8$ and $d_A(v)\ge3$ by
nonextension. At the last minimum $d_H(v)\le d_H(x)$, since
$e(H-v)\ge b$. Thus $d_H(x)\ge9$, as otherwise the omission could
move along every edge of its component, forcing that component
to be eight-regular and eight-colourable by Brooks.

Even with just the primary minimum, whenever an available vertex
$v$ sees exactly three vertices in $A$ they form a triangle
component $F$ there, by the [cubic component argument](TRIANGLES.md#1-four-interchangeable-omissions).
In this case $T=F+v$ is a four-clique anticomplete to $A_0=A-F$.
Holding $B'=H-v$ fixed we can omit any $w\in T$, taking
$A_w=A_0\cup(T-w)$ and $H_w=G[B'+w]$. This preserves $e(A)$, $k$
and $e(B')$. In particular every ordinary available vertex of
degree nine in $H$ gives such a four-clique. Every ordinary
$w\in T$ has either eight or nine neighbours in $B'$, using all
eight colours. At $e(B')=b$ it has exactly nine.

## 2. A four-clique of ordinary vertices

Suppose $k=1$. For a clique $I$ let $U(I)$ be the set of **ordinary**
vertices seeing all of $I$. Fix an edge count $e(B')$ for which
a four-clique $T$ as above consisting of ordinary vertices exists,
still at the first two minima. Among all such choices minimise
$|U(T)|$. Call $w\in T$ clean if $U(T-w)=\{w\}\cup U(T)$.

At least two members of $T$ are clean. In any eight-colouring of
$B'$ each member has at most two incidences whose colour is repeated
in its neighbourhood in $B'$. An ordinary vertex $y$ seeing exactly
three members of $T$ belongs to $B'$ and is repeated at all three.
Indeed if its colour is single at $u\in T$, transfer that colour
to $u$ and omit $y$ in $H_u$. Vertex $y$ needs eight neighbours
there and sees two in $T-u$, leaving at most two in $A_0$. Colour
$A_0$ and then $y$ in three colours. Permute these colours on $T-u$
so its vertex missing $y$ gets the colour of $y$. This would give
eleven colours on $G$. Thus each such $y$ uses three of at most
eight repeated incidences and spoils just one choice of $w$.

Fix a clean $w$ and put $F=T-w$. Consider the ordinary available
vertices $v$ in $H_w$ with $d_{H_w}(v)=9$ and
$e(H_w-v)=e(B')$. They all see the unique triangle component $F$.
For each, $U(F+v)\subseteq U(F)-v$, with equality by the minimum
since $|U(F)|=1+|U(T)|$. Hence these vertices form a clique of
size at most five, as they are complete to $F$.

## 3. An optimum with nine neighbours

Suppose some partition attaining all three minima has $d_H(x)=9$.
By the [eight-omission theorem](EIGHT.md) there are at least
eight available degree-nine vertices, since all available vertices
have degree at most nine in $H$. At least six of the eight are
ordinary, so $k\ge1$. Suppose $k=1$, and call the triangle component
$F$. Write $P$ for all ordinary available degree-nine vertices in
$H$, each complete to $F$. Let $h$ be the number of exceptional
vertices in $F$. Thus $|P|\ge6+h$.

If $h=0$, section 2 applies at $e(B')=b$. At a clean start in
the minimising four-clique the omitted vertex again has nine
neighbours in $B'$. Thus at least six ordinary degree-nine
omissions are available, all retaining $b$, whereas section 2
permits at most five.

If $h=1$ or $2$, the following version of the
[missing-pair argument](SLOTS.md#2-a-missing-pair) uses only
ordinary members of each four-clique. Fix $v\in P$, and colour
$B'=H-v$. Vertex $v$ and at least one member of $F$ are ordinary,
and each ordinary member of $T=F+v$ has nine neighbours in $B'$.
Any $z\in P-v$ missing $v$ has degree nine in $B'$. It is repeated
at each ordinary member of $F$, since a single occurrence would
allow a transfer decreasing $b$. Thus at most two sites in $P$
miss $v$, and if two, they have the same colour. The graph of
missing pairs on $P$ therefore consists of isolated vertices,
edges and triangles.

If two nonadjacent vertices $y,z\in P$ both see $v$, they see
all of $T$ and have degree eight in $B'$. They cannot be single
at distinct ordinary members $u,t$ of $T$ respectively. Otherwise
exchange $y$ for $u$, giving $u$ its colour. The new four-clique
is $T-u+y$, still anticomplete to $A_0$, and the edge count of
the eight-coloured set stays $b$. The colour multiset seen by
$t$ is unchanged. But $z$ now has nine neighbours in this set
since it gained $u$ without losing a neighbour. Exchanging it
for $t$ decreases $b$. If both were single just at the same
ordinary member, they would both be repeated at another ordinary
member, forcing equal colours and contradicting singleness.
Hence one of $y,z$ is repeated at every ordinary member.

If $v$ also has a nonneighbour $a$ in $P$, that vertex is adjacent
to both $y,z$ by the component description, yet repeated at an
ordinary member of $F$ with one of them. This is impossible.
Taking $v$ in one nontrivial component of missing pairs and
$y,z$ in another shows that there is at most one such component.

The clique number on $P$ is at most five, so $|P|\le7$. This
rules out $h=2$. At $h=1$ equality requires the join of a
four-clique and an independent triple on $P$. The two ordinary
members of $F$ enlarge that four-clique to six, contradicting
the join lemma of section 1. Thus $k\ge2$ in this case.

## 4. When all optima have at least ten neighbours

Suppose at every optimum with $e(B)=b$ the omission $x$ has
$d_H(x)\ge10$. It cannot see just three vertices of $A$, since
its four-clique would contain an ordinary vertex to which the
omission could rotate, giving an optimum as in section 3. Hence
$d_A(x)\ge4$. The excess hypothesis forces $d_G(x)=14$,
$d_H(x)=10$, $d_A(x)=4$, and all other vertices ordinary.

There is an ordinary degree-nine omission reachable in $H$.
Otherwise, after transferring a single colour at $x$ (there are
at least six), every other reachable vertex has degree eight in
$H$. Let $C$ be a component of these reachable vertices other
than $x$. Each can pass the omission to every neighbour, so the
only possible exterior neighbour is $x$. As in [section 1 of
the eight-omission proof](EIGHT.md#1-setup), $C$ is a Gallai tree.
Its minimum internal degree is seven. A single block must be an
eight-clique, giving a nine-clique with $x$. With multiple blocks,
each leaf must be an eight-clique with its seven noncut vertices
all adjacent to $x$. Two leaves already require fourteen neighbours
of $x$ in $H$.

Thus $k\ge1$, and if $k=1$ the ordinary degree-nine omission
gives an ordinary four-clique at $e(B')=b+1$. Apply section 2 at
this edge count. For its clean $w$, every available $v$ in $H_w$
has
$$
 8\le d_{H_w}(v)\le d_{B'}(w)+1\le10
$$
by comparison with $b$. If $d_{B'}(w)=8$, any available vertex
of degree nine would give an optimum of section 3. In its absence
Brooks again gives a contradiction. Hence $d_{B'}(w)=9$.
Every ordinary available degree-nine vertex now retains $b+1$,
so these form a clique of size at most five complete to $F=T-w$.

Follow single moves in $H_w$ from any colouring of $B'$, and let
$D$ be the reachable vertices. If all have degree at most nine,
the eight-omission theorem is impossible since at most five
ordinary and one exceptional vertex of degree nine are available.
Thus $x$ is reachable with degree ten, and all the others have
degree eight or nine. Write $P$ for the reachable degree-nine
clique and $M=P\cup\{x\}$. In particular $|M|\le6$.

## 5. Extending from at most six vertices

Freeze the colours outside $D$ in $H_w$. Every reachable
degree-eight vertex is low and has all neighbours in $D$. At a
reachable omission, any exterior colour present at the omission
must occur at least twice, since the frozen vertex cannot receive
the omission. Thus the lists on $P$ have size at least seven,
and at $x$ at least six. Give $M$ distinct colours greedily.

Each low component $C$ is a Gallai tree as before and has internal
minimum degree at least two. For failure to extend, the
[local list tests](BLOCKS.md#1-what-prevents-extension) require
the noncut vertices $L$ of any leaf block to see the same set
of colours outside $C$. For a single block take $L=C$. Since
the colours on $M$ are distinct, this means **identical sets
of neighbours in $M$**. All low vertices are ordinary since
$x$ is the only exceptional vertex.

A leaf clique with $t=|L|=2$ or $3$ has $8-t$ common contacts
in $M$, including at least $7-t$ in $P$. The clique of $7-t$
chosen contacts is joined to the induced graph on $F\cup L$,
of order $3+t$ and clique number at most $t+1$ by absence of
a nine-clique. This contradicts the join lemma of section 1.
For a single clique of order three or four choose respectively
two or three vertices of it in place of $L$ in this argument,
using its six or five contacts. For a longer odd cycle, single
or leaf, choose two consecutive noncut vertices and use their
six contacts.

It remains to exclude larger cliques. For a leaf with $t\ge4$
let $R$ be the $8-t$ common contacts together with the cut
vertex $c$. In a colouring of $H_w-L$, which exists by omitting
one vertex of $L$, the vertices of $R$ must receive distinct
colours. A repeat would suffice to extend to $L$. Freeze everything
outside $R\cup L$ in this colouring. Lists on $R$ have size at
least $t-1+d_R(z)$, one more at $c$ and one less at $x$ if
present. All exceed the degrees, so the lists on any independent
set are pairwise disjoint. Otherwise prescribe a repeat and
finish $R$ greedily. Vertex $c$ misses at least one common
contact since it has another block. Extend such a nonedge to a
maximal independent set $I$ of $R$. It dominates $R-I$, so
the total list size is at least
$$
 |R|+(t-2)|I|+1-1\ge9-t+2(t-2)=t+5>8.
$$
For a single clique of size $s\ge5$, take $R$ to be its $9-s$
common contacts. There is a nonedge by the nine-clique exclusion.
The same calculation with $s$ in place of $t$ and no cut vertex
gives at least $9-s+2(s-2)-1=s+4>8$.

This exhausts the possible leaves and single blocks. Thus the
colouring extends over every low component, giving eight colours
on $H_w$, a contradiction. This proves the proposed theorem.

The excess restriction does not follow from biplanarity. The
edge bound on two planar layers controls the sum of signed
degree deviations, allowing many vertices below twelve to
compensate for those above twelve.
