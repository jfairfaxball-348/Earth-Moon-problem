# A degree-weighted separator inequality for colour-critical graphs

**Standalone note, 17 December 2026.** Codex first drafted this
inequality on 16 December, in [README.md](README.md) and [GENERAL.md](GENERAL.md).
This note gives a complete proof, an independent computer check and a
comparison with the literature. Claude has checked the proof line by line
once. It has not been peer reviewed. The result holds for all finite graphs
and does not change the Earth–Moon interval 9–12.

## 1. Statement

Throughout, $q\ge2$ and $G$ is a finite simple graph with $\chi(G)=q+1$
in which $G-v$ is $q$-colourable for every vertex $v$. Every vertex then
has degree at least $q$, so the **weight**

$$
 w(v)=d_G(v)-q+1
$$

is at least one. Vertices of degree $q$ (the low vertices) have weight
one, and a vertex of degree $q+t$ has weight $t+1$.

> **Theorem.** Let $V(G)=A\sqcup B\sqcup S$ with $A$ and $B$ nonempty,
> and let $W=e(A,B)$ be the number of edges between $A$ and $B$. Then
> $$W+\sum_{v\in S}w(v)\ \ge\ q. \tag{T}$$

With $S=\emptyset$ this is Dirac's theorem that every $(q+1)$-critical
graph is $q$-edge-connected. With $W=0$ it bounds separating vertex sets.

**Equality occurs.** In $K_{q+1}$ take $|A|=1$. Then $W=|B|$, every
vertex of $S$ has weight one, and $|B|+|S|=q$. In the Hajós join of two
copies of $K_{q+1}$ the identified vertex has weight $q-1$. The endpoint
of the new edge in the first copy has weight one. Together these two
vertices separate the graph, and their weights sum to exactly $q$. The
[check](note_check.py) finds equality in 13 of the 16 critical graphs
it tests.

## 2. Corollaries

**Corollary 1 (separating sets).** If $S$ separates $G$ then
$\sum_{v\in S}d(v)\ge(q-1)|S|+q$. In particular:

* a separating set of low vertices has at least $q$ vertices;
* if every vertex of $S$ has degree at most $q+t$ then $|S|\ge q/(t+1)$;
* a $(q+1)$-vertex-critical graph of maximum degree $\Delta$ has vertex
  connectivity at least $\lceil q/(\Delta-q+1)\rceil$.

**Corollary 2 (eleven colours).** Take $q=11$. In a 12-vertex-critical
graph every separating set $S$ satisfies

$$
 \sum_{v\in S}\big(d(v)-12\big)\ \ge\ 11-2|S|.
$$

Consequently five or fewer vertices of degree at most twelve never
separate. A 12-vertex-critical graph of maximum degree twelve is
6-connected. Planarity is not used.

The drafts [SMALL.md](SMALL.md) and [README.md](README.md) go further,
to separators of six and seven vertices of degree at most twelve. They
also claim that an order-minimal biplanar obstruction of maximum degree
twelve and deficit at most two is 8-connected. Those refinements use
further calculations and the earlier minimum-order cut bound, and they
are **not** covered by this note.

## 3. Proof

### 3.1 A fractional obstruction to list colouring

**Lemma 1.** Let $H$ be a graph with a list $L(v)$ of colours at each
vertex. If $H$ cannot be coloured from these lists, then

$$
 \sum_{v\in V(H)}\frac{\mathbf 1\big[|L(v)|\le d_H(v)\big]}{|L(v)|+1}\ \ge\ 1.
$$

*Proof.* Let $U$ be a minimal vertex set such that $H[U]$ cannot be
coloured from the lists. For $v\in U$ colour $H[U]-v$ first. If $v$ had
more colours than neighbours in $U$, the colouring would extend to $v$.
Hence $|L(v)|\le d_U(v)\le\min(d_H(v),|U|-1)$. Every $v\in U$
therefore contributes at least $1/|U|$, and $U$ alone contributes at
least one. $\square$

### 3.2 A random alignment of the two sides

For integers $a,b,d\ge0$ put $h=\min(a,q)$ and $k=\min(b,q)$. Let $P$ be
a fixed $(q-h)$-subset of the $q$ colours, let $Q$ be a uniformly random
$(q-k)$-subset, and set $X=|P\cap Q|$. Define the **rate**

