# Prescribing extra neighbours in an eight-colourable set

**Proposed theorem.** Let $G$ be a finite graph without a nine-clique.
Give each vertex a nonnegative integer weight $w_v$. Let $p$ count
the positive weights, and let $a_1,a_2$ be the two largest values
of $(w_v-1)_+$, padding with zeros. Any one of the following
conditions suffices.

1. $p+a_1+a_2\le5$.
2. $p+a_1+a_2=6$ and no vertex has weight at least six and no
   two nonadjacent vertices have weights summing to at least six.
   The same numerical equality also suffices if $G$ contains no
   eight-clique, with no further weight restriction.
3. All weights are zero or one and the support has size at most
   eight. At size eight assume it contains no seven-clique.
4. All weights are zero or one. The positive vertices span at
   most three edges, all their edges share a vertex, or those
   edges form a matching. Their number is unrestricted.

Choose a largest eight-colourable induced set $B$, then minimise
$$
 e(B)-\sum_{v\in B}w_v .
$$
**Every vertex $x$ outside $B$ has at least $9+w_x$ neighbours
in $B$.** Consequently any prescribed vertex with fewer than
$9+w_x$ neighbours in the whole graph belongs to $B$.

## Proof

If $x$ violates the conclusion, put $H=G[B+x]$. It needs nine
colours by maximal size. For any $z$ such that $H-z$ takes
eight colours, comparison of the second objective gives
$$
 d_H(z)-w_z\le d_H(x)-w_x\le8.
$$
Follow single moves of the omission starting at $x$ with any
colouring of $B$. In the notation of [the reachable excess
bound](REACHABLE.md) we have $0\le\delta_z\le w_z$ throughout
$D$. Thus $6\le m+b_1+b_2\le p+a_1+a_2$. At equality $H$
contains a 17-vertex Hajós component. This requires an eight-clique
and at most two positive excesses summing to six, at nonadjacent
vertices when there are two. That proves the first two cases.
With binary weights every reachable degree in $H$ is at most
nine. [At least eight](EIGHT.md) reach degree nine, with
[a seven-clique](EQUALITY.md) if there are just eight. This
proves case 3. Finally [the sparse case](SPARSE.md) forces at
least four edges and two disjoint edges among these degree-nine
vertices. They also have [two incident edges](DISJOINT.md),
proving case 4.

Only the weights in $H$, and indeed only those in $D$, entered the
comparison. Thus with arbitrary weights every violating exterior
vertex supplies such a local witness, even if the numerical
conditions fail globally.

## Sufficient conditions for eleven colours

Take $w_v\ge(d_G(v)-12)_+$. Under any of the hypotheses, the
complement $R=G-B$ has
$$
 d_R(v)\le d_G(v)-9-w_v\le3 .
$$
By Brooks each component takes three colours except possibly
a four-clique. Every such clique lies in the graph induced by
the vertices with $d_G(v)=12+w_v$. If that graph contains
no four-clique, **eleven colours suffice**.

In particular, suppose $G$ has no nine-clique and has maximum
degree at most thirteen. Take a set $Z$ containing every
degree-thirteen vertex, and at least one **degree-twelve** vertex
from every four-clique on vertices of degree at least twelve.
Then $w=\mathbf1_Z$ gives an eleven-colouring whenever $Z$
satisfies case 3 or case 4. For example $Z$ can be an independent
set of arbitrary size, or induce any number of disjoint edges
and isolated vertices.

One may instead give weight one higher than $(d_G(v)-12)_+$
to vertices of a transversal of all four-cliques on vertices of
degree at least twelve, as long as the resulting weights meet
a numerical condition above. This also permits degree-thirteen
vertices in the transversal.

## A consequence for a partition with one omission

Suppose $G$ is vertex-critical of chromatic number twelve and has
no nine-clique. Use the weights $w_v=(d_G(v)-12)_+$ and suppose
any one of the four conditions holds. For **every** three-colourable
set $A$ leaving an eight-colouring with one omission in $H=G-A$,
and from every such colouring, some reachable omission $v$ has
**exactly three neighbours in $A$**. Otherwise $d_A(z)\ge4$ at
every reachable omission, since fewer than three would give an
eleven-colouring. This again gives $d_H(z)\le8+w_z$ throughout
$D$, already excluded.

If $e(A)$ is minimum then those three neighbours form a
[triangle component](TRIANGLES.md#1-four-interchangeable-omissions)
by the cubic component argument, which only needs the three
contacts and the primary minimum. With [two units of excess](EXCESS.md)
at least two such components are required. With [maximum degree
twelve](CLASSES.md) at least three are required.

These are sufficient conditions and necessary structures.
Biplanarity by itself supplies neither the weight bounds nor
the transversal.
