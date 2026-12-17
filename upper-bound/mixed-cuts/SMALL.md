# Six and seven separating vertices

Use the [probability estimate and moves](README.md) at $q=11$.
The separator consists of $s$ vertices of degree at most twelve
and initially $W=0$. Let $m$ vertices remain after the moves.
Now $W\le 2(s-m)$ and every remaining vertex has weight one or two.

## Six

If $s=6$, for $m=1,\ldots,6$ the upper bounds for the left of (1)
are respectively

$$53/5,\quad146/15,\quad46/5,\quad80/9,\quad26/3,\quad42/5.$$

Each is below eleven. These bounds use $d\le m-1$ in the table of
maximum rates at a given internal degree. Thus all vertices move,
giving a cut of size at most twelve.

## Seven

For $s=7$, the same calculation excludes $m=4,\ldots,7$ with respective
upper bounds $98/9,32/3,52/5,448/45$. If $m=0$ we already have a cut
of size at most fourteen. For $1\le m\le3$, give each remaining vertex
the side that minimises the cost of its edges to the two fixed sides.
The resulting cut has size at most

$$
 2(7-m)+\sum_{v\in S}\min(a_v,b_v)
 +\min\left(\left\lfloor m^2/4\right\rfloor,\tfrac12\sum_{v\in S}d_v\right)
$$

where $S$ now denotes the remaining vertices. The last term bounds
the crossing edges within these $m$ vertices. At $m=1$ the bound is
at most eighteen.

For $m=2,3$, enumerate unordered lists of profiles with $a\le b$
(swapping the two sides separately for this step), $d<m$, even sum
of $d$ and the remaining-vertex inequalities of the [main proof](README.md).
Keep only those with $2(7-m)+\sum c_{11}\ge11$. Among these, exactly
three lists produce an upper bound greater than eighteen. Each
produces nineteen. The [enumeration](audit.py) permits even lists
of internal degrees that are not graphical. The following are the
three exceptions.

| $m$ | Profiles with multiplicity | Graph on the remaining vertices |
| --- | --- | --- |
| 2 | $(3,8,1),(5,6,1)$ | Edge |
| 2 | $(4,7,1),(4,7,1)$ | Edge |
| 3 | $(3,7,2)$ three times | Triangle |

If the smaller outside degree occurs on the same side for every
remaining vertex, assign all vertices together to the opposite side.
This costs at most $10+8=18$ for the edge and $8+9=17$ for the triangle.
It remains to consider two vertices of opposite orientations.

## Two lists at once

Let $X,Y$ denote their random lists, after enlarging forbidden sets
as in (1). If the edge cannot be coloured, one list is empty or both
are the same singleton. If the triangle cannot be coloured, each of
its lists still has size at least one since each vertex has only ten
outside neighbours. If $|X|,|Y|\ge2$ and $|X\cup Y|\ge3$, Hall's
condition holds for all three lists and they can be coloured.
Thus in either case a necessary event is

$$
 \min(|X|,|Y|)<m-1\quad\text{or}\quad X=Y,\quad |X|=m-1
$$

where the last two conditions are taken together.

The following are upper bounds on eleven times the probability of
this event, maximised over all possible intersections of the two
available sets on **each** side.

| $m$ | Ordered outside degrees at the two vertices | Maximum | Plus crossing bound |
| --- | --- | --- | --- |
| 2 | $(3,8),(6,5)$ | $9/56$ | $10+9/56<11$ |
| 2 | $(4,7),(7,4)$ | $19/150$ | $10+19/150<11$ |
| 3 | $(3,7),(7,3)$ | $3/5$ | $8+3/5<11$ |

For completeness, [pair.py](pair.py) fixes the two available sets
on side $A$ in a canonical position for each intersection size.
This loses no cases by relabelling. If their counterparts on side $B$
have sizes $p,r$ and intersection $j$, their images are uniform on

$$
 \binom{11}{p}\binom{p}{j}\binom{11-p}{r-j}
$$

ordered pairs, by transitivity of permutations. The script counts
these directly and checks the denominator. Intersect the images with
the two fixed sets to get $X,Y$. No independence assumption is needed.

In all cases there is positive probability of avoiding conflicts on the
crossings and colouring the remaining clique. This contradicts criticality
and completes the edge-cut bound of eighteen.

## Application to thickness two

Take a minimum-order biplanar graph needing twelve colours, then
minimise its edge count. Put $D=6n-12-e(G)$. If the separator has
six or seven vertices then each of its two nonempty sides has at
least $12-s\ge5$ vertices, by minimum degree eleven. All assignments
used above only grow the sides. The [earlier cut result, pages
22–24](../two-ring-colouring/deficit/report.tex) applies, giving
$W_{\rm final}+D\ge21$. Hence $D\ge9$ for six and $D\ge3$ for
seven. Only this final paragraph uses the earlier draft.
