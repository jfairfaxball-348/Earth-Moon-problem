# The rate inequality for larger palettes

This completes the [mixed cut proof](README.md). The cases $4\le q\le12$
are finite and checked there. Below $q=4$ no reduced profile exists.

Take $q\ge13$, $a\le b$, $a,b\ge w+1$, and $a+b+d=q-1+w$ with
$w\ge1$, $d\ge0$. Use the following parameters.

$$
 r=a-w+1\ge2,\qquad p=q-b=r+d,\qquad k=q-a\ge p,
 \qquad q=w+r+k-1 .
$$

In a population of $q$ colours, $k$ are available on the first side.
Draw $p$ without replacement for the second side. Write $X$ for the
number available on both sides and $J=p-X$ for the number of drawn
colours forbidden on the first side. We must prove

$$
 C=q\mathbb E\frac{\mathbf1_{J\ge r}}{X+1}<w.
$$

## Short cases

* If $w=1$ then $a=r$. All $a$ forbidden colours must be drawn
  for the indicator to be one. Hence
  $C=\binom{p}{a-1}/\binom{q-1}{a-1}<1$, since $a\ge2$ and $p\le q-2$.
* If $d=0$ then $p=r$ and $C=q\binom{a}{r}/\binom{q}{r}<w$.
  Cancel $q$ and the factor $a-r+1=w$. The remaining $r-1$ factors
  in the numerator are strictly smaller than their denominator partners
  since $k\ge2$.
* If $r=2$ and $p=3$, only $X=0,1$ contribute, and $a=w+1$. Thus
  $$ C=\frac{a(a-1)(a-2+3k/2)}{(q-1)(q-2)}<a-1.$$
  The difference $(q-1)(q-2)-a(a-2+3k/2)$ equals
  $(k/2-1)a+(k-1)(k-2)>0$ since $k\ge3$.

Assume from now on $w\ge2$, $p\ge r+1$ and $p\ge4$.

## Two moments

By increasing the size of the available population by one in the
binomial sum and applying Vandermonde's identity,

$$
 \mathbb E\frac1{X+1}
 =\frac{\binom{q+1}{p+1}-\binom{q-k}{p+1}}
 {(k+1)\binom{q}{p}}
 \le\frac{q+1}{(p+1)(k+1)}.
$$

Using $J=p-X$ and $\mathbb E X=pk/q$ gives

$$
 \mathbb E\frac J{X+1}\le\frac{a}{k+1},
 \qquad
 \mathbb E\frac{J(J-1)}{X+1}
 \le \frac{p\,a(a-1)}{q(k+1)}.
$$

For the second formula expand the left as
$p(p+1)\mathbb E[1/(X+1)]-2p+\mathbb E X$.
The two majorants $J/r$ and $J(J-1)/(r(r-1))$ for the indicator give

$$
 C\le \frac{qa}{r(k+1)},\qquad
 C\le\frac{p\,a(a-1)}{r(r-1)(k+1)}.
$$

Suppose $C\ge w$. Since $p<k+1$, the second bound forces
$w>(r-1)(r-2)$, by
$wr(r-1)-a(a-1)=(w-1)((r-1)(r-2)-w)$.
The first bound gives

$$
 k\le 1+\frac w{r-1}+\frac r{w-1}.
$$

In particular $w\ge r+1$. For $r\ge4$ this follows from the previous
strict lower bound on $w$. For $r=2,3$ the alternatives $w\le r$
give $q<13$ by the bound on $k$. Consequently

$$
 x=\frac{k-1}{q-1}\le\frac1r ,
$$

since $(r-1)(k-1)\le w+r-1$.

## Sampling only four or five colours

Let $X_j$ count available colours among just the first $j$ draws.
For $j\le p$, $C\le q\mathbb E[1/(X_j+1)]$. To get a contradiction
it suffices to prove

$$
 g_j=\frac qk\left(1-\mathbb E\frac1{X_j+1}\right)
 >1+\frac{r-1}{k},
$$

because $q-w=k+r-1$. Expanding the identity
$1/(t+1)=\sum_i(-1)^i\binom ti/(i+1)$ and using
$\mathbb E\binom{X_j}{i}=\binom ji\binom ki/\binom qi$ gives

$$
 g_4=2-2x+x\frac{k-2}{q-2}
 \left(1-\frac{k-3}{5(q-3)}\right),
 \qquad g_5\ge\frac52-\frac{10}3 x .
$$

For the latter inequality one may truncate the expansion after the
quadratic term for $1/(t+1)$. Directly,
$1/(t+1)\le 1-t/2+\binom t2/3$ for integer $0\le t\le5$.

* If $r\ge4$, take $j=5$. Then
  $g_5\ge5/2-10/(3r)>2-2/(r+1)\ge1+(r-1)/k$, using $k\ge r+1$.
  The strict middle inequality reduces to $3r^2-5r-20>0$.
* If $r=2,3$ take $j=4$. For $k=4$ we have $x\le1/4$, so
  $g_4>3/2\ge1+(r-1)/k$. For $k\ge5$,
  $(k-2)/(q-2)\ge3x/4$ and $(k-3)/(q-3)\le x\le1/2$.
  Thus $g_4\ge f(x)=2-2x+27x^2/40$, decreasing on $[0,1/2]$.
  For $r=3$ use $f(1/3)=169/120>7/5$. For $r=2$ and $k=5$
  we again have $x\le1/3$ since $q\ge13$. For $r=2$ and
  $k\ge6$ use $f(1/2)=187/160>7/6$.

This contradicts $C\ge w$ in all cases. Only the single-vertex
estimate is being proved here. The simultaneous two-list calculations
for the stronger seven-vertex result are specific to eleven colours.
