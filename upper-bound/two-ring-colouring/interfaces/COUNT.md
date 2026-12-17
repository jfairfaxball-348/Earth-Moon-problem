# Counting the payments

Use the [repeated-clique lemma and notation](README.md). Pay each
low root in $T$ from its neighbours. Write $F=200872$, $B=206528$
and $H=792176$. Each neighbour in $R\cup S$ pays $F$.
An $M$ neighbour in a selected clique of size $s$ pays from the
following table, with $t$ the number of its neighbours in $R\cup S$
capped at two.

| $t$ and $s$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 or 1 | 0 | 0 | 31472 | 49336 | 67816 | 75516 | 84976 |
| 2 | 0 | 23786 | 49336 | 62111 | 67816 | 75516 | 84976 |

## Capacity at degree twelve

A size-$s$ group uses $s$ neighbours of the paying site, including
its low root. At most one pair of groups can share any neighbours,
by the overlap lemma. For two overlapping groups use the larger size
$s$ for both payments and count $s+1$ distinct neighbours. If that
size is at least four the groups agree in their $M$ clique by the
new protection argument.

For no overlap or maximum repeated size three, enumerate multisets
of groups costing at most $12-t$ slots. Each site's payment is at
most $B$. For a repeated clique of larger size use the following
maxima. In the first column allow $11-s-t$ additional slots at a
member of the clique. In the second, when $t=0$ reduce this by
two and when $t>0$ keep the same allowance. Maximise over $t$
in each column, including the two payments for size $s$.

| $s$ | First $x$ | Second $y$ | $2x+(s-2)y$ | $sB$ |
| --- | --- | --- | --- | --- |
| 4 | 197344 | 197344 | 789376 | 826112 |
| 5 | 211148 | 203448 | 1032640 | 1032640 |
| 6 | 218848 | 200368 | 1239168 | 1239168 |
| 7 | 219288 | 201424 | 1445696 | 1445696 |

If all rotations are intact at these sites, the first column is
needed at most twice. Each site with a damaged rotation can cost at
most $x-y\le18480$ extra. Each of the $D$ added edges damages at
most four sites, the two ends and two opposite corners. The cliques
are disjoint. Consequently the $M$ payments total at most

$$ B|M|+4\cdot18480D.$$

## Receipt at a root

Use the [earlier run count](../overlap/COUNT.md#5-what-reaches-a-root).
For clarity, define gaps between successive original spokes on a page
by the presence of an added spoke between them or a newly added rim
edge. A page with a lone original spoke contributes one gap and an
empty one contributes none. Gaps at independent roots total at most
$2D$. Put $g$ for the gaps at the root and $h$ for its number of
neighbours in $R\cup S$.

With no gaps, a maximal consecutive run of $s$ members of $M$ lies
in a single $M$ clique of size at least $s$. With at least two
exceptional positions on its page every member of the run has
$t=2$ by the flanking argument of the earlier count. Otherwise use
the first row. The minima for $h=0,1,2,3$ are
$792176,851312,792176,792176$. Four exceptional neighbours suffice.
When protection fails use the separate payment of $2+h'$ exceptional
neighbours and at least $7-h'$ members of a protected clique, for
$h'=0,1$ high neighbours in $P$, as on the [first page](README.md).

With $g>0$ there are at most $1+h+g$ runs. The first row gives
at least $496160,389704$ for one or two gaps. Thus every root
receives at least $H-296016g$. These are lower bounds even when
several runs belong to one paid clique, since the table is monotone
and we use a run size only at the vertices of that run.

## The two counts

Write $Q=\sum_{z\in R}(d_G(z)-12)$. The [earlier bound on contacts
with high vertices](../overlap/COUNT.md#6-the-sums) applies, since
$F\lfloor(12+q)/2\rfloor\le B+(B+H)q$ for each $q\ge1$.
Adding the three error allowances gives

$$
 H|T|\le B(|M|+|R|)+(B+H)Q+F e(T,S)+1067696D .
$$

Here $1067696=4\cdot18480+2(296016+200872)$. For the whole graph,
$|T|=|L|-b$ and $|L|-Q=24+2D$. Hence

$$
 206528n+792176 b\ \ge\ 23968896+929712D .
$$

For the local count put $p=|P|$, $W=e(P,S)$,
$U=e(P-L,S)$ and $D_S=6|S|-12-e(G[S])$. Now
$|T|=|L|=Q+W+2D-2D_S$ and $e(T,S)=W-U$. Thus

$$
 206528p\ \ge\ 797832W-1997408D_S+200872U+929712D .
$$

[Integer checks](verify.py) and [output](checks.txt) cover the table,
slot maxima, rotation splits and arithmetic. Run with standard Python
using `python -B -S verify.py`. This draft requires mathematical review.