$$
 c_q(a,b,d)=q\,\mathbb E\!\left[\frac{\mathbf 1[X\le d]}{X+1}\right]
 =\sum_{x=0}^{d}\frac{q\binom{q-h}{x}\binom{h}{q-k-x}}{(x+1)\binom qk}.
$$

**Proposition 2.** Let $G$ be any graph that is not $q$-colourable. Let
$V(G)=A\sqcup B\sqcup S$, where $G[A]$ and $G[B]$ are $q$-colourable. For
$v\in S$ let $a_v,b_v,d_v$ count its neighbours in $A$, $B$ and $S$. Then

$$
 W+\sum_{v\in S}c_q(a_v,b_v,d_v)\ \ge\ q. \tag{R}
$$

*Proof.* Fix $q$-colourings $\alpha$ of $G[A]$ and $\beta$ of $G[B]$. For
a permutation $\pi$ of the colours, colour $B$ by $\pi\circ\beta$. At
$v\in S$ the colours $\alpha(N(v)\cap A)$ and $\beta(N(v)\cap B)$ form
sets of sizes at most $h_v=\min(a_v,q)$ and $k_v=\min(b_v,q)$. Enlarge
them, independently of $\pi$, to sets $F_A(v)$ and $F_B(v)$ of exactly
these sizes. Let
$L_\pi(v)=[q]\setminus\big(F_A(v)\cup\pi(F_B(v))\big)$. This is a subset
of the colours actually available to $v$.

Suppose no edge $xy$ with $x\in A$ and $y\in B$ has
$\alpha(x)=\pi\beta(y)$, and $G[S]$ can be coloured from the lists
$L_\pi$. Then the three colourings combine into a $q$-colouring of $G$,
which is impossible. By Lemma 1 applied to $G[S]$, every $\pi$ therefore
satisfies

$$
 \#\{xy:\ \alpha(x)=\pi\beta(y)\}
 +\sum_{v\in S}\frac{\mathbf 1\big[|L_\pi(v)|\le d_v\big]}{|L_\pi(v)|+1}\ \ge\ 1.
$$

Now take $\pi$ uniformly at random. Each of the $W$ crossing edges
conflicts with probability $1/q$. For fixed $v$, the set
$Q=[q]\setminus\pi(F_B(v))$ is a uniform $(q-k_v)$-subset, and
$|L_\pi(v)|=|P\cap Q|$ with $P=[q]\setminus F_A(v)$ fixed. So the $v$
term has expectation $c_q(a_v,b_v,d_v)/q$. Linearity of expectation
needs no independence between the terms. $\square$

### 3.3 The rate lemma

A triple $(a,b,d)$ is **reduced** for weight $w\ge1$ when

$$
 a,b\ \ge\ w+1,\qquad d\ge0,\qquad a+b+d=q-1+w .
$$

These conditions force $w\le q-3$ and $a,b\le q-2$, so reduced triples
exist only for $q\ge4$, and then $h=a$ and $k=b$.

**Lemma 3.** For every reduced triple, $c_q(a,b,d)<w$.

*Proof.* The law of $X$ is symmetric in $a$ and $b$, so assume $a\le b$.
Put

$$
 k=q-a,\qquad p=q-b,\qquad r=a-w+1 .
$$

Then $k\ge p$, $r\ge2$, $p=r+d$ and $q=w+r+k-1$. Here $X$ is the overlap
of a fixed $k$-set with a uniformly random $p$-set. Let $J=p-X\le a$
count the drawn colours outside the fixed set. Then $X\le d$ exactly
when $J\ge r$, so

$$
 c=c_q(a,b,d)=q\,\mathbb E\!\left[\frac{\mathbf 1[J\ge r]}{X+1}\right].
$$

Write $(x)_j=x(x-1)\cdots(x-j+1)$.

**Three short cases, valid for every $q$.**

* **$w=1$.** Then $r=a$, and $J\ge a$ means every colour outside the
  fixed set is drawn, with $X=p-a=d$. Hence
  $c=q\,\frac{(p)_a}{(q)_a}\cdot\frac1{p-a+1}=\frac{(p)_{a-1}}{(q-1)_{a-1}}<1$,
  because $p\le q-2$ and $a\ge2$.
