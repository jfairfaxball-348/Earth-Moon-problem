# A proposed eleven-colouring theorem through order 114

**Research draft.** This argument depends on the [order-111
draft and its inputs](../overlap/README.md), in particular the
minimum-order cut estimate, on the [new local count](COUNT.md)
and on [two single-split refinements](LIFTS.md). The finite
inequalities have [integer checks](orders.py) with
[recorded output](orders.txt). The structural reductions require
independent review. No unrestricted upper bound is asserted.

## 1. The two cutoffs

Suppose a smallest biplanar failure of eleven-colourability has order
at most 114. By the earlier draft its order is 112, 113 or 114.
Minimise the edge count at this order. With the previous notation
$\phi=\rho(G)=264-2n+22D\ge36+22D$, and $\phi\le86$, so $D\le2$.
The interior estimate for $G$ holds as in
[overlap, proof section 1](../overlap/PROOF.md), including at $D=2$
where $\phi\ge80$. For cuts with at least three vertices per side
use $W+D\ge21$ from [deficit, pages 22–24](../deficit/report.tex).

The [new global count](COUNT.md) supplies a descent. For any
descent, write $Y$ for its critical graph, $k=|Y|$, $S'$ for the
lift of its sites in $G$, $\psi=\rho(Y)$, and $a=e_G(S')-e(Y)$.
Thus $Y$ has a one-vertex split. As before
$$
  \phi+134\le\tau'=\rho_G(S')=\psi+130-22a\le216,
  \qquad\psi\ge40+22D+22a .
$$

Choose $S$ of maximum order among sets of size 2 through $n-2$
with $\tau=\rho_G(S)\le B$. First we use $B=216$.
The second time we use the maximum actual $\tau'$ over all descents.
In either case $|S|\ge|S'|$ for every descent. Write
$P=V-S$, $p=|P|$. We have $p\ge10$ since $112p-22\binom p2>180$
for $2\le p\le9$. Every member of $P$ sees at most five members of
$S$, and adding any clique of up to eight $P$ vertices to $S$ cannot
decrease its potential.

