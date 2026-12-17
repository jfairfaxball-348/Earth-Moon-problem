# Comparing omitted sets

This concludes the [order-111 draft](README.md). We use
[the counting lemma](COUNT.md) and [the potential estimates](LIFTS.md).
The purpose of the comparison is to obtain the local hypotheses of the
counting lemma from criticality. No quotient is assumed biplanar.

## 1. Setup

Suppose a biplanar graph on at most 111 vertices needs twelve colours.
Choose $G$ of minimum order $n$, then minimum size. It is 12-critical.
Fix two edge-disjoint planar pages and put
$$
 D=6n-12-e(G),\qquad \phi=264-2n+22D=\rho(G).
$$
We have $42+22D\le\phi\le86$, so $D\le2$. The interior estimate
$\rho_G(S)\ge\phi+134$ for $2\le|S|\le n-2$ holds by the
[critical-cuts lemma](../critical-cuts/report.tex) for $D\le1$,
and by the through-99 lemma at $D=2$. For a cut with at least three
vertices on each side we use $W+D\ge21$ from the
[deficit note](../deficit/report.tex).

If every low root has a spanning choice for each pair, the whole
graph count (2) gives $1000n\ge111432+4406D$, impossible. Thus there
is a descent as defined in [LIFTS.md](LIFTS.md). For **any** descent
to $Y$ restore its two terminals in its vertex set $S'$, with
$P'=V-S'$, $k=|Y|$, $\psi=\rho(Y)$ and $a=e_G(S')-e(Y)\ge0$.
Then
$$
 \phi+134\le \tau'=\rho_G(S')=\psi+130-22a\le216,\qquad
 \psi\ge\phi+4+22a\ge46. \tag{6}
