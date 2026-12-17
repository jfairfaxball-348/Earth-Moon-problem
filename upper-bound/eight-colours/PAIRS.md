# Excluding exactly two isolated triangles

**Proposed theorem, 17 December 2026.** Let $G$ be vertex-critical
of chromatic number twelve, without a nine-clique and with maximum
degree at most twelve. Partition it into a three-colourable set $A$,
an eight-colourable set $B$ and one omitted vertex. Minimise $e(A)$.
Then **every minimum contains at least three triangle components
in $G[A]$**.

This is a research draft. No order bound occurs. The argument
does not exclude more triangle components or degrees above twelve.
The [matching lemma](MATCHINGS.md) has a short proof and two
numerical cross-checks. The proof as a whole needs independent
mathematical review.

## 1. The fixed graph and its palette

By [the first theorem](TRIANGLES.md) the minimum number of triangle
components among these minima is at least two. Assume equality.
Use [section 1 of the replacement minimum](MINIMUM.md) with a
clean start $x$. We have two isolated triangles $F,E$ in $A$ and
a fixed graph $H=G-A$ needing nine colours. Fix an eight-colouring
of $H-x$. Follow all sequences of single moves in $H$ starting
from it. At the omitted vertex one can take a neighbour's colour
if that neighbour is its only source, leaving the neighbour omitted.

Let $D$ be the set of all omissions reached, including $x$. Each
has degree eight or nine in $H$. Write $M$ for those of degree nine
and call members of $D-M$ low in this note. By section 1 cited above,
$M$ is the disjoint union of two cliques $P,Q$ of sizes $p,q\le5$,
complete to $F,E$ respectively. All contacts in $A$ of a member of
$M$ are precisely its designated triangle. Edges between $P,Q$
are allowed. The restriction to reachable vertices only shrinks
the two cliques given by that argument.

The colours outside $D$ do not change in the sequences. At an
omission, all eight colours occur at neighbours. At least seven
are single, hence their sources are in $D$. All neighbours of a
low site lie in $D$. At $z\in M$ the fixed exterior neighbours
use at most one colour, since they cannot be single. Thus after
fixing the original exterior we have lists of size at least
seven on $M$ and the full eight colours at low sites.

We will colour $M$ from these lists so that **every** connected
component on the low vertices can be coloured. Such a component
$C$ is an entire component of degree-eight vertices of $H$ since
an omission there can pass to every neighbour. Its boundary
$Z=N_H(C)-C$ is contained in $M$. Any 9-critical subgraph of $H$
contains $D$ and every edge at a low vertex by minimum degree.
Consequently $C$ is a Gallai tree. Its number of edges to $M$ is

$$
 b(C)=8+\sum_{\text{blocks }J\text{ of }C}\big(8(|J|-1)-2e(J)\big)
$$

as in [the small-boundary argument](FIVE.md). All terms are
nonnegative. A clique block adding $t$ vertices contributes
$t(7-t)$, and an odd cycle of length $s\ge5$ contributes $6s-8$.
The additional restrictions we need on these components are
proved in [BLOCKS.md](BLOCKS.md).

## 2. Equal colours in pairs

Let $m=p+q$ and let $h$ be the largest clique size on $M$. We use
two restrictions from [the overlap lemma](OVERLAP.md).

* There is no eight-clique on $M$, nor a vertex in $H-M$ seeing
  all of any seven-clique on $M$. Either would give an eight-clique
  in $H$ containing at least four members of $P$ or of $Q$.
  Those four and their designated triangle make a seven-clique
  intersecting it in exactly four vertices.
* If $p=5$, a seven-clique of $M$ cannot contain exactly four
  members of $P$, by intersecting it with the eight-clique $F\cup P$.
  Likewise at $q=5$.

On $P,Q$ form the bipartite graph of missing cross pairs. A matching
of size $r$ gives $m-r$ colour groups by pairing its endpoints and
using singletons otherwise. By the bipartite matching and vertex
cover theorem the maximum matching size is $m-h$, since a complement
of a cover is a clique of $G[M]$. Each pair has a common list of
at least six colours, each singleton at least seven. We can use
different colours on the groups whenever there are at most seven.
Give the at most five pairs colours first, and finish greedily.

