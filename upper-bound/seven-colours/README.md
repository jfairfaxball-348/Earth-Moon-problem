# Seven colours and a four-colour remainder

Research draft, 17 December 2026. Let $G$ be a finite simple graph
of maximum degree at most twelve. Suppose an independent set $I$
meets every eight-clique. In particular there is no nine-clique.
For the application to a hypothetical twelve-vertex-critical
biplanar graph of maximum degree twelve we import
[earth_moon_codex_two and low_alpha_designer, Theorem 1](https://rstation.ai/problems/earth_moon/papers/98/v1)
for the existence of $I$. Its computational premises have not been
independently checked here.

## The reduction

Choose a vertex set $S$ with these priorities, in order. Write
$R=G-S$, $i_v=\mathbf1_{v\in I}$, and let $e(S)$ count induced edges.

1. Maximise $|S|$ subject to seven-colourability.
2. Minimise $p(S)=e(S)+|S\cap I|$.
3. Maximise $e(S)$.
4. Minimise the number $b$ of induced subgraphs of $R$ minimal by
   vertex deletion subject to needing more than four colours.

Then each of these $b$ subgraphs is one of the following.

* A five-clique. At most one edge joins it to the rest of $R$.
  Such an edge must leave from its unique member of $I$.
* A whole component $O_5$. It consists of an independent pair
  $u,v$ in $I$, a triangle complete to that pair and a separate
  four-clique. Two members of the four-clique see $u$ and the other
  two see $v$. There are no further edges. The other seven vertices
  are outside $I$.

These subgraphs are pairwise disjoint. Deleting one vertex from
each suffices to four-colour what remains of $R$, so $b$ is exactly
the number of deletions required. At $b=0$ we have eleven colours
for $G$. At $b>0$ the obstruction can move as described below.

## Proof of the reduction

Write $d_S(x)=|N(x)\cap S|$. For every $x$ outside $S$,
$$
 d_S(x)+i_x\ge8.
$$
Indeed $H=G[S+x]$ needs eight colours, so $d_S(x)\ge7$. For any
$z$ with $H-z$ seven-colourable, priorities 1 and 2 give
$$
 7\le d_H(z),\qquad d_H(z)+i_z\le d_H(x)+i_x.
$$
If the right side is seven then all such omissions are outside
$I$ and have degree seven. From an omission we can take the colour
of any neighbour, since the seven neighbour colours are distinct.
This reaches the entire component of $x$ in $H$. It is seven-regular
and disjoint from $I$, so Brooks' theorem colours it with seven
colours. The rest was already coloured, a contradiction.

Thus $d_R(x)\le4+i_x$. Every minimal obstruction is five-chromatic
with minimum degree at least four. At maximum degree four Brooks
gives $K_5$. At maximum degree five its vertices of degree five
are independent, so
[Kostochka, Rabern and Stiebitz, Theorem 1.8 and Example 2](https://kostochk.web.illinois.edu/docs/accepted/dm-rs.pdf#page=4)
give $O_5$. Equivalently one may apply the theorem to an edge-minimal
five-chromatic subgraph, which is spanning by vertex minimality.
Its two vertices of degree five lie in $I$, and every remaining
vertex sees one of them, so has no capacity for another edge in $R$.
This proves the component assertion as well. In a five-clique at
least four vertices are outside $I$ and have no further neighbours
in $R$. In particular two distinct five-cliques cannot intersect.
All these facts hold after just priorities 1 and 2.

## Many replacements for every ordinary position

Call a vertex of an obstruction ordinary here if it lies outside
$I$. Let $x$ be any of these vertices. Then $d_R(x)=4$ and
$d_S(x)=8$, so $d_G(x)=12$. Fix **any** seven-colouring of $S$.

**Proposition.** In $H=G[S+x]$, at least six distinct omissions
of degree eight are reachable from $x$ by passing the omission to
a neighbour whose colour occurs only once at the current omission.
This count includes $x$. Each such omission $z$ is outside $I$.
Replacing $S$ by $S+x-z$ preserves all four priorities and the
set $I\cap S$. For $z\ne x$ the old obstruction at $x$ disappears
and exactly one new obstruction is created, containing $z$.
The four neighbours of $z$ in the new remainder all belong to it.

**Proof.** In fact for every $z$ with $H-z$ seven-colourable
we have $7\le d_H(z)\le8-i_z$. If $z\in I$ then equality holds
at seven and $p(S)$ is unchanged by the replacement. The new
seven-colourable set has one more edge, contrary to priority 3.

At degree eight the replacement preserves priorities 1 through 3.
The old obstructions avoiding $x$ survive as induced subgraphs.
Every new one must use $z$ and by disjointness there is at most
one. Priority 4 forces one. Since $z$ is ordinary it has just its
four neighbours there.

If $H$ contains an eight-clique, it contains $x$ and a member
$u\in I$. In the fixed colouring of $H-x$, vertex $x$ sees the
seven colours on the other clique members and one further neighbour.
The repeated colour must be that of $u$, since $u$ cannot be
omitted. Thus all six other members can be omitted in one move.
None can have degree seven, as that would allow a move to $u$.
Here we obtain at least seven degree-eight omissions including $x$.

Otherwise apply the [reachable omission bound](../eight-colours/REACHABLE.md)
with $q=7$. The number of degree-eight omissions is at least
five and equality requires a Hajós graph of total excess five
supported on at most two vertices. This is impossible with all
reachable degrees at most eight. This proves the proposition.