$$
The quotient $Y$ is $K_{10}$-free since deleting its merged vertex
leaves a subgraph of $G$. It has a biplanar one-vertex split by
retaining one edge per quotient edge. Also $|S'|\ge24$ by
$\rho_G(S')\ge264-2|S'|$. Already (6) rules out $D=2$.

## 2. The comparison

We will make two choices of a cutoff $B$ and a set $S$ of maximum size
with $2\le |S|\le n-2$ and $\tau=\rho_G(S)\le B$. Both times all
descent sets $S'$ satisfy $\tau'\le B$. Let $P=V-S$, $p=|P|$.
Since $B\le216$, we have $p\ge10$ by
$112p-22\binom p2>174$ for $2\le p\le9$. Maximality implies that
each vertex in $P$ has at most five neighbours in $S$ and that adding
any clique of at most eight vertices of $P$ cannot decrease the potential.

Take a low $v\in P$ and an allowed pair as in COUNT section 3.
Suppose a critical choice omits another $P$ vertex. It is a descent.
Write
$$
 I=P\cap P',\quad J=S\cap S',\quad A=P-P',\quad C=S-S',
 \qquad i=|I|\ge2,\quad j=|J|.
$$
At least one terminal lies in $A$. Direct edge counting gives
$$
  \tau+\tau'=\rho_G(J)+\rho_G(V-I)+22e(A,C). \tag{7}
$$
We have $\rho_G(V-I)>B$ since this set strictly contains $S$.

Suppose $j\ge2$. If $|A|\ge3$, the image of $J$ in $Y$ is
injective and misses $|A|-1\ge2$ vertices. At most $a$ edges of
$G[J]$ may be lost in passage to $Y$, counting duplicate edges
among the losses. So whenever the interior estimate applies there,
$$
 \rho_G(J)\ge \psi+134-22a=\tau'+4.
$$
This contradicts (7). This cancellation of the loss term is important
when the potential at the first identification is below 58.

If $|A|=2$ and both sites are terminals they have together at most
ten neighbours in $S'$ other than the terminals, impossible at the
merged vertex. With just one terminal in $A$, its mate lies in $J$.
A nonterminal in a two-site $A$ has degree at most six in the lift.
For $|A|=1$ the sole site $x$ is a mixed terminal with at most four
neighbours in $S'$. But (4) in $G$ applied to $S'-x$ gives
$22d_{S'}(x)\ge\phi+134+130-\tau'\ge90$, again impossible.

## 3. First cutoff, excluding small omitted sets

Take $B=216$. Suppose $p\le20$. Then $j\ge24-p\ge4$ for every
descent, and the small-complement estimate in LIFTS section 1 suffices
in section 2 since $|A|-1\le19$. Therefore every allowed pair retains
the required sites in $P$. Apply (3) of COUNT. Put
$D_S=6|S|-12-e(G[S])$. Since
$$
  2p+22D_S=\tau-264+2n\le174 ,
$$
we have $D_S\le7$ at $p=10$ and $D_S\le6$ at $11\le p\le20$.
Using $W\ge21-D$ and dropping $940U$ gives
$$1000p\ge77763-9286D_S+703D.$$
This is too large in both ranges. Hence **every descent omits at
least 21 vertices**. In particular $k\le89$.

There is one arithmetic endpoint to check before invoking the
88-site lemma. If $k=89$, then $n=111$, $|P'|=21$ and
$\tau'\le216$. In the preceding maximum-size argument $p\le21$,
$j\ge3$, $|A|-1\le20$ and $D_S\le6$. The same lower bound is
at least 22047, which still contradicts $p\le21$. Thus $k\le88$.
By the one-split lemma and (5) we now have
$$
  k\ge49,\qquad \tau'\le208,\qquad
  |S'|=50\ \Longrightarrow\ \tau'\le186. \tag{8}
$$
For the last implication use $\psi=132-2k+22D_Z$ with $k=49$,
$\psi\le78$ and the exclusion of $\psi=78$.

## 4. Second cutoff and very small intersections

Take $B$ to be the largest $\tau'$ actually attained by any descent.
Use a new maximum-size $S$ at this cutoff. Then $|S|\ge|S'|\ge50$
for every descent. The interior estimate in $Y$ now applies by LIFTS
section 2. So the only possible failure of retention in section 2
has $j=0$ or $1$. We have $i\le11+j$.

Put $\delta_I=\sum_{x\in I}(d_G(x)-11)$ and $W_I=e(I,V-I)$. Write
$\Delta_I=\rho_G(V-I)-\phi$. Two expressions for it are
$$
 \Delta_I=112i-22(e_G(I)-\delta_I)
          =11(W_I+\delta_I)-9i . \tag{9}
$$

**Disjoint sets.** If $j=0$, $W_I+2e(A,C)$ is the sum of the two cut
sizes. Hence (7) gives
$$416\ge42+462-9i+11\delta_I.$$
This requires $i=10$ or 11, with $\delta_I\le0$ or 1 respectively.
But $e_G(I)-\delta_I$ must be at least 34 or 39 respectively by (9).
Ten or eleven low vertices have at most 31 or 34 edges by Gallai's
forest theorem. For ten lows and one degree-twelve vertex the lows
have at most 27 edges if there is no eight-clique. If there is one, the
degree-twelve vertex can see at most two of its sites by the partial
contact bound below, and at most four lows altogether. Both estimates
are insufficient.

Here and below a forest of clique and odd-cycle blocks of maximum
clique size $r\ge3$ has at most
$q\binom r2+\binom{t+1}2$ edges on $m$ sites where
$m-1=q(r-1)+t$, $0\le t<r-1$. Root the block trees. Each block using
$b$ new vertices contributes at most $\binom{b+1}2$ for $b\le r-1$.
A long odd cycle with $b$ new sites contributes $b+1$ edges, dominated
by splitting $b$ into twos. Concentrate the remaining clique increments
by convexity. For a low clique, lists in every exterior colouring are
identical of size one less than the clique by Hall. A site touching
some but not all of it cannot be recoloured alone, since the excluded
palettes would differ or a duplicate would occur. Thus it has at least
ten neighbours outside the clique. In particular a degree-twelve site
has at most two partial contacts.

**One common vertex.** Now (7) gives
$$\Delta_I+22e(A,C)\le244-22D.$$
At $3\le i\le8$ even the complete graph in (9) exceeds this.
At $i=2$ we have $e(A,C)+D\le1$. Complete the pages. In a page
with no $A,C$ edge the three sites $I\cup J$ must form a triangle.
Indeed deleting an induced forest cannot disconnect a sphere
triangulation. One can delete leaves successively, or observe that
the complement of an embedded forest is connected and follow a path
across the remaining triangles. In the second page, if there is no
$A,C$ edge, we would need all three triangle edges shared, impossible
with $D\le1$. If there is one such edge, the three sites are independent
there since the only possible addition was spent on that crossing
(or $D=0$). Delete these three and one endpoint of the crossing.
This deletes an induced forest but separates the two large surviving
sets, again impossible.

For $i=9$ we require $e_G(I)-\delta_I\ge35$. At most one site can
be non-low, and even one would require a nine-clique. For $i=10$ we
require at least 40. There are at most 43 edges by $K_9$ exclusion,
so at most three sites are non-low. With zero or one, the low forest
bound suffices. With two, the eight lows have at most 22 edges unless
they form a clique. In that case each outside site is partial and sees
at most $2+(\delta_I-2)\le3$ clique members. With three non-low sites
all are degree twelve and the seven lows must form a clique, since
otherwise at least five edges are missing among them. To attain 43 edges
each of the three must see all seven by the partial-contact rule. They
must then be independent by $K_9$ exclusion, which loses three edges.

For $i=11$ the smaller set $S'$ has order 50. Hence (8) gives
$\Delta_I\le222$ and $e_G(I)-\delta_I\ge46$. This case is addressed
by the sharper calculation below together with $i=12$.

## 5. Comparing a third choice

For $i=11$ we first sharpen the previous bound. If $|S|=51$, its
potential is at most 206 by integrality and the cutoff 208. Thus
$\Delta_I\le220$. If $|S|=50$, every descent set has order 50
and the cutoff itself is at most 186. At $i=12$ both sets necessarily
have size 50, so $\Delta_I\le200$. In all cases no site in $I$ has
more than five contacts to $S'$. This follows by maximality when both
sets have size 50. If $|S|=51$ and such a site existed, adding it to
$S'$ would give a set of lower potential meeting $S$ in one vertex,
with omitted intersection of size ten. The ten-site argument above
uses only (7), (9) and the potential bounds, so applies to this new
pair of sets too.

No low vertex in $I$ with a low neighbour in $I$ can have nine or
more neighbours there. Otherwise choose a nonadjacent pair in $I$
among those neighbours avoiding the low neighbour. The latter must be
omitted with the root in any critical choice, giving a descent set
$S''$. Compare it with $S$. By section 2 it meets $S$ in at most one
site. It must therefore meet $S'$ in at least two sites, since it has
at least 50 sites and only $|I|$ sites lie outside $S\cup S'$.
Compare it with $S'$ instead. Both terminals lie in $S''-S'$. If
these are its only sites there, they see at most ten sites in $S'$
together. Otherwise (4) applied in the new quotient and (7) yield a
set $S'\cup S''$ of potential at most $\tau'-4$ missing at least
the two low vertices. It has at least $50+3> |S|$ vertices, impossible.

Write $h$ for the number of non-low sites in $I$. From (9),
$h\le\delta_I\le\lfloor(\Delta_I+9i-231+11D)/11\rfloor$.
The upper limits on $\Delta_I$ above decrease by $22D$, hence
$h\le8$ for $i=11$ and $h\le7$ for $i=12$. Low vertices without low
neighbours there have at most $h$ internal neighbours. Therefore
$$
  2e_G(I)\le8(i-h)+(i-1)h .
$$
At $i=11$, (9) requires $e_G(I)\ge46+h$, so $92+2h\le88+2h$.
At $i=12$ it requires $e_G(I)\ge52+h$, so $104+2h\le96+3h$.
Both fail. This completes the retention argument.

## 6. Closing the count

Apply (3) to the second maximum-size set. Now $|S|\ge50$ and
$|S|\ge28+11D_S$ by the cutoff. Consequently
$$
 1000n\ge \max(50000,28000+11000D_S)-9286D_S
                  +3703W+940U+4406D .
$$
The first two terms together have minimum 31428 at $D_S=2$.
Even without $U$, the only possible values at $n\le111$ are
$D_S=2$ or 3, $W=21-D$. For $D_S=3$ the bound is 110905 before
$940U+703D$ is added. In either case the other induced deficit is
$D_P=W+D-12-D_S\le7$. Both sides have at least 22 vertices, by
section 3 and $|S|\ge50$. On an original page that is a triangulation
(at least one exists), the subgraph on $P$ has a cycle since it has
at least $3p-6-7$ edges. Take a component with a cycle and a face
of it containing a vertex of $S$. The boundary walk contains a cycle,
and each of its edges on the face side has an opposite site in $S$
by triangulation. Since $L$ is independent at least two boundary sites
are non-low. Thus $U\ge2$. Finally
$$
  1000n\ge31428+3703\cdot21+2\cdot940+703D
          =111071+703D,
$$
a contradiction. This proves the proposed minimum of 112 subject to
the inputs and proof obligations in the [reading guide](README.md).