* **$d=0$.** Then $p=r$, and the event is that all $p$ drawn colours lie
  outside the fixed set, with $X=0$. Hence
  $c=q\frac{(a)_p}{(q)_p}=\frac{(a)_p}{(q-1)_{p-1}}
  =w\prod_{i=0}^{p-2}\frac{a-i}{q-1-i}<w$.
  This uses $a-p+1=w$, $a\le q-2$ and $p\ge2$.
* **$r=2$, $d=1$.** Then $p=3$, $a=w+1$ and $q=a+k$. Only $X=0,1$
  contribute, giving
  $c=\frac{a(a-1)(a-2+3k/2)}{(q-1)(q-2)}$. Moreover
  $(q-1)(q-2)-a(a-2+3k/2)=(k/2-1)a+(k-1)(k-2)>0$, since $k\ge p=3$.
  So $c<a-1=w$.

The remaining triples have $w\ge2$, $d\ge1$ and $p\ge4$.

**The case $q\le12$** is a finite set of exact rational computations.
[verify.py](verify.py) evaluates the closed formula, and
[note_check.py](note_check.py) separately enumerates every possible
random set $Q$. Both confirm $c<w$ for every reduced triple.

**The case $q\ge13$.** This is the argument of [GENERAL.md](GENERAL.md),
rechecked here.

*Two moment bounds.* From $\binom kx/(x+1)=\binom{k+1}{x+1}/(k+1)$ and
Vandermonde's identity,

$$
 \mathbb E\frac1{X+1}=\frac{\binom{q+1}{p+1}-\binom{q-k}{p+1}}{(k+1)\binom qp}
 \le\frac{q+1}{(p+1)(k+1)} .
$$

Using $J/(X+1)=(p+1)/(X+1)-1$,
$J(J-1)/(X+1)=p(p+1)/(X+1)-2p+X$ and $\mathbb EX=pk/q$, together with
the identities $q-k=a$ and
$q(q+1)-2q(k+1)+k(k+1)=a(a-1)$, we obtain

$$
 \mathbb E\frac{J}{X+1}\le\frac a{k+1},\qquad
 \mathbb E\frac{J(J-1)}{X+1}\le\frac{p\,a(a-1)}{q(k+1)} .
$$

Since $r\ge2$, $\mathbf 1[J\ge r]$ is at most both $J/r$ and
$J(J-1)/(r(r-1))$. With $p\le k$ this gives

$$
 c\le\frac{qa}{r(k+1)}, \tag{M1}
$$

$$
 c<\frac{a(a-1)}{r(r-1)}. \tag{M2}
$$

*Consequences of $c\ge w$.* Suppose $c\ge w$.

* With $a=w+r-1$ one checks
  $wr(r-1)-a(a-1)=(w-1)\big((r-1)(r-2)-w\big)$. Then (M2) and $w\ge2$
  give $w>(r-1)(r-2)$.
* From (M1), $wr(k+1)\le(w+r+k-1)(w+r-1)$. This rearranges to
  $$k\le1+\frac{w}{r-1}+\frac{r}{w-1}.$$
* Next, $w\ge r+1$. For $r\ge4$ this follows from the first bullet,
  since $(r-1)(r-2)\ge r+1$. For $r\in\{2,3\}$, if $w\le r$ the bound on
  $k$ gives $q=w+r+k-1\le9$, contrary to $q\ge13$.
* Hence $(r-1)(k-1)\le w+r(r-1)/(w-1)\le w+r-1$. Equivalently
  $x:=\frac{k-1}{q-1}\le\frac1r$.

*Truncation.* For $j\le p$ let $X_j$ count the colours of the fixed set
among the first $j$ drawn colours. Since $X\ge X_j$ we have
$c\le q\,\mathbb E[1/(X_j+1)]$. Also $q-w=k+r-1$, so $c\ge w$ forces

$$
 g_j:=\frac qk\Big(1-\mathbb E\frac1{X_j+1}\Big)\ \le\ 1+\frac{r-1}k .
$$

The identity $\frac1{t+1}=\sum_i(-1)^i\binom ti/(i+1)$ and the
hypergeometric moments $\mathbb E\binom{X_j}i=\binom ji(k)_i/(q)_i$ give

$$
 g_4=2-2x+x\,\frac{k-2}{q-2}\Big(1-\frac{k-3}{5(q-3)}\Big).
