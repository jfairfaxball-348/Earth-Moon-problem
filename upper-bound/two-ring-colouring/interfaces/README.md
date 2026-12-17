# How repeated cliques meet the rest of a triangulation

Research draft, 16 December 2026. The [order argument](ORDERS.md)
proposes that **every biplanar graph on at most 114 vertices is
eleven-colourable**. A counterexample would need at least 115 vertices.
This relies on earlier drafts and requires independent mathematical
review. The unrestricted interval remains 9–12.

This page and [the count](COUNT.md) strengthen a conditional estimate
at every order, starting with the [overlap argument](../overlap/COUNT.md).
The proof for orders 112–114 uses the local form of that estimate.

## Reading and checking the draft

* [Order proof](ORDERS.md) and [one-split estimates](LIFTS.md).
* [Small intersections](INTERSECTIONS.md), [one shared vertex](ANCHOR.md)
  and [neighbours of low vertices](CONTACTS.md).
* Run the commands below with standard Python 3.10+ in this directory.
  The outputs are [checks.txt](checks.txt), [orders.txt](orders.txt)
  and [crosscheck.txt](crosscheck.txt), respectively.

~~~sh
python -B -S verify.py
python -B -S orders.py
python -B -S crosscheck.py
~~~

[The additional calculation](crosscheck.py) enumerates partitions of
slots, actual broken rims and full multisets of non-low neighbour counts.
This sometimes gives stronger estimates than the relaxed counts used
in the proof. For example, at 14 interior vertices it gives 60 in
place of 61, both below 62. These checks cover finite arithmetic only.

## Estimate at all orders

Let $G$ be 12-critical and biplanar, with deficit $D=6n-12-e(G)$.
At a low vertex (degree eleven) delete it and identify two nonadjacent
neighbours. This produces a graph requiring at least twelve colours.
Call the root good if **for each** pair there is a 12-critical subgraph
on the entire quotient vertex set. Let $b$ count the other low roots.

**Claim.**

$$206528n+792176 b\ \ge\ 23968896+929712D.$$

In particular, through order **116** a twelve-chromatic example
would require a critical subgraph with at least one failing root.
This conclusion does not by itself exclude that order range.

The [previous count](../overlap/README.md) paid attention to pairs
of low vertices using the same edge. Here a second low vertex using
a whole clique makes it harder for **other** low vertices to use the
remaining edges. A triangulated rotation must pass from inside the
clique to outside it, and a colour constraint forbids some edges at
that transition.

## Setting for both versions of the count

Use $L,M,R$ for degrees eleven, twelve and at least thirteen. In the
global count put $P=V(G)$, $S=\varnothing$, and let $T$ be the good
roots. In the local count use the exact hypotheses of
[section 3 of the overlap argument](../overlap/COUNT.md). In particular
$P=V(G)-S$, the three degree sets are restricted to $P$ using total
degrees, and $T=L$. The estimates here do not require a split lift
and are claimed **only for an actual biplanar graph**.

The following facts apply in both cases.

* $T$ is independent. At $v\in T$ the neighbours in $M$ form
  disjoint cliques. A path of length two inside its $P$ neighbourhood
  with middle in $M$ has adjacent ends.
* Pay from **whole** $M$ cliques at roots. Use all these cliques in
  the global count. In the local count omit those containing a pair
  for which simultaneous protection fails. As shown in the earlier
  argument, when this happens at a root with fewer than four
  neighbours in $R\cup S$, two neighbours are in $S$ and at least
  $7-h$ degree-twelve sites form a protected clique, where
  $h=|N(v)\cap R|\le1$.
* Each paid edge has at most two common neighbours in $T$. At any
  $a\in M$ all paid edges incident to $a$ with two such common
  neighbours have the same pair. These assertions follow from
  [sections 1–3](../overlap/COUNT.md).

We need the following extra detail. In an $M$ clique $C$ of size
at least four at a root $v$, any two or three members can be protected
together. For the global count, after excluding three members there
are still eight neighbours, which cannot form a clique with $v$.
For the local count suppose there were no allowed nonedge avoiding
the specified members. The remaining $P$ neighbours are a clique
and include a member of $C$. Shortcutting through this member puts
all $P$ neighbours together in a clique with $v$. With $a_0$ the
number of $P$ neighbours and $b_0=11-a_0$, we have $6\le a_0\le7$.
The remaining $P$ neighbours all have at least $b_0$ contacts in
$S$, by the allowed mixed-pair rule or by having five already.
Apply the potential test just to $v$
and the remaining $P$ neighbours. They form a clique of size
$m\ge a_0-2$ with at least $mb_0$ contacts. Already
$22((m-1)/2+b_0)>130$ for $(a_0,b_0)=(6,5)$ or $(7,4)$.
This contradicts the local maximality assumption.

