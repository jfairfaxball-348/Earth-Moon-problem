# Two refinements for a single split

Use the [definitions and sources of the order-111 draft](../overlap/README.md).
A one-vertex split means a biplanar lift replacing one vertex by
two independent vertices, with a bijection on edges.

**Claim.** Let $Y$ be 12-critical of order $k\le88$ admitting such a
split, with $\psi=\rho(Y)\ge40$. Then

$$
  k\ge49,\quad \psi\le78,\quad
  (k,\psi)\notin\{(49,78),(50,76)\}.
$$

The [deficit paper, page 20](../deficit/report.tex) and
[overlap estimates](../overlap/LIFTS.md) give all this except possibly
$k=44,45,46$ with lift deficit zero, or $(k,\psi)=(50,76)$.
Indeed at lift deficit zero $\psi=132-2k$, and positive lift deficit
was already excluded through 48. At $(50,76)$ the lift deficit is two.

## The next critical graph

For these four cases $Y$ satisfies the interior estimate
$\rho_Y(C)\ge\psi+134$ for $2\le |C|\le k-2$. At 76 this is the
[through-99 lemma](../through-99/report.tex). At zero lift deficit
use the single-label reduction from
[overlap, sections 1–2](../overlap/LIFTS.md). Its component argument
uses only $|O|\ge21$, $e_Y(O)\ge5|O|-2$ and $\rho_Y(C)\le196$.
There must be at least six repeated endpoints on $O$ by triangulation,
but the single-label graph permits at most four. This precedes the
step using the lower potential threshold of 46.

A descent must exist. Otherwise the [old whole-graph count for a
split](../overlap/COUNT.md#6-the-sums) requires
$1000k\ge52073$ at lift deficit zero or $1000k\ge60885$ at two.
Let $X$ of order $l$ and potential $\eta$ be a critical graph after
this descent. It is $K_{11}$-free, with at most two exceptional sites
whose removal leaves a biplanar graph. As in
[overlap, section 3](../overlap/LIFTS.md), we have
$\eta\ge\psi+4$ and $l\le k-11$. For the omission count note that
$112p-22\binom p2>216-40$ for $2\le p\le9$.

There is no all-low ten-clique in $X$. It would contain both
exceptional sites and its exterior has at most 29 vertices. Even
after adding three edges an obstruction there would have potential
at least $264-2\cdot29-66>108$. Hence any three contacts could be
given distinct colours, contradicting the two-colour exterior palette
forced by Hall. Just two contacts would give an eleven-clique.

## Interior estimate in X

At $\eta\ge66$ use the through-99 lemma. Otherwise $\eta\ge44$,
$l\le35$. In a minimum-potential violation, with $C$ the chosen
set and $O$ the remainder, the single-label reduction gives
$|O|\ge21$ and $|C|\le14$. Use the pairing construction of
[overlap, section 2](../overlap/LIFTS.md) through the creation of a
critical subgraph by adding at most $t\le5$ edges in $C$. That step
works already at $\eta\ge44$ since $2\sigma-\eta-130\ge44t-42$
still gives $w-w_x\ge2t-1$, and $\sigma-22t\ge66$ still gives
$66+22>86$ and $66+44>108$. The critical subgraph must be
$K_{12}$, since order thirteen is impossible and order fourteen
is excluded at potential at least 66 by Gallai. Thus $|C|\ge12$.

If $C$ contains both exceptional sites the single-label critical
graph on the other side is $K_{10}$-free. Its order is between
22 and 24, and its potential at least $-2$, excluded on
[page 13 of the deficit paper](../deficit/report.tex).
Otherwise $C$ has no ten-clique. The rerouting argument in overlap
section 2 applies. A pairing using fewer than $t$ genuine new edges
must use $t-1$, and the missing edges of its twelve-clique would
have no two-vertex cover. Rerouting two disjoint ones along old
edges gives only $t-2$ additions, impossible. Thus all prescribed
pairs must yield distinct new edges. The boundary is independent
and if $t\ge2$ at most one boundary vertex can have multiple crossings.
But a twelve-clique requires at least three boundary sites to avoid
an old ten-clique, and each needs at least two crossings to supply
the missing triangle. This proves the estimate.

## One more descent

If no further descent exists, the low sites of $X$ are independent
by $K_{11}$ exclusion and protection. At least $d=(2l+\eta)/11$ of
them exist. Removing all lows leaves a graph requiring eleven colours
with at most $6l-23d/2$ edges. It contains no eleven-clique, so an
11-critical subgraph needs at least 73 edges. The only possible
budgets at least 73 are $(l,\eta,d)=(32,46,10),(33,44,10)$,
with 77 and 83 edges respectively. One extra low would already
take either budget below 73. The residual graph thus has $l-10$
vertices and minimum degree at least two. An 11-critical subgraph
on $z$ vertices needs the usual critical lower bound, and the other
$l-10-z$ sites require at least that many further edges. The
[integer check](orders.py) leaves only $l=33,z=13$ with equality
$73+10=83$. Then each of the other ten vertices has degree exactly
two in the residual graph, and so sees all ten removed low vertices.
Even after deletion of both exceptional sites there is a $K_{8,8}$,
impossible since two bipartite planar pages on sixteen vertices
have at most $4\cdot16-8$ edges.

After another descent the critical graph is non-Ore since removing
the newest merged vertex leaves no eleven-clique. Its order $f$ is
at most $l-11$ as before and its potential $\theta$ is between
$\eta+4$ and 86. It has order at least 23 by positive potential and
Gallai's bound. Integrality $2f+\theta\equiv0\bmod22$ leaves only
$(23,86)$ and $(24,84)$, as [checked here](orders.py).
Removing at most three exceptional sites leaves a $K_9$-free graph,
so [deficit, pages 14–15](../deficit/report.tex) excludes both.
This proves the claim.
