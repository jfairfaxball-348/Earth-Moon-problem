# Eight degree-nine omissions require a seven-clique

**Proposed refinement of [the eight-omission theorem](EIGHT.md).**
Keep its hypotheses. If the set $M$ of reachable degree-nine
omissions has size exactly eight, then **$H[M]$ contains a
seven-clique**. The [explicit biplanar graph](ATTAINMENT.md)
attains eight with all eight positions in a clique.

Assume otherwise. The complement $J$ on these eight positions
has no vertex covering all its edges. Write $f=e(J)$. Now the
number of available incidences is
$$
 B=\sum_{z\in M}(9-d_M(z))=16+2f\le72.
$$
Retain the original colouring outside the reachable region $D$.
The same methods as in [sections 1 and 2](EIGHT.md#1-setup)
give lists of at least seven of the eight colours on $M$, and
the full eight colours on the low vertices. A nonempty matching
of $J$ can be realised by giving distinct colours to its pairs
and singleton positions. Colour pairs first.

## 1. Counting local failures

We use the following more general count from
[the earlier switching argument](EIGHT.md#3-two-disjoint-missing-pairs).
Take a uniformly random matching of size $k$, where $k=2$ or $3$.
For a particular low component $C$, consider the noncut vertices
$L$ on a specified leaf, or the entire block in the single-block
case. Let $r$ be the number of high neighbours at each vertex of
$L$. Suppose $|L|\ge3$ and at least one site is partial on $L$.

For failure the partial sites must be matched to each other,
each pair partitioning $L$ into sets of size at most two. If
there are $j$ such pairs, there are $r-j$ full sites. Let $d$
be the number of partial sites with two contacts on $L$.
If $|L|=3$ then $d=j\ge1$, and if $|L|=4$ then $d=2j\ge2$.
Larger $L$ cannot fail this test with pairs.

For each of these $d$ sites, replace its pair by a pair with
any unmatched full site. This is a nonedge in $H$ by the partial
contact rule. There are at least $(r-j)-(k-j)=r-k$ choices,
since any other pair uses at most one full site. Each image
has a repeat and identifies its unique pair between a partial
and a full site. The unmatched partial site gives the original
partner. Thus the images are distinct, giving
$$
 \Pr(C\text{ fails})\le\frac1{1+d(r-k)}.                   \tag{1}
$$
This counts matching patterns only. Neither the distribution of
colours on the pairs nor independence between different components
is assumed.

## 2. A matching of size three exists

Use $k=3$ and five colours. As in the earlier proof the only
risks are single four-cliques, each costing 20 incidences, and
multiblock components with leaf cliques of three or four noncut
vertices, each component costing at least 32. Indeed any internal
degree at most two already gives a repeat, and all-full clique
leaves with at least three noncut vertices are impossible.

For a single four-clique $r=5$ and $d\ge2$ in (1), giving at
most $1/5$. For the other case $r=5,d\ge1$ or $r=4,d\ge2$ gives at
most $1/3$. The budget 72 allows three singles, one multiblock
case with at most two singles, or two multiblock cases and
no singles. The sum is below one in all cases.

## 3. Maximum matching size one

Since no single vertex covers all edges, $J$ is a triangle plus
isolated vertices. Give the triangle a common colour, and the
other five positions distinct colours. This is possible by the
list sizes. Each of these five positions has degree seven in
$H[M]$, so it can have only two low neighbours. The budget is 22.

Degree zero or one in a low component already suffices. At a
leaf or single block with at least three noncut vertices, any
full contact must belong to the triple. Thus a required palette
of at least two colours is impossible there. A palette of one
would require covering at least seven vertices with at most
three partial sites, or an all-full large clique, both impossible.
A leaf triangle would still contribute ten to the block sum, so
two would require 28 incidences. This deals with every component.

## 4. Maximum matching size two

Here $f\le13$, so $B\le42$. For a quick proof fix two disjoint
edges. Their four endpoints meet all edges. At most four edges
run from each pair to the four outside vertices, since the
bipartite graph from that pair to the outside has matching number
at most one. This gives $6+4+4=14$. Equality would require a
complete graph on the four endpoints and all outside edges of
each pair concentrated at one endpoint. Match those two endpoints
outwards to distinct vertices and the remaining two to each other,
a contradiction.

Use two pairs, hence six colours. An internal degree of zero or
one suffices automatically. Single cliques of size five or more
and leaves with at least five noncut vertices in a clique have
already been excluded as risks by the local tests. A single
long odd cycle cannot have partial sites in a failing assignment.
With six full sites each having at least five contacts, any
nonedge between those sites can repeat a colour by the greedy
list argument below, and a clique of six gives degree at least
ten. Thus there is no such risk. The remaining risks are single
triangles (18), single four-cliques (20), or one multiblock case
(at least 28). There are at most two risks, and if two, both
are single cliques.

### Six full contacts

Suppose six high sites $X$ see all of a single triangle $C$.
In a colouring outside $C\cup X$ inherited from $H-C$, their
lists have sizes at least $2+d_X(z)$. Any nonadjacent pair
must have disjoint lists by greedy completion on $X$. This same
argument works for six full contacts with $a_z\ge4$ on a low
component when a repetition would suffice, with list sizes at
least $3+d_X(z)$.

For a maximal independent set $I$ of $X$, the list sizes sum
to at least $6+|I|$ in the triangle case, since $I$ dominates
the other sites. With four or more contacts they sum to at least
$6+2|I|$, forcing a clique. In the triangle case there is a
nonedge by the nine-clique exclusion. Every nonedge is a maximal
independent set and its two vertices have no common neighbour
by equality in this sum. Hence $X$ is two disjoint cliques.
Their lists are complementary and uniform within each clique.
No vertex outside $C\cup X$ touches both cliques.

Some size-two matching hits $X$, meaning it has a pair inside
$X$. If both cliques have size at least two take two disjoint
cross pairs. Otherwise the missing pairs include a star on five
leaves. Some edge of $J$ misses its centre, by the matching
number. Extend that edge by one of the five.

Two such triangles cannot both occur. Their six-sets intersect
in at least four vertices. Since the other triangle cannot touch
both cliques, the intersection lies in one clique of size at
least four. Its vertices already have six low neighbours, so
the clique has size exactly four and all four are saturated.
These four therefore have no neighbours in the other four high
positions, giving a matching of size four in $J$.

### Single cliques with partial sites

Formula (1) gives failure probability at most $1/5$ for a
triangle with a partial site and at most $1/7$ for a four-clique
with a partial site. If all the risks are of these kinds, their
sum is less than one. In the presence of a single triangle with
six full contacts $X$, begin with a matching that hits $X$.
If necessary repair the other component by the switch of
section 1. If the pair being changed was the only hit, its
double site belongs to $X$, and at least one of the at least
$r-2\ge3$ free full partners also belongs to $X$, since only
two sites are outside $X$. Choose that partner. This satisfies
both components.

### A multiblock risk

Only this risk needs attention among components with minimum
degree at least two. A leaf with at least three noncut vertices
and a partial site is handled by (1) with $r\ge4$. A longer odd
cycle leaf with all six contacts full would force these six to
form a clique by the preceding list calculation. Each can afford
only four contacts, and those are saturated by this leaf.
Deleting its four noncut vertices then separates the six sites
from the cut vertex. This contradicts the separator argument
below. Thus we may take all leaves to be triangles.

A partial site on a leaf triangle requires one or two specific
pairs of partial sites, allowing either way of pairing four
partial sites when compatible. If there are four such sites,
every failing matching is entirely on them. Any edge outside
that four-set in a size-two matching suffices. If every size-two
matching lies inside the four-set, fix one of them. An edge with
an endpoint outside the set misses at least one edge of this fixed
matching, so no such edge can exist and $f\le6$.

If there are two partial sites, only matchings containing their
particular pair can fail. If this pair belongs to every size-two
matching, $f\le8$. To see this fix such a matching $ab,cd$
with mandatory pair $ab$. If no other edge touches $a,b$, the
other edges are pairwise intersecting on six vertices, giving
at most five. Otherwise, say $ac$ is present after relabelling.
Every edge disjoint from $ab$ must then contain $c$. If there
are at least two such edges, any other edge from $a,b$ must
go to $c$, giving at most $1+2+5=8$ edges. If $cd$ is the
only one then every other edge touches both $ab$ and $cd$,
apart from those two themselves, giving at most six.

Whenever $f\le8$, the multiblock risk consumes at least 28 of
the at most 32 available incidences, leaving too few for any
other component. Use just one pair avoiding the specified partial
pair or, when four partial sites were required, any one pair.
Seven groups suffice and there is no further component to check.

Finally suppose all leaves are triangles with six full contacts.
If $X$ is one such six-set containing an edge of $J$, then it
can be hit by a size-two matching unless $f\le6$. Indeed if
$ab$ is such an edge and cannot be extended, every edge of $J$
meets $a$ or $b$. If there is no extendible edge in $X$, use
the fact that every size-two matching pairs the two positions
outside $X$ to $a,b$. Each further edge in $X$ must meet both
pairs of this matching, hence is $ab$. There are at most four
more edges to the outside. When $f\le6$ just use $ab$ by itself
as before.

If every leaf has a clique of six contacts, any two such cliques
intersect, and a common site sees four noncut vertices as well
as all other sites of the union. Thus the two sets are identical
and saturated. Deleting the four noncut vertices separates this
clique from the rest of $C$.

For both separator applications take a 9-critical subgraph of
$H$. It contains all the vertices concerned and the incident
edges of every low vertex. The four deleted vertices are low
so their [separator weights](../mixed-cuts/README.md) sum to
four, whereas eight are required. This rules out the last risk and
proves the refinement.

## Numerical cross-check

Run `python -B -S eight.py` here. The [test](eight.py) checks
the probability sums and the three small matching bounds in
section 4 without using the proof of those bounds. It fixes two
disjoint edges. On either edge's endpoints versus the other four
vertices outside the matching, the allowable edge sets are stars
or empty, giving 35 possibilities. There are four free edges
between the two matched pairs. Of $16\cdot35^2=19\,600$ cases,
9,660 have no matching of size three. A graph with $r$ matchings
of size two has weight $210/r$ here by double counting the 210
possible labelled choices of the fixed matching. This gives
247,534 labelled graphs. The [output](eight.txt) confirms
the upper bounds of eight edges with a mandatory pair, six with
all matchings on four sites and five when a six-set containing
an edge cannot be hit by a size-two matching. The graph-theoretic
reductions are separate from this check.
