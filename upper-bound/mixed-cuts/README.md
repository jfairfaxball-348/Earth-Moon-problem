# Separators in critical graphs

Research draft, 16 December 2026. These are necessary conditions at **all
orders**. They do not change the unrestricted Earth–Moon interval.

The [standalone note](NOTE.md) (17 December) restates the main
inequality below with a complete proof, an independent check and a
literature comparison. The refinements in [SMALL.md](SMALL.md) and the
8-connectivity consequence remain drafts.

## Results

Let $G$ be finite and simple, needing $q+1$ colours but admitting $q$
after deleting any one vertex. For $q\ge2$, partition the vertices
into $A,B,S$ with $A,B$ nonempty. Write $W=e(A,B)$. Then

$$
\boxed{W+\sum_{v\in S}\big(d_G(v)-q+1\big)\ \ge\ q.}
$$

Equality implies that all of $S$ can be assigned to the sides without
moving any original vertex of $A,B$, giving an edge cut of size $q$.
The crossing endpoints on one side are monochromatic, and those on
the other side rainbow, in **every** pair of $q$-colourings of those
sides. The monochromatic side can be fixed independently of the
colourings.

For $q=11$, a vertex separator of size $s$ therefore has
$\sum_{v\in S}(d_G(v)-12)\ge11-2s$. In particular, even if some other
vertices have arbitrarily high degree, five vertices of degree at most
twelve cannot separate the graph.

If **every member of the separator** has degree at most twelve, there
are further consequences.

| Separator size | Necessary consequence |
| --- | --- |
| At most five | Impossible |
| Six | The sides extend to an edge cut of size at most twelve |
| Seven | The sides extend to an edge cut of size at most eighteen |

These conclusions hold without planarity assumptions.
See the [small-separator proof](SMALL.md). For a minimum-order biplanar
counterexample, the earlier [cut bound](../two-ring-colouring/deficit/report.tex)
then forces deficit at least nine in the six-vertex case and at least
three in the seven-vertex case. Consequently **a minimum-order obstruction
of maximum degree twelve and deficit at most two must be 8-connected**.
The minimum-order condition here is among *all* biplanar failures of
eleven-colourability. The deficit is $6|V(G)|-12-e(G)$.

The [fixed-clique variant](ANCHOR.md) permits an overlap between
the two sides under additional hypotheses on the crossing edges.
The $q=8$ instance also restricts a different obstruction obtained by
[exchanging vertices with an eight-colourable set](../eight-colours/README.md).

## A probability bound with no upper limit on $q$

Fix arbitrary proper $q$-colourings of $A$ and $B$. Use a uniformly
random permutation of the $q$ names on $B$. At a vertex $v$ of $S$
let $a,b,d$ count neighbours in $A,B,S$ respectively. Write
$h=\min(q,a)$ and $k=\min(q,b)$. Define

$$
 c_q(a,b,d)=
 \frac{q}{\binom{q}{k}}
 \sum_{i=0}^{\min(d,q-k)}
 \frac{\binom{q-h}{i}\binom{h}{q-k-i}}{i+1},
$$

using zero for out-of-range binomial coefficients. Then

$$
 W+\sum_{v\in S} c_q(a_v,b_v,d_v)\ \ge\ q. \tag{1}
$$

To prove this, before permuting, enlarge the forbidden colours on each
side separately to sets of sizes $h,k$ at each vertex. This can only
make an extension harder. Write $\ell_v$ for the size of the list left
at $v$ after the permutation. The available set on the first side has
size $q-h$. On the second side it is a uniform $(q-k)$-subset of the
palette. Their intersection has the hypergeometric distribution in
the display, so

$$
 c_q(a_v,b_v,d_v)/q
 =\mathbb E\!\left[\frac{\mathbf1_{\ell_v\le d_v}}{\ell_v+1}\right].
$$

If list-colouring $S$ fails, take a smallest noncolourable induced
subset $U$. Every $v\in U$ satisfies $\ell_v\le d_U(v)\le |U|-1$,
since otherwise it can be coloured last. Thus the sum of the random
terms inside the expectation is at least one. A conflicting crossing
edge also contributes one, and each has probability $1/q$. Every
permutation fails somewhere, or $G$ would be $q$-colourable. Taking
expectations proves (1). The argument permits dependence between
all these events.

## Replacing the rates by simple vertex weights

Minimum degree is at least $q$. Put $w(v)=d_G(v)-q+1\ge1$.
Whenever a vertex of $S$ has at most $w(v)$ neighbours in a side,
put it in the **other** side. This increases $W$ by at most $w(v)$
and removes that weight from the sum. Continue until there is no
such vertex. Every remaining profile satisfies

$$
 a,b\ge w+1,\quad a+b+d=q-1+w,\quad d\ge0.
$$

These imply $1\le w\le q-3$ and $a,b\le q-2$. Every such profile
satisfies the **strict** inequality $c_q(a,b,d)<w$.
The [general calculation](GENERAL.md) proves this for $q\ge13$.
For $4\le q\le12$ the [exact table](verify.txt) gives the maximum
for each $(q,w)$ over all $\binom{q-w-1}{2}$ ordered profiles. For
instance for $q=11$ the eight maxima in order are

$$
9/10,\quad64/45,\quad2,\quad17/6,\quad23/6,\quad77/15,\quad98/15,\quad36/5.
$$

Two short integer calculations below verify the finite step. Now (1)
applied to the new partition proves the stated bound. It also shows
that in equality all of $S$ must have been moved, and each move must
have added exactly the removed weight to the crossing count.

## The terminal edge cut in equality

For the resulting cut with exactly $q$ edges, fix any two side
colourings. The $q$ conflict events of probability $1/q$ cover the
permutations, so they are pairwise disjoint. Two prescribed colour
matches are disjoint events only if they agree in exactly one coordinate.
A set of at least two ordered pairs with this property lies in one row
or one column and has no repetitions. This gives the monochromatic
and rainbow conclusions. Keeping one colouring fixed and varying the
other cannot switch their roles. Then fix the second and vary the first.

## Evidence

Run in this directory with standard Python 3.10+ and assertions enabled.

~~~sh
python -B -S verify.py
python -B -S audit.py
python -B -S pair.py
~~~

* [verify.py](verify.py) uses the binomial formula and rational
  arithmetic. Its output is [verify.txt](verify.txt).
* [audit.py](audit.py) starts with the degrees instead of the weights
  and enumerates colour subsets as bit masks. It checks the margins
  and classifies the small separator cases in [audit.txt](audit.txt).
* [pair.py](pair.py) counts simultaneous list events for two vertices
  in the last cases, with results in [pair.txt](pair.txt).

The calculations check numerical claims. They do not certify the
mathematical reductions, the earlier biplanar cut lemma, or priority
relative to the literature.
