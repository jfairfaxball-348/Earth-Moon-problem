# At least four edges and two disjoint edges

**Proposed strengthening.** Under the hypotheses of the
[independent-set result](INDEPENDENT.md), the reachable degree-nine
vertices $M$ span at least four edges, including two disjoint edges.
There is no bound on $|M|$.

More precisely, put $J=H[M]$. For every vertex $v\in M$ we have
$$
 \frac{129}{1000}(9-d_J(v))+
 \frac{961}{3125}\,e(J-v)\ \ge\ 1.                        \tag{1}
$$
We exclude three edges by a separate estimate. A family of
pairwise intersecting edges lies in a star or in a triangle, so
these two results imply the matching assertion.

## 1. An extra event after resampling

Use the random variables and event selection of
[the preceding argument](INDEPENDENT.md). The extension tests and
the all-full exclusions do not assume independence of $M$ in $H$.
The random choices of colours may be made independently even when
two sites are adjacent. Initially ignore such edges and consider
just the selected low components.

For an extra event $A$ tested at the end of resampling, its final
probability is at most
$$
 \Pr_{\rm initial}(A)\prod_{z\text{ read by }A}
 \left(1+\sum_{E\text{ reading }z}\mu_E\right).
$$
Indeed put $A$ at the root of the witness tree in
[section 3](INDEPENDENT.md#3-paying-for-dependencies), and use the
same argument on the whole prior sequence of resamplings. Only
the original events are resampled, so the separate self term in
the root estimate is absent. In particular for any unused component
comparison we can use the factor $1+0.03(9-a_z)$ at each read site
where $a_z$ counts the contacts used for that comparison.

For an edge on two random sites, the initial conflict probability
is at most $1/5$. Both sites have at most eight edges into low
components, so the final probability is at most
$$
 (1+8\cdot0.03)^2/5=961/3125 .
$$
This pays for up to three edges by the union bound. In that case
include every relevant low component in the original resampling.
A proper colouring of $M$ permitting all the extensions exists,
a contradiction.

## 2. Reserving a colour for one site

For (1) give $v$ any colour allowed by the frozen exterior. Use
six of the seven other colours for the random five-lists at
$M-v$. Include in the original resampling just the low components
with **no** contact to $v$. Any remaining edge conflict on $M-v$
has the probability bound just proved. The edges at $v$ cannot
conflict.

For each low component $C$ seeing $v$, we show the probability
of nonextension is at most $0.129\,|N(v)\cap C|$. Only one block
comparison is needed, even if the comparison had required a
second leaf in the resampling estimate.

* Internal degree zero suffices to extend since at most seven
  colours are used on $M$. At internal degree one, failure requires
  $v$ and six other sites of distinct colours. The probability
  is at most $R_6(1+8\cdot0.03)^6<0.129$.
* Otherwise take any applicable comparison $L$ of size $t$ from
  [the table](INDEPENDENT.md#1-the-low-components). If $v$
  sees some but not all of $L$, its unique colour distinguishes
  the palettes and extension is automatic.
* If $v$ misses $L$, use the original bound $P(t,r,p,n)$ times
  the factors in section 1. This is at most $0.129$ throughout
  the table, paid by one contact of $v$ elsewhere in $C$.
* If $v$ sees all of $L$, remove its fixed colour from the
  comparison and use $r-1$ in place of $r$. The required partial
  sites when $t>2$ are still required, since $v$ is full. In
  particular $r=1$ cannot occur in this branch. The probability
  including the factors of section 1 is at most $0.129t$.

Adding over all the unused components and remaining edges gives
the left side of (1) as an upper bound on the probability of
any failure. If it were less than one, $H$ would be eight-colourable.
In particular, if every edge meets one vertex and there are at
least two edges, the bound is at most $7\cdot0.129<1$.

## Exact check

Run the following command for the [recorded output](sparse.txt).

~~~text
python -B -S sparse.py
~~~

The [verifier](sparse.py) also repeats the earlier calculations
using two changes of method.

1. For $r$ five-lists from six colours let $m_i$ count the lists
   omitting $i$. The number of proper injections is
   $\sum_j(-1)^je_j(m)(6-j)!/(6-r)!$ by inclusion-exclusion,
   with $e_j$ the elementary symmetric polynomial.
2. The product of factorials in the probability bound is at most
   $(p!)^{(n-p)/p}$ at $p>0$, since $(j!)^{1/j}$ is nondecreasing.
   The checker uses this weaker estimate and raises inequalities
   to the power $p$ for integer exponents.

All 177 comparisons, all 21 pairs of exceptional leaves and the
101 comparisons after deleting the reserved colour pass their
respective tests. The case with a degree-one vertex is separate.
This checks the numerical part only.

## Application

In [weighted selection](WEIGHTS.md) the support of binary weights
may therefore span at most three edges, or be a star together
with isolated vertices, regardless of its size. These conditions
are inherited by all induced subgraphs. The same applies in the
one-omission partition argument.
