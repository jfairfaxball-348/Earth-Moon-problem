# One common site and two omitted sites

This is the $i=2,j=1$ case in the [intersection count](INTERSECTIONS.md).
Write $J=\{z\}$ and $I=\{x,y\}$. The cap 246 gives
$\Delta+22(e(A,C)+D)\le246$, where
$\Delta=224-22e(I)+22\delta$.

If $e(A,C)+D\le1$ use the earlier
[forest-deletion argument](../overlap/PROOF.md#4-second-cutoff-and-very-small-intersections).
Otherwise we have equality, $xy$ is an edge, and $x,y$ are low.
The [size table](orders.py) forces $n=114$, $s=61$, $s'=52$,
$\tau'=204$. In particular $D_{S'}=2$ and each of the original
pages of $S'=A\cup\{z\}$ is connected. A disconnected simple planar
graph of this order misses at least three edges from triangulation.
Recall also that $D\le1$ at this cutoff.

Put on side $A$ any of $x,y$ with at most one neighbour in $C$.
Write $X$ for these moved vertices and $U=I-X$. We have at most
four crossing edges from $A\cup X$ to $C$. We want to fix the
colour of $z$ while permuting the ten other colours. A crossing
between two endpoints already using the fixed colour would survive
every permutation. We first exclude that obstruction by geometry.

**Connection to the common site.** In the completed triangulations
each member of $X$ has a neighbour in $S'$ on each page.
Otherwise on a missing page the minimum degree of three requires
its mate in $I$, one original neighbour in $C$ and an added edge
to $C$. In particular $D=1$ is spent on that edge, so no new
$A,C$ crossing is added. The two pages have only one $A,C$
crossing in total. On the page with no such crossing the three
sites $x,y,z$ must induce a triangle, since deleting an induced
forest cannot separate a sphere triangulation. The edge $xy$
appears only on the missing page, which must therefore contain
the triangle, contradicting the absence of a neighbour in $S'$.

Contract $S'\cup X$ to $z$ on each completed page and delete $U$.
An eleven-colouring of the smaller union gives a colouring of
$C\cup\{z\}$ in which every crossing endpoint in $C$ avoids the
colour of $z$. Colour the original $A\cup X\cup\{z\}$ separately
using criticality. Align $z$ and choose a uniform permutation of
the other ten colours. The crossings together have conflict
probability at most $4/10$.

**The remaining lists.** Give vertices in $U$ only the ten free
colours. If both remain, each has two through five neighbours in
$C$ since each has at most five neighbours in $S=C\cup\{z\}$ by
maximality. With $a$ such neighbours it has at most $10-a$ on the
other side excluding $z$ and its mate. After enlarging the forbidden
sets the two available sets have sizes $10-a$ and $a$. The
[one-vertex rate](../../mixed-cuts/README.md) at internal degree
one is at most two, since
$$
 10\,\frac{1+a(10-a)/2}{\binom{10}{a}}\le2
 \qquad(2\le a\le5).
$$
The two rates together bound the probability of list failure by
$4/10$. If just one vertex remains it has at most $11-a$ contacts
on the opposite side. Its probability of an empty list is at most
$\binom{a}{a-1}/\binom{10}{a-1}\le2/10$.
Both computations allow the same permutation to govern all lists
and all crossings. There is positive probability of success,
contradicting criticality.
