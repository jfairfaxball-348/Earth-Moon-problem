# Some reachable degree-nine vertex sees at least two others

**Proposed theorem.** In a nine-chromatic graph $H$ without a
nine-clique start from any eight-colouring omitting one vertex
and follow all single moves. If every reachable omission has
degree at most nine, the graph $J$ on the reachable degree-nine
vertices has **maximum degree at least two**.

Combined with [the four-edge bound](SPARSE.md), this rules out
a matching of any size and a star of any size, each possibly
with isolated vertices. This draft uses the lopsided local lemma,
a bound on permanents and [158 exact comparisons](disjoint.txt).
The structural arguments require mathematical review.

## 1. Additional restrictions on the contacts

Suppose $\Delta(J)\le1$. Write $D$ for the reachable vertices
and $M=V(J)$. Use the low components and comparisons of
[the independent-set proof](INDEPENDENT.md#1-the-low-components).
A comparison is on a set $L$ of $t$ noncut vertices of a leaf
block, or vertices of a single block. Each sees $r$ sites in $M$.
There are $f=r-p$ full sites, and $n$ sites partial on $L$.
A partial site touches at most two vertices in its whole low
component $C$. Failure requires identical sets of $r$ exterior
colours on $L$, with no repetition at any vertex.

**Full sites on clique blocks.** When $t\ge3$ the comparison is
on a clique. Its full sites form a clique and $f\le2$. To prove
this let $R$ be the full sites plus the cut vertex $c$ for a
leaf, or just the full sites for a single clique. Colour $H-L$
by reaching an omission in $L$. Every member of $L$ sees $9-t$
distinct colours outside $L$, the same set everywhere, by Hall
and nonextension. In particular the partial sites supply a fixed
set of $p$ colours at each member once everything outside $L\cup R$
is frozen. We have $|R|=9-t-p$.

Lists on $R$ have sizes at least $t-1+d_R(z)$ and one more
at $c$. They exceed the internal degrees. All lists must avoid
the $p$ colours just described, and lists on nonadjacent vertices
must be disjoint. Otherwise prescribe a conflict among the
colours seen from $L$, finish $R$ greedily, then colour $L$.
For a maximal independent set $I$ of $R$, domination gives
$$
 8-p\ge |R|+(t-2)|I|+\mathbf1_{c\in I}.
$$
For $t\ge4$ no nonedge is possible. For a leaf with $t=3$,
$c$ must be universal. Any nonedge between other sites would
then count $c$ twice in the domination estimate, again impossible.
This proves the claim since a single clique with $t=3$ uses
the two-vertex comparison instead.

**A double partial contact.** For $t\ge3$ a partial site $z$
touching two vertices $u,v$ of $L$ has **no neighbours outside
$D$**. Reach the omission at $u$. In this colouring of $H-C$,
the seven neighbours of $z$ outside $C$ use all seven colours
other than its own. Otherwise $z$ could change colour alone,
contradicting the [partial contact test](BLOCKS.md#1-what-prevents-extension).
Transfer the colour of $z$ to $u$. Any neighbour of $z$ outside
$D$ has to be repeated at $z$. The only possible repetition is
with $v$. But before the transfer one may interchange the colours
of $v$ and a third member of $L$ by three moves around their
triangle with $u$, returning the omission to $u$. Each move is
legal at degree eight. The exterior is unchanged and the colour
of $v$ has changed. This proves the assertion.

**Degree-two comparisons.** For a single triangle or a long
odd cycle, single or leaf, choose two noncut vertices with different
contact sets. They must exist. Otherwise six full sites $X$ have
at least three contacts each to $C$. In a colouring of $H-C$
freeze everything except $X$. Their lists have sizes at least
$2+d_X(z)$. Lists on any independent set are pairwise disjoint
since a repeat would suffice to colour $C$. A maximal independent
set $I$ in $X$ has at least three members and list sum at least
$6+|I|>8$. Thus the comparison with $t=2,p=0$ is needed only for
a leaf triangle.

If two leaf triangles in one component have full six-sets $X,Y$,
then $|X\cap Y|\le2$. Use the same argument on $X$ with lists
of size at least $1+d_X(z)$, and at least two extra colours for
sites in the intersection. Two nonadjacent such sites extended
to a maximal independent set would have total list size on that
set at least $6+4>8$. Hence the intersection is a clique.

## 2. Sampling a proper colouring of the matching

Freeze the original colours outside $D$. Each site in $M$ loses
at most one of the eight colours. Restrict to the same six colours
at every site and take the uniform proper list colouring of $J$.
This exists since lists have size at least five.

We will specify one bad event per low component still at risk.
Join events sharing a site they read. Bound the probability of
each event **conditional on any fixed colouring of the other
sites** with positive probability. Such bounds apply conditioned
on avoidance of any set of nonneighbouring events, by averaging
over the other sites. Use the [lopsided cluster expansion lemma,
Harvey and Vondrák, Lemma 5](https://arxiv.org/pdf/1711.06797#page=4).

Put $\lambda=0.03$ and $b_z=|N_H(z)\cap(D-M)|$. For each event
$E$ use incidence counts $a_z$ at its sites, at most the numbers
of contacts in its component, and $\mu=\lambda\min a_z$. It
suffices that the conditional probability multiplied by
$$
  \prod_{z\text{ read by }E} (1+\lambda(b_z-a_z))
$$
is at most $\mu/(1+\mu)$. Call the product with the probability
the weighted probability. Indeed the independent-set polynomial
of the closed neighbourhood of $E$ is at most $\mu$ plus the
displayed product. Either take $E$ alone or assign each selected
neighbour to a distinct common site. At each site the other
events have total weight at most $\lambda(b_z-a_z)$.

Conditional bounds on successive groups of distinct sites may
be multiplied. For each group we can condition on all other
sites first, then average over any unexposed colours. When a
site is used on both leaves, include its factor just once.

## 3. Bounding one comparison

For a group of sites where distinct colours are required, condition
on all other sites. Let $k$ be the resulting list size at a site,
before imposing edges within the group. Put $i=1$ if its partner
is inside, zero otherwise. Put $u=1$ for a double partial site
on a clique comparison with $t\ge3$ and zero otherwise. Then
$$
 4+u+i\le k\le6,\qquad b_z\le 3+k-i.
$$
At most one colour is forbidden by the frozen exterior and at
most one by a partner outside the group. Each missing colour and
an internal partner use separate edges. Section 1 removes the
first possible loss at a double partial site.

For a prescribed colour at a single site, the weighted probability
is at most $S=0.295$ for a single contact, $D_2=0.236$ for a
double partial contact with $u=1$. These are the maxima of
$(1+\lambda(3+k-a_z))/k$ over the corresponding $k$.

For $r$ sites needing distinct colours, first ignore the edges
within the group. The number of injections from their lists is
at most
$$
 \frac{(6!)^{(6-r)/6}}{(6-r)!}\prod_z(k_z!)^{1/k_z}
$$
by the [Brégman permanent bound](https://academicweb.nd.edu/~dgalvin1/pdf/bregman.pdf),
adding $6-r$ unrestricted rows and dividing by the number of
ways to fill them. If the set of $r$ colours is prescribed,
omit the prefactor by taking just those columns. This remains
an upper bound since $(k!)^{1/k}$ is increasing.

Divide by the number of proper assignments on the group. Each
internal pair with sizes $k,k'$ has at least
$kk'(1-1/\max(k,k'))$ possibilities. Thus the site factors in
the weighted probability, apart from the injection prefactor, are
at most
$$
 B(a,u,i)=\max_{4+u+i\le k\le6,\ 3+k-i\ge a}
 (1+\lambda(3+k-i-a))\,\frac{(k!)^{1/k}}{k}
 \left(\frac{k}{k-1}\right)^{i/2}.
$$
Indeed for each pair the two square-root corrections together
are at least the needed inverse factor. Allow either value of
$i$ at each site with at least one zero for odd $r$.

Apply this bound to the first vertex of $L$, chosen to have
as many single partial contacts as possible. With $s_1=2n-tp$
single and $s_2=tp-n$ double partial sites in all, that first
vertex has at least $\lceil s_1/t\rceil$ singles. Use every
possible first count above this lower bound. For the remaining
partial sites multiply by $S$ per single and $D_2$ per double,
and by $(p!)^b h!$ for the possible assignments, where
$n-p=bp+h$ as in [the comparison count](INDEPENDENT.md#2-the-probability-for-one-block).
At $p=0$ use multiplier one. If every site is partial and single,
also use the bound from $t$ disjoint rows of $r$ sites, requiring
distinct colours in the first row and its prescribed set on every
other row. We may take the smaller bound.

## 4. Using two leaves

The [exact comparison](disjoint.py) leaves just these cases
needing a second leaf. Each has weighted probability below
$0.091$.

| $t$ | $r$ | $p$ | $n$ |
| ---: | ---: | ---: | ---: |
| 2 | 6 | 0 | 0 |
| 3 | 5 | 3, 4 or 5 | $2p$ |
| 4 | 4 | 2, 3 or 4 | $2p$ |
| 5 | 3 | 1 | 3 |
| 6 | 2 | 1 | 3 |

Every row is a leaf of a multiblock component by section 1.
If any leaf passes alone use it. Otherwise use two leaves,
taking the two-vertex comparison first if one is present. On
the first leaf impose the whole comparison. On the second it
suffices to impose the following necessary conditions. The
extra weighted factor in every case is at most $0.26$.

* For another leaf with $t=2$ at least four of the six sites
  are new by section 1. Their set of colours is prescribed since
  all six must occur. Apply the prescribed-set bound to the new
  sites with $a=2,u=0$.
* For $t=3$ there are $p$ single and $p$ double partials.
  Each of the $p$ colours must occur on one of each. Expose the
  singles, then require the doubles to match them in some order.
  All double partials are new since they have already used two
  contacts in this component. The factor is at most
  $p!(1.24D_2)^p$, allowing the incidence factor $1.24$ even
  for a single already exposed.
* For $t=4$ all $2p$ partials are double. Expose the $p$ at
  one vertex. Each must be paired with a different remaining
  partial in its colour. Use $p!(1.21D_2)^p$.
* For $t=5,6$ there are three partials with one common colour.
  Expose one, choosing the single if present. Use $1.24D_2^2$
  for the two required matches and the first site's charge.

The resulting weighted probability is below $0.091\cdot0.26$,
which is smaller than $0.03/1.03$ even for the smallest $\mu$.
This proves simultaneous avoidance. The low components now
extend over the matching and frozen exterior, giving the
contradiction.

## Replay

~~~text
python -B -S disjoint.py
~~~

The [checker](disjoint.py) raises the bounds to the sixtieth
power, a multiple of every denominator in the permanent factors,
and uses exact fractions. Of 158 comparisons, 149 pass singly
and nine require another leaf. The [output](disjoint.txt)
rounds upper bounds upwards. The result permits arbitrary
matchings as the support of the binary weights in the
[eleven-colour criterion](WEIGHTS.md).