If $v,w\in T$ use the same edge $ab$ in such a $C$ then they use
the same entire clique. Protect $a,b,c$ at $v$ for each other $c\in C$.
In the resulting critical graph the three become low and $w$ stays
low, retaining its edges. If $w$ missed $c$ there would be an induced
diamond among low vertices, contrary to Gallai's theorem. Thus $w$
sees $C$ and symmetry gives equality. This works even if the second
clique was not initially selected for payment. Consequently the
repeated cliques of size at least four are pairwise vertex-disjoint
as sets of $M$ sites, since the pair of roots at a site is unique.

## The palette at a repeated clique

Write $s=|C|$, with $4\le s\le7$. Put
$E=G-(C\cup\{v,w\})$. In any eleven-colouring of $E$ the lists at
the $s+2$ removed vertices have size at least $s$. All the lists at
$C$ must be the same $s$-set $K$, and one of the two tip lists at
$v,w$ must equal $K$.

Indeed, if the tips have a common colour, use it twice. Failure on
the remaining clique forces identical lists of size $s-1$ after
removing that colour by Hall's theorem, proving the clique assertion.
If their lists are disjoint, try distinct representatives for all
$s+2$ lists. A deficient set needs at least $s+1$ members and cannot
contain both tips, whose lists together have size at least $2s$.
Thus all clique lists and one tip list equal the same $s$-set.
Finally if both tips can use colours outside $K$ they may do so
and leave $K$ for the clique, impossible. This proves the assertion.

In particular each clique vertex has $11-s$ distinct exterior
colours, the same palette at every clique vertex. Any exterior
vertex touching some but not all of $C$ cannot change colour alone
in $E$, since one palette would change or lose distinctness while
another stayed fixed. Such a vertex has at least ten neighbours
in $E$. A vertex in $M$ touching all $C$ but neither tip is also
impossible. It has at most $12-s$ neighbours in $E$ and hence at
least $s-1\ge3$ choices with the rest fixed. They give distinct
palettes while the two tip lists remain fixed, contradicting the
tip assertion.

## The two unused neighbours

At $a\in C$ exclude the $s+1$ neighbours in
$(C-a)\cup\{v,w\}$. Any other paying group at $a$ consists of
a low root $u$ and its other clique members. The groups are disjoint
and outside the excluded set by the uniqueness of the repeated
pair. Vertex $u$ sees no other member of $C$ since the edge from
$a$ to that member would have three common roots. It misses both
tips by independence. Thus $u$ has degree ten in $E$ and its ten
neighbours there use the ten other colours.

Every other member $y$ of this paying group misses both tips.
Otherwise $y$ is in the same $M$ clique as $a$ at that tip. Moreover
$y$ cannot change colour alone in $E$. Such a change would destroy
the ten distinct colours at $u$, which are required in every
colouring of $E$. If $y$ saw a second vertex of $C$, it would
have degree at most ten in $E$, hence exactly ten with all ten
other colours. The adjacent $u,y$ could exchange colours in $E$.
The palette at $a$ would be unchanged, while the second clique
vertex sees $y$ and misses $u$, impossible. Thus **no vertex in
an additional paying group sees an excluded neighbour**.

Now suppose $a$ has no neighbour in $R\cup S$. Any exterior neighbour
of $a$ also misses both tips. For an $M$ vertex this follows from the
clique property, and for a low vertex from independence in the local
case or goodness of the tips in the global case. No such neighbour
can see two other members of $C$. It would be a partial contact
with fewer than ten neighbours in $E$, or the forbidden complete
contact above.

Complete the two pages separately to triangulations. A rotation at
$a$ is intact if every spoke and every rim edge in it is original.
Suppose both rotations are intact. If one page at $a$ contains
both excluded and exterior neighbours, a cyclic transition between
the two needs an exterior neighbour outside all paying groups.
There are at least **two distinct** such neighbours. If the same
exterior vertex served both transitions it would be alone on that
side of the rotation and adjacent to two distinct excluded vertices,
unless there were just two neighbours on the page. A triangulation
here has minimum degree at least three. This proves the reservation
of two slots in the count below.

If no page mixes the two kinds, all $s+1$ excluded neighbours occur
on one page. At most two members of $C$ can have all their excluded
neighbours on one page, even if the choice of page is allowed to
vary. The edges between them force a common choice, and three
such members would give a $K_{3,3}$ on that page with the two tips
and a fourth member. This is the use of $s\ge4$.

Continue with [the weights and sums](COUNT.md).