$$

The bound $\frac1{t+1}\le1-\frac t2+\frac13\binom t2$ for the integers
$0\le t\le5$ gives

$$
 g_5\ge\tfrac52-\tfrac{10}3x .
$$

*Cases.* Recall that $k\ge p\ge4$.

* **$r\ge4$.** Then $p=r+d\ge5$, so $j=5$ is allowed. Using $x\le1/r$
  and $k\ge p\ge r+1$,
  $$g_5\ge\tfrac52-\tfrac{10}{3r}>2-\tfrac2{r+1}\ge1+\tfrac{r-1}k.$$
  The strict inequality is $3r^2-5r-20>0$.
* **$r\in\{2,3\}$, $k=4$.** Then $x=3/(q-1)\le1/4$ and the last term of
  $g_4$ is positive. So $g_4>3/2\ge1+(r-1)/4$.
* **$r\in\{2,3\}$, $k\ge5$.** Here $(k-2)/(q-2)\ge 3x/4$, which is
  equivalent to $q(k-5)+2k+2\ge0$. Also $(k-3)/(q-3)\le x\le1/2$. Hence
  $g_4\ge f(x)=2-2x+\frac{27}{40}x^2$, which is decreasing on $[0,1/2]$.
  * For $r=3$: $f(1/3)=\frac{169}{120}>\frac75\ge1+\frac2k$.
  * For $r=2$, $k=5$: $x=4/(q-1)\le1/3$, so
    $g_4\ge\frac{169}{120}>\frac65$.
  * For $r=2$, $k\ge6$: $f(1/2)=\frac{187}{160}>\frac76\ge1+\frac1k$.

Every case contradicts $c\ge w$. $\square$

The margin is strict but thin. The largest ratio $c/w$ over reduced
triples is $14/15$ at $q=11$ and $2923/2964\approx0.986$ at $q=40$, so
it approaches one as $q$ grows. Within this method the weights cannot be
lowered by any constant factor.

### 3.4 Proof of the theorem

Start from the given partition. Repeat the following move while
possible. If a vertex $v\in S$ has at most $w(v)$ neighbours in one of
the current sides, remove it from $S$ and add it to the **other** side.
This adds at most $w(v)$ edges to the cut and removes $w(v)$ from the
sum, so the left side of (T) does not increase. Both sides stay
nonempty, and neither contains all of $G$. By vertex-criticality the
graphs they induce are therefore $q$-colourable.

When no move is possible, every remaining $v\in S$ has a reduced
profile $(a_v,b_v,d_v)$ for its weight, since $a_v+b_v+d_v=d(v)=q-1+w(v)$.
Proposition 2 and Lemma 3 give

$$
 q\ \le\ W'+\sum_{v\in S'}c_q(a_v,b_v,d_v)\ \le\ W'+\sum_{v\in S'}w(v)
 \ \le\ W+\sum_{v\in S}w(v).
$$

Here $W'$ and $S'$ are the final cut size and separator. The middle
inequality is strict when $S'\neq\emptyset$. $\square$

### 3.5 Equality

**Proposition 4.** Suppose equality holds in (T).

1. Any maximal sequence of moves empties $S$. Each move adds exactly
   $w(v)$ edges to the cut, so the final partition $(A',B')$ is an edge
   cut of exactly $q$ edges.
2. In every pair of $q$-colourings of $G[A']$ and $G[B']$, the cut
   endpoints on one fixed side all receive the same colour. The $q$
   endpoints on the other side receive $q$ distinct colours.

*Proof.* Part 1 follows from the strictness noted in §3.4, since the
chain of inequalities must be tight.

For part 2, a cut of exactly $q$ edges gives $q$ conflict events of
probability $1/q$ each that cover all permutations. These events are
therefore pairwise disjoint. The events $\{\pi(\beta_1)=\alpha_1\}$ and
$\{\pi(\beta_2)=\alpha_2\}$ are disjoint exactly when the pairs
$(\alpha_1,\beta_1)$ and $(\alpha_2,\beta_2)$ agree in exactly one
coordinate. A family of $q\ge2$ such pairs lies in a single row or a
single column, with no repeated entries. So one side is monochromatic
and the other rainbow.

Fixing the colouring of one side fixes which side is monochromatic,
because that side remains monochromatic whatever the other colouring
is. Varying the two colourings one at a time therefore never changes
the roles. $\square$