At a low $v\in P$ use pairs of nonadjacent neighbours in $P$, and
mixed nonadjacent pairs whose $P$ end has at most **three** contacts
in $S$ at the first cutoff, **four** at the second. Suppose some
critical choice omits another $P$ vertex. With $S'$ from that choice
put
$$
 I=V-(S\cup S'),\quad J=S\cap S',\quad A=S'-S,\quad C=S-S',
 \quad i=|I|\ge2,\quad j=|J|.
$$
At least one terminal lies in $A$. As in the earlier comparison
$$
  \tau+\tau'=\rho_G(J)+\rho_G(V-I)+22e(A,C),
  \qquad \rho_G(V-I)>B. \tag{1}
$$

## 2. Two or more common sites

Suppose $j\ge2$. At $|A|=1$ the single terminal $x$ outside $S$
would need $22d_{S'}(x)\ge\phi+264-\tau'$, by applying the
interior estimate in $G$ to $S'-x$. This is at least 84 at the first
cutoff and at least 92 at the second once $\tau'\le208$ is known.
Either contradicts the mixed-pair rule for the relevant cutoff.
At $|A|=2$ the same argument as
[overlap, proof section 2](../overlap/PROOF.md) applies. Two
terminals have at most ten neighbours in $S$ between them, and a
nonterminal would have degree at most six in the lift.

For $|A|\ge3$ let $J_Y$ be the image of $J$ in $Y$. Projection
is injective here, and
$$
 \rho_Y(J_Y)\le \rho_G(J)+22a < \tau'+22a=\psi+130.
 \tag{2}
$$
The complement in $Y$ has $|A|-1$ sites. The small-complement
lemma in [overlap, lifts section 1](../overlap/LIFTS.md) excludes
$|A|\le21$. The ordinary interior estimate in $Y$ also suffices
whenever available, in particular for $\psi\ge66$, and for
$k\le88,\ \psi\ge44$. For the extension to 44 use
[the same pairing inequalities](LIFTS.md#interior-estimate-in-x).
The lift deficit is at most four when $44\le\psi\le64$, as
before. In the argument for $K_{12}$ and a nontrivial Ore graph,
the lower bounds $66+22$ and $66+44$ suffice.

Here are the extra cases of (2). Take its indicated set $J_Y$
directly. In a 12-critical $K_{11}$-free graph every proper set of
at least two sites has potential at least the whole potential plus
44. Indeed take one of minimum potential, treating a one-site
complement directly by minimum degree. The colour-label reduction
[on page 4 of critical cuts](../critical-cuts/report.tex) has drop
at least 44. A proper enlargement contradicts minimality, while an
enlargement to the whole proves the assertion.

Apply the same label reduction to $J_Y$ in (2). The number of used
labels must be one. For 2 through 10 labels the drop is at least
$238-108=130$, and for eleven labels a drop below 130 would require
a 12-Ore graph with all label pairs present and no lost edges. A
proper enlargement would already add 44 to this drop. With the
whole graph as enlargement the eleven-label Ore case is excluded
as in [overlap, lifts section 1](../overlap/LIFTS.md), since $Y$
is $K_{10}$-free.

Let $F$ be the one-label critical graph. It has order at most $|A|$.
It cannot be $K_{12}$, and it is non-Ore because $Y$ contains no
eleven-clique. The drop formula shows $\rho(F)>0$. Gallai's bound
therefore forces order at least 23.

* First cutoff. We use this comparison only if $p\le24$. As
  $|A|\le p-2\le22$, the last conclusion is impossible. Also
  $j\ge2$ automatically if $|S'|\ge26$. The one-split order
  bound $k\ge38$ of the deficit paper gives this.
* Second cutoff. We will have $k\le88$, so it remains to treat
  $\psi=40,42$. In this case
  $D_{S'}=6|S'|-12-e_G(S')\le(2k+\psi-132)/22\le3$.
  The strict inequality $\rho_G(J)<\tau'$ implies
  $|A|<11(D_{S'}-D_J)$ with $D_J=6j-12-e_G(J)$. Hence
  $|A|\le32$, and $|A|\ge22$ forces $D_J=0$. In particular
  $G[J]$ is connected on both pages. In the split drawing retain
  all original edges inside $J$ for contraction, using the original
  pages of $G$. Contract $J$ separately on each page to one site.
  The graph $F$ has a biplanar one-vertex split. If neither terminal
  is in $J$, the only possible split is the old merged site. If one
  terminal is in $J$, use the contraction and the outside terminal
  as the two copies of the label. For each required edge retain just
  one original representative. Delete surplus vertices and edges.
  If no split is needed one may add an isolated second copy.
  This contradicts the order bound 38 for a one-vertex split.

These comparisons only require (1), the size and potential cutoffs,
and the indicated terminals. They also apply to a later descent
omitting two sites outside $S$ with both terminals there.

## 3. Applying the first cutoff

Suppose $p\le24$. The preceding comparisons give retention for every
permitted pair. Use the old [local count](../overlap/COUNT.md)
with the threshold of three. Here are the changes needed in its
protection argument. When protection of $j'=1,2$ sites fails,
the remaining $P$ neighbours and $v$ form a clique of size
$m=a_0+1-j'\le8$ where $a_0=|N(v)\cap P|$. Each has at least
$\min(4,11-a_0)$ contacts in $S$. The same strict potential
decrease holds except at $(a_0,j')=(9,2)$, by direct substitution
for $6\le a_0\le11$. In counting the flanks, any member with four
contacts already qualifies for the higher row. The other steps of
that count are unchanged.

Thus, writing $W=e(P,S)$, $U=e(P-L,S)$, and
$D_S=6|S|-12-e_G(S)$, we have
$$
 1000p\ge3703W-9286D_S+940U+4406D,\qquad
 p+11D_S\le n-24 .
$$
With $U$ dropped, the [remaining cases](orders.txt) all have
$W+D=21$, $D_P=W+D-12-D_S\le7$ and $3p-6-D_P\ge p$.
In the two completed triangulations each page on $P$ thus has
a cyclic component. Take a face of it containing a site of $S$,
as in [overlap, proof section 6](../overlap/PROOF.md). Its
boundary contains a cycle, every edge of which has a crossing
triangle on the face side. With no additions on that page the
cycle has at least two non-low sites since $L$ is independent.
With one addition, if it joins two low sites on the cycle there
is still at least one non-low site and all crossings are original.
Otherwise at least two sites on the cycle are non-low and at most
one loses its crossing. With two additions use zero on that page.
Counting original crossing edges gives $U\ge4-D$. This contradicts
the displayed inequality in every case.

It follows that $p\ge25$ and every descent has $k\le n-p-1\le88$.
The [refined one-split estimate](LIFTS.md) now gives
$$
 \psi\le78,\quad\tau'\le208,\quad |S'|\ge50,\quad
 |S'|\le51\ \Longrightarrow\ \tau'\le186.
$$
For the last implication use integrality and the exclusions of
$(49,78),(50,76)$. In particular $D\le1$.

## 4. Second cutoff and conclusion

Choose $S$ anew with $B$ the largest attained $\tau'$. It still
has $p\ge25$. The comparisons in section 2 rule out $j\ge2$.
The [small-intersection argument](INTERSECTIONS.md) rules out
$j=0,1$. Thus the hypotheses of the [new local count](COUNT.md)
hold. We have
$$
 206528p\ge797832W-1997408D_S+200872U+929712D.
$$
Now $|S|\ge50$ and $\rho_G(S)\le208$.
Dropping $U$ leaves the eleven profiles listed at the end of
[orders.txt](orders.txt), all with $D_P\le7$ and $3p-6-D_P\ge p$.
Even the intact pages alone give $U\ge2(2-D)$, contradicting the
count in all eleven cases. This concludes the proposed proof.
