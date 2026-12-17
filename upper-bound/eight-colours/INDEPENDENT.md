# Reachable degree-nine vertices cannot be independent

**Proposed theorem.** Let $H$ be a nine-chromatic graph without a
nine-clique. Start with an eight-colouring omitting one vertex and
follow all single moves as in [the eight-omission theorem](EIGHT.md).
Assume every reachable omission has degree at most nine in $H$.
Then **two reachable degree-nine vertices are adjacent**.

The argument has no size limit on the reachable set. It uses a
random colouring with six of the eight colours, followed by a
list extension on the degree-eight components. An exact
[arithmetic check](independent.py) handles 177 parameter choices
and 21 pairs of leaves. The structural proof needs review.

## 1. The low components

Let $D$ consist of all reachable omissions and let $M$ be the
vertices of degree nine in $D$, with degrees measured in $H$.
Suppose $M$ is independent. Freeze the initial colours outside
$D$. As in [the setup for eight omissions](EIGHT.md#1-setup)
the vertices of $M$ have lists of at least seven colours, and
every remaining vertex of $D$ has degree eight and no neighbours
outside $D$. Each component $C$ on these low vertices is a
Gallai tree. A colouring of $H-C$ exists by reaching an omission
in $C$.

Keep any six colours, and at each site in $M$ choose a fixed
five-element sublist of those six. Assign independent uniformly
random colours from these sublists. This is proper since $M$
is independent. We will avoid one bad event per relevant component
and then colour all low components with the full eight colours
available before subtracting the exterior colours.

By [the local tests](BLOCKS.md#1-what-prevents-extension),
a vertex seeing a repeated exterior colour suffices for extension.
So ignore components containing a vertex of internal degree at
most one. On the noncut vertices of a leaf block, failure requires
identical sets of exterior colours without repetitions at any
one vertex. For a single block use the entire block. These tests
apply to the random assignment even though it has yet to extend
over any of the low components.

For a selected block let $L$ be the vertices compared, $t=|L|$
and $r$ the number of exterior contacts at each. The following
are all the comparisons needed.

| Case | $t$ | $r$ |
| --- | --- | --- |
| Some leaf or single block is a cycle, including a triangle | Choose two noncut vertices | 6 |
| A leaf clique with at least three noncut vertices | $3,\ldots,7$ | $8-t$ |
| A single clique of order at least four | $4,\ldots,8$ | $9-t$ |

A site touching some but not all of $L$ is partial. Such a site
has at most **two neighbours in the whole component**. Indeed
in any colouring of $H-C$ changing just its colour would allow
extension by the local tests. It needs at least seven neighbours
in $H-C$. When $t\ge3$ there must be a partial site, by the
[two all-full exclusions](EIGHT.md#2-local-tests-that-do-not-need-two-cliques).
At $t=2$ we allow every contact to be full on the two selected
vertices.

## 2. The probability for one block

Write $f$ for the number of sites seeing all $t$ vertices,
$p=r-f$ for the number of partial contacts at each vertex, and
$n$ for the number of distinct partial sites. We bound the
probability that all $t$ vertices see the same $r$ distinct
colours. For that to occur the partial sites of each of the $p$
remaining colours must partition $L$ into sets of size one or
two. Thus
$$
 \lceil t/2\rceil p\le n\le tp,\qquad
 \#\text{doubles}=tp-n,\qquad \#\text{singles}=2n-tp .
$$
At $t=2$ every partial is single, so $n=2p$. An impossible
comparison can be discarded.

Reveal the colours on the $r$ sites of the first vertex.
The probability of distinct colours is at most $R_r$.
The exact maxima over five-element lists from six colours,
in order from one to six sites, are
$$
 1,\quad 21/25,\quad 71/125,\quad 181/625,\quad
 309/3125,\quad 53/3125 .
$$
The checker enumerates the missing colour of each list, up to
permutation of sites, and counts injections.

At each further vertex reveal the colours of its previously
unexposed partial sites. If there are $j$ such sites, their
required set of colours is already determined, giving at most
$j!$ choices. The $j$'s sum to $n-p$ and are at most $p$. Their
factorial product is maximised by filling groups of size $p$
first, since moving one unit from a smaller positive group to
a larger unfilled group increases the product. For $p>0$ write
$n-p=bp+h$, $0\le h<p$. Our bound is
$$
 P(t,r,p,n)=R_r\,\frac{(p!)^b h!}{5^{n-p}} .
$$
Use just $R_r$ for $p=0$. The event reads distinct sites with
the following list of incidence counts, one per site,
$$
 \underbrace{t,\ldots,t}_{f},
 \quad \underbrace{2,\ldots,2}_{tp-n},
 \quad \underbrace{1,\ldots,1}_{2n-tp}.
$$

## 3. Paying for dependencies

Use one event $E$ for each component still at risk. Its variables
are sites, and to each read site $z$ assign a positive integer
$a_{Ez}$ at most its number of contacts in that component.
Take $\lambda=3/100$ and $\mu_E=\lambda\min_z a_{Ez}$.
It suffices to verify
$$
 \frac{\Pr(E)}{\mu_E}
 \left(\mu_E+\prod_{z\text{ read by }E}
                 (1+\lambda(9-a_{Ez}))\right)\le1.       \tag{1}
$$

Here is the local lemma justification, using the
[nonadjacent siblings in the witness-tree argument of Pegden](https://arxiv.org/pdf/1102.2853#page=6).
Resample all variables of any occurring event until none occurs.
A resampling has a witness tree with that event as root.
Scan previous resamplings in reverse order, skipping events
disjoint from the tree so far and attaching each other event
to a deepest node with a shared variable. Siblings have disjoint
variable sets. A tree can occur at most once since it includes
all earlier occurrences of its root label.

For any tree that can occur, its probability is at most the
product of the probabilities of its node labels. Indeed preassign
an independent stream of samples to each variable. Among nodes
using that variable, earlier resamplings have strictly greater
depth, and all uses earlier than an included use were included.
The tree determines the sample indices for every test, counting
the deeper uses of each variable. These tests use disjoint
samples.

Induct on depth to bound the sum of tree weights rooted at $E$
by $\mu_E$. A child labelled $E$ must be alone. Otherwise each
child shares at least one site with $E$, and the chosen shared
sites must be different. At a site $z$ the sum of other event
weights is at most $\lambda(9-a_{Ez})$, since there are at most
nine incident edges and components are disjoint. The product
in (1) overcounts all these choices including no children.
Multiplying by the root probability proves the induction.
The expected number of resamplings is finite, so a simultaneous
avoidance exists.

## 4. Six exceptional comparisons

Using the event from section 2 with the displayed incidence
counts, [the check](independent.txt) verifies (1) except at
the following $(t,r,p,n)$.

| $t$ | $r$ | $p$ | $n$ |
| ---: | ---: | ---: | ---: |
| 3 | 5 | 1 | 2 |
| 4 | 4 | 1 | 2 |
| 4 | 4 | 1 | 3 |
| 4 | 4 | 2 | 4 |
| 5 | 3 | 1 | 3 |
| 6 | 2 | 1 | 3 |

All six are leaves of multiblock components. If even one leaf
passes the check just use it. Otherwise choose two distinct
leaves. Require the event of section 2 on the first, and an
additional necessary condition for failure on the second.

* If the second has $p=1$, choose a double partial site and
  another partial site, preferring a double. They must have the
  same colour. The double site is absent from the first test,
  since it already uses two contacts in this component.
  This costs a probability factor of at most $1/5$ even if the
  other site occurred in the first test. Add incidence counts
  $2,2$ or $2,1$ accordingly.
* For $p=2$ all four sites are double partials, hence absent
  from the first test. Take one, and a vertex of the second leaf
  it misses. Its colour must agree with one of the two partials
  at that vertex. This costs a factor of at most $2/5$ and adds
  counts $2,2,2$.

If a site counted twice is the same variable, treating the counts
as separate only increases the upper bound in (1). The minimum
count cannot increase on splitting, and the product cannot
decrease. Use the smaller ratio of the two orders of each pair
of leaves. All 21 unordered pairs including repeated shapes pass.

Consequently there is an assignment extending to every component.
This would eight-colour $H$, giving the contradiction.

## Replay and application

Run from this directory with assertions enabled.

~~~text
python -B -S independent.py
~~~

The [recorded output](independent.txt) uses exact fractions. The
largest ratio in (1) on a passing single comparison is
$456145507063/457763671875$. No computer search for graphs or
bound on their order enters the calculation.

In the [weighted selection argument](WEIGHTS.md), binary weights
on **any independent set**, of arbitrary size, now suffice. A
violation would put every reachable degree-nine vertex in this
independent set. This also applies to the partition with one
omission there. In particular in a graph of maximum degree
thirteen with no nine-clique, if the degree-thirteen vertices
are independent then every minimum three-colour side as in that
argument must have a triangle component, provided the graph is
vertex-critical of chromatic number twelve.