Part 2 is the colouring statement in the known description of
separating edge sets of size $q$ in $(q+1)$-critical graphs, due to
Toft (1970) and independently Gallai (§4). That description also says
that each rainbow endpoint meets exactly one cut edge, and that both
sides complete to smaller critical graphs. So equality in (T) always
comes from such a cut, by moving the separator vertices one at a time
onto its sides.

## 4. Relation to the literature

Known results on separators of colour-critical graphs. Statements and
attributions follow the surveys in Stiebitz and Toft,
[A Brooks type theorem for the maximum local edge connectivity](https://arxiv.org/abs/1603.09187),
§2, and Schweser, Stiebitz and Toft,
[Coloring hypergraphs of low connectivity](https://arxiv.org/abs/1806.08567).

| Result | Attribution | Relation to (T) |
| --- | --- | --- |
| $k$-critical graphs are $(k-1)$-edge-connected, and no separating vertex set is a clique | Dirac (1952) | (T) with $S=\emptyset$ |
| Separating vertex sets of size at most two: an independent pair, with forced equal colours on one side and forced different colours on the other | Dirac (1952), Gallai (1963) | (T) gives only weight conditions here |
| A separating set of one vertex and one edge forces a Hajós join | Stiebitz–Toft, Thm 2.5 | Mixed separator, but structural rather than numerical |
| A separating edge set of size at most $k$ in a $(k+1)$-critical graph has size exactly $k$, with one side monochromatic and the other rainbow | Toft (1970); Gallai, independently | The equality case of (T), after the moves |
| The low vertices induce a Gallai forest | Gallai (1963) | Low vertices are exactly the weight-one vertices |

**We did not find (T), or any bound counting separator vertices by
degree-dependent weights, in these sources.** Nor did we find any
numerical bound combining cut edges with separator vertices. The search
on 17 December 2026 covered:

* both survey papers above: the first read in full, the second up to
  its later sections;
* web searches for weighted and mixed separator bounds in critical
  graphs, for separators of low vertices, and for the size-$k$
  edge-cut structure.

Not yet checked: Toft's 1970 thesis; Dirac, Sørensen and Toft,
[An extremal result for graphs with an application to their colourings](https://geodesic.mathdoc.fr/item/JRAM_1974__0268_0269_151465)
(1974); the Jensen–Toft problem book *Graph Coloring Problems* (1995);
and work on critical graphs with chromatic number close to maximum
degree, for Corollary 1's connectivity bound. The proof is short enough
that the result may be folklore. Ask a specialist before calling it new.

## 5. Checks

From this directory, with standard Python 3.10+ and assertions enabled:

~~~sh
python -B -S note_check.py
~~~

It takes about ninety seconds. The output is recorded in
[note_check.txt](note_check.txt). The script is independent of Codex's
[verify.py](verify.py), [audit.py](audit.py) and [pair.py](pair.py).

* **Brute force.** It tests 16 graphs: odd cycles, cliques, odd wheels,
  the Grötzsch graph, the Moser spindle, two Hajós joins and five joins
  of cycles with cliques or cycles. Each is first confirmed to be
  vertex-critical. Then all 2,428,168 partitions with $A,B$ nonempty are
  tested against (T). At each of the 1,278 equality cases the script
  runs the moves of §3.4, confirms the predictions of Proposition 4
  part 1, and checks the colouring pattern of part 2 on one pair of side
  colourings.
* **Rate lemma.** For $4\le q\le15$ the rate is computed by enumerating
  every random set $Q$ and compared with the closed formula. It is also
  checked against the three short-case closed forms, and checked to be
  below $w$ on every reduced triple. For $16\le q\le40$ the formula
  version is checked as a numerical cross-check of the analytic
  argument. The proof itself needs computation only for $q\le12$.

The computer checks test the theorem on examples and confirm the finite
step. The proof for all graphs is the argument above.

## 6. What this gives the Earth–Moon problem

(T) is a necessary condition on any 12-critical graph, so in particular
on a hypothetical biplanar counterexample to eleven colours. It forbids
small separators made of vertices of low degree (Corollary 2), and it
feeds the further separator drafts in this folder. It does not use
biplanarity and does not by itself bound the chromatic number. The
interval remains 9–12.
