# Large internal neighbourhoods of low sites

Use [the intersection notation and section 2 claim](INTERSECTIONS.md).
Write $H$ for the $h$ non-low sites in $I$, $z=e_G(H)$,
$M$ for the degree-twelve sites among them and $m=\binom h2-z$
for the missing edges. At most $\delta-h\le10-h$ members of $H$
are outside $M$.

## Two restrictions on repeated seven-sets

Suppose three different low sites each see seven vertices of $M$
forming a clique. Their three eight-cliques intersect pairwise in
at least $14-h\ge4$ vertices, and all sites in the cliques have
degree at most twelve. The [elementary overlap argument, sections 2
and 4](../../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md) forbids this.
Indeed section 2 excludes intersection sizes 4, 5 and 6. Only size
seven remains, so all three use the same seven-set. Section 4
excludes three tips on this core. These parts of that argument use
the degree bound only on the union of the specified cliques. The
outside graph merely needs to be eleven-colourable, by criticality.
In particular no global maximum-degree restriction is being imported.

Consequently at $h=10$ the type $(7,1)$ occurs at most twice, since
its seven-set is a clique and $M=H$. More generally if $h=\delta$
and $m\le3$, any seven neighbours in $H$ at a low site form a clique.
Indeed they are a disjoint union of cliques by shortcutting, and a
nontrivial partition would miss at least six edges. Thus in that
case at most two low sites see seven or more members of $H$.

## How many edges are missing?

Take a low $v$ with $r=r_v\ge8$. It has no internal low neighbour.
Its neighbours in $M$ form disjoint cliques of size at most seven.
Any other neighbour in $H$ touches either all or none of each such
clique, by shortcutting.

* If $r=10$, all ten neighbours lie in $M$ and at least 21 edges
  are missing, by the split $7+3$.
* If $r=9$ and $\delta=h$, at least 14 are missing. Otherwise at
  least eight are in $M$. If these have a seven-clique then both
  other sites miss it by shortcutting and $K_9$ exclusion. If they
  have none, already a $6+2$ split misses twelve edges.
* At $r=8$ we claim $m\ge7-(\delta-h)$. With no exceptional site
  the $7+1$ split gives seven. With one exceptional site we have a
  seven-clique and a site missing it, or at least the six missing
  edges of $6+1$. With two there are at least six sites in $M$.
  If they do not form a clique of size six we lose at least five
  edges. If such a clique exists, either another site misses the
  whole clique or both remaining sites see it all. In the latter
  case they must be nonadjacent by $K_9$ exclusion. We deal with
  this case below.

For clarity, the only situation left at fewer than five missing
edges in the last bullet has exactly six degree-twelve neighbours
and two degree-thirteen neighbours. If a seventh site had degree
twelve we would already have the six-edge loss, and the total
excess above twelve on $H$ is at most two. We have a seven-clique
including $v$, joined to two nonadjacent degree-thirteen tips.
Colour its exterior with eleven colours. Core lists have size at
least seven, at least eight at $v$, and tip lists have size at
least five. A common tip colour lets us finish the core by Hall
since six lists have at least six choices and one at least seven.
With disjoint tip lists use distinct representatives for all nine
vertices. A subset with both tips has at least ten colours, a subset
with one tip and at least one core vertex has at least seven, and
if its size is eight it contains $v$. All subsets satisfy Hall.
This contradiction proves the last bound.

## Bounding the number of very large neighbourhoods

If three lows see an edge $ab$ of $M$ and the first can choose a
nonadjacent pair inside its internal neighbourhood avoiding $a,b$,
the claim in [section 2](INTERSECTIONS.md#2-identifications-inside-i)
leaves a low diamond on $a,b$ and the other two roots, provided
the roots are pairwise nonadjacent. This applies to the following
two counts, since $r_v\ge8$ implies $t_v=0$.

**Maximum $r=8$.** When $m\le9$ for $h=8$, or $m\le8$ for $h=9,10$,
at most two lows attain eight.

* For $h=8$ three such sites see the same whole $H$. Choose a
  nonedge there, which exists by $K_9$ exclusion. Among the remaining
  members of $M$ there are at least four and there must be an edge.
  Otherwise the four belong to different clique components among at
  least six $M$ neighbours. This costs at least six missing edges
  among the four and three more for each of two others, exceeding nine.
* For $h=9,10$, each eight-set has at least seven $M$ sites. With
  only eight missing edges the $M$ sites it contains have a clique
  of size at least six, or seven if there are eight $M$ sites.
  Indeed the splits $5+2$ and $6+2$ cost ten and twelve. At $h=9$
  the first such clique has at least four members in both other
  eight-sets. At $h=10$ it has at least three, since $M=H$. The
  first eight-set has a nonedge and that nonedge uses at most one
  site of its clique, leaving a common edge to protect.

Each low with fewer than eight contributes $f_v\le14$ on average.
The only exception individually is type $(7,1)$, contributing 15.
There are at most two such sites, and one low neighbour among the
smaller types has $f_u\le\delta+1\le11$ whenever any occur.
Thus $\sum f_v\le32+14(l-2)$, also valid when $l<2$ by the
trivial bound $16l$.

**Maximum $r=9$ and $h=9$.** For $z\ge20$, at most two attain nine.
Otherwise they all see $H$. Choose a nonedge, leaving at least six
members of $M$. If six were independent, those six would lie in
distinct cliques among at least eight $M$ neighbours. The resulting
$15+2\cdot5$ missing edges exceed $36-20$. There is a protected
edge again. Hence $\sum f_v\le36+16(l-2)$.

These refinements are applied only in the stated branches of
[the finite check](orders.py).