We may prescribe one missing pair in a matching, or leave a
specified vertex unpaired, at a cost of at most one extra group.
Start with a maximum matching, remove any conflicting pairs and
insert the prescribed pair if applicable. For an unpaired vertex
only delete its pair. We can always drop more pairs if needed.

The incidence budget at $z\in M$ is $9-d_M(z)$, so
$$
 \sum_C b(C)\ \le\ \sum_{z\in M}(9-d_M(z))
 \ \le\ m(10-m)+10(m-h).                                  \tag{1}
$$
Indeed each site of a minimum cover accounts for at most five
missing pairs. The sum is also at most
$p(10-p)+q(10-q)\le50$. At $h=6,7$ the right hand side of (1)
is at most 40, 30 respectively.

## 3. The components to satisfy

The [block analysis](BLOCKS.md) gives the following complete list of
sufficient tests. A marked set consists of neighbours in $M$ of a
specified low vertex. It suffices to place a pair of the matching
inside that set, producing a repeated colour there. This leaves a
list strictly exceeding the internal degree. Colour towards that
vertex on a spanning tree.

| Component case | Lower bound on $b(C)$ | Sufficient test |
| --- | ---: | --- |
| One low vertex | 8 | Hit its marked eight-set |
| A leaf of internal degree one, including a single edge | 14 | Hit one marked seven-set |
| A single triangle | 18 | Hit its marked six-set, necessarily $h\le5$ |
| A single four-clique | 20 | Use at least six colours on $M$, necessarily $m=10$ |
| Remaining trees of blocks | 28 | Prescribe one pair or leave one specified vertex unpaired |

In the last line we use either a repeated colour at a low vertex
or a colour unique on $M$ at a specified site. The latter makes
the lists at two noncut vertices of a leaf block differ.

## 4. Meeting all tests at the same time

With at most $s-1$ colour groups, any marked $s$-set has a repeat.

**Last line present.** There is at most one such component, since
$2\cdot28>50$. For $h\le6$ use its test at the cost of at most
one extra group, so at most seven in total. At $h\le5$ this uses at most six groups
and hence hits all seven- and eight-sets. If a four-clique is
present use exactly six, possible because $m=10$. If a single
triangle is present and six groups were needed, a separate
argument is required below. At $h=6$ at most twelve incidences
remain, so only a singleton could remain and it is satisfied.

At $h=7$ the last line uses at least 28 of the at most 30
incidences. Hence there is no other component and there are at
most two edges from $M$ to $H-D$. When the test uses eight groups,
at least $16-m\ge6$ are singletons of the matching. At least one
has all eight colours available. Leave it to the end of the greedy
assignment in section 2.

**Last line and a single triangle.** Here $h\le5$. If the last
line has a vertex with at least six contacts to $M$, a maximum
matching uses at most five colours, satisfying both components.
Otherwise the single triangle requires six full sites by the
[block analysis](BLOCKS.md). The other component
has no leaf of degree one, no leaf triangle, and no longer odd
cycle leaf, by the assumption on contacts. Its two leaves each
contribute at least twelve. The total demand is at least
$32+18=50$, so $p=q=5$, there are no edges between $P,Q$, and
all incidence budgets are exhausted. The only leaves possible are two four-cliques.
Every other block would have to contribute zero, so would be
an eight-clique. Such a block sharing a cut vertex with a leaf
would already give degree at least $7+3>8$. Thus the two leaves
share a single cut vertex.

Four of the ten high sites miss the triangle. Each must use all
five of its free incidences on the two four-cliques. With more
than two contacts to their component such a site sees all or
none of the three noncut vertices on each leaf. Including the
possible contact at their common cut vertex gives only
$0,1,3,4,6,7$ contacts, ruling out five.

**No last line.** For $h\le5$ use at most five colours unless
a four-clique component is present, in which case use six. In
this latter case at most one single triangle can occur since
$20+2\cdot18>50$. If present, prescribe a nonedge among its
six neighbours, which exists by $h\le5$, then take six groups.
At $h=6$ just use six groups, since no single triangle occurs.
At $h=7$ the only marks needed are seven- and eight-sets.
The [matching lemma](MATCHINGS.md) supplies a maximum
matching hitting all the marks. Its seven colours also satisfy
any four-clique.

In all cases a colouring of $D$ compatible with the fixed exterior
gives an eight-colouring of $H$, a contradiction. This excludes
the two-component case under the stated hypotheses.
