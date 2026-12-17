# Comparing almost disjoint sets

Continue [the order argument](ORDERS.md), section 4. Keep the chosen
maximum-size $S$, write $s=|S|$, and use $I,J,A,C,i,j$ from that
proof. In this note we may replace $S'$ by **any** set satisfying

$$
 50\le s'=|S'|\le s,\qquad \tau'\le B,\qquad
 s'\le51\ \Longrightarrow\ \tau'\le186,\qquad i\ge2.
$$

Every descent in question satisfies these requirements. Write
$\delta=\sum_{x\in I}(d_G(x)-11)$, $W_I=e(I,V-I)$ and
$\Delta=\rho_G(V-I)-\phi$. Then

$$
 \Delta=112i-22(e_G(I)-\delta)=11(W_I+\delta)-9i .
$$

## 1. Numerical bounds

If $s\le51$ then $B\le186$, since all genuine descents have at most
$s$ sites. Otherwise $B\le208$. At order $m$ the largest allowable
potential under a cutoff $b$ is bounded by

$$
 T(m,b)=264-2m+22\left\lfloor\frac{b-264+2m}{22}\right\rfloor.
$$

Use the cutoff 186 for sizes at most 51 and 208 otherwise.
Identity (1) of [the order proof](ORDERS.md) bounds
$\Delta+22e(A,C)+22D$ by
$$ T(s,b_s)+T(s',b_{s'})-130j-(264-2n). $$

With $j=0$ we have $W_I+2e(A,C)\ge42-2D$ by adding the two cuts.
Thus the left side is at least $462-9i+11\delta$. Substituting
$s+s'=n-i$ and $50\le s'\le s$ either gives an immediate contradiction
or forces $\delta=0$. In the latter case the
[low-forest bound](../overlap/PROOF.md#4-second-cutoff-and-very-small-intersections)
$e_G(I)\le28u+\binom{r+1}{2}$ for $i-1=7u+r$, $0\le r<7$,
gives $112i-22e_G(I)$ strictly above the cap. These substitutions
are included in [orders.py](orders.py).

With $j=1$ the upper bounds found by substitution are

| $i$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bound | 246 | 226 | 228 | 230 | 232 | 234 | 236 | 238 | 240 | 242 | 222 | 224 | 204 | 206 |

At $i=2$ use the [fixed-colour argument](ANCHOR.md), including
the equality case with two crossings or additions.
For $3\le i\le8$ the complete graph exceeds the bounds. For $i=9,10$
respectively we need $e_G(I)-\delta\ge35,40$, the cases already
excluded by the low-forest and partial-contact arguments there.
These arguments use no descent property of $S'$.

For the remaining sizes, $W_I\ge21-D$ gives the following bounds.
Let $h$ count the non-low vertices of $I$. Then $h\le\delta$.

| $i$ | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- |
| Maximum $\delta$ | 10 | 9 | 10 | 9 | 10 |
| Minimum $e_G(I)-\delta$ | 45 | 51 | 56 | 62 | 67 |

## 2. Identifications inside I

Suppose a set $S'$ remains possible with $j=1$. Choose such a set
with $i$ smallest, using the enlarged family above. No member of $I$
has six neighbours in $S'$. Otherwise adding it lowers $\tau'$ by at
least two, and the enlarged set either violates maximality of $S$
or belongs to the same family with smaller $i$. Also
$e(A,C)\le4$ since $\Delta\ge134$ and the upper bound is at most 242.
Any site of $S-S'$ has at most five neighbours in $S'$, including
possibly the common vertex.

**Claim.** For any low root in $I$ and any nonadjacent pair of its
neighbours in $I$, a critical choice cannot omit a further member of
$I$ besides the root. Otherwise take that descent set $S''$ with
its terminals restored. By the [two-or-more comparison](ORDERS.md)
applied to $S,S''$, we have $|S\cap S''|\le1$. Hence
$|S''-S'|\le i+1\le16$, and $|S'\cap S''|\ge34$.

Both terminals are in $S''-S'$. If these are the only sites there
they see at most ten sites of $S'$ together. If there are one or two
nonterminals there, each sees at most five sites of $S'$ and at most
three further sites inside the lift. These cases violate
minimum degree eleven in the quotient. For $|S''-S'|\ge5$ the
small-complement estimate in the new quotient gives
$\rho_G(S'\cap S'')\ge\rho_G(S'')+4$, as in
[overlap, proof section 2](../overlap/PROOF.md). Thus
$\rho_G(S'\cup S'')\le\tau'-4$. This union omits at least two sites
and has size at least $s'+5>s$, since $s+s'=n+1-i$ implies
$s-s'\le4$ for $i\ge11$. This contradicts maximality and proves
the claim.

Two useful consequences follow. A nonedge among the internal
neighbours of a low root must include every internal low neighbour.
A path of length two among the internal neighbours with degree-twelve
middle must have adjacent ends. In each case an offending identification
would leave a specified nonterminal with degree at most ten.

## 3. Degree count on 11 through 15 sites

Let $z$ count edges between the $h$ non-low vertices of $I$ and put
$l=i-h$. For each low vertex $v$ in $I$ let $r_v,t_v$ count respectively
its non-low and low neighbours in $I$. Its contribution to the edge
sum outside $z$ is $f_v/2$ where $f_v=2r_v+t_v$.
At most $\delta-h\le10-h$ non-low sites have degree above twelve.

If $t_v>0$, then $r_v+t_v\le8$. Otherwise choose a nonedge among
eight other neighbours avoiding the given low neighbour. Such a pair
exists by $K_9$ exclusion. If $r_v+t_v=8$ with $t_v\ge2$, there
must be a nonedge and it must contain all low neighbours. This leaves
exactly two low neighbours and six non-low vertices adjacent to both.
At least one of the six has degree twelve, contradicting the path
consequence. So $t_v\ge2$ implies $r_v+t_v\le7$.

First suppose $\max r_v=r\ge8$. Necessarily $r=8,9$ or 10.
The [large-contact calculation](CONTACTS.md) gives the missing-edge
bounds and two refinements to use in this branch. Otherwise the
basic estimates are $f_v\le2r$ and $r_v+t_v\le r$ for all lows.

It remains to treat $\max r_v\le7$. Put $b$ equal to the number
of low vertices of type $(r_v,t_v)=(7,1)$, and $a$ the number of
type $(7,0)$. These have $f_v=15,14$ respectively. The others have
$f_v\le\min(13,h+7)$ by the preceding degree bounds.

At type $(7,1)$ the seven non-low neighbours form a clique since
every nonedge has to include the low neighbour $u$. This $u$
misses all degree-twelve members of the clique by shortcutting,
as otherwise nine sites form a clique. Thus
$r_u\le h-(7-(\delta-h))=\delta-7\le3$, giving $f_u\le\delta+1$.
When $b>0$ we must have $h\ge7$, and we save at least $12-\delta$
units on one of the other vertices.

Also $b\le2$. For $h\le9$ three such roots would be pairwise
nonadjacent by the bound $r_u\le3$. Their three seven-sets have at
least $21-2h$ common members, at least $21-2h-(10-h)=11-h\ge2$
of degree twelve. Protect two of these at the first root by identifying
its low neighbour with a different degree-twelve member of its own
seven-set. The claim in section 2 keeps both protected vertices and
both other roots. They become or remain low and retain all edges
between them, an induced low diamond. This violates Gallai's theorem.
For $h=10$ use the [overlap test](CONTACTS.md) for three actual
eight-cliques. The same test gives $a+b\le2$ if $h=\delta$ and
at most three edges are missing among the non-low sites.

## 4. Last arithmetic

For the first branch put $F=2rl$, $T=rl$. For the second use

$$
 F=15b+14a+(l-a-b)\min(13,h+7)-(12-\delta)\mathbf1_{b>0},\qquad
 T=8l-a.
$$

These bound $\sum f_v$ and the internal degree sum at low sites.
In the second branch $2z+7(a+b)\le11h+\delta$. Always
$z\le\binom h2$, reduced by the missing edges above and by at least
$h-8$ when $h>8$, since deleting an endpoint per missing edge
leaves a clique. Use the larger of simultaneous reductions. The
two elementary bounds are

$$
 e_G(I)-\delta\le
 \min\left(z+\lfloor F/2\rfloor,
          \lfloor(T+11h+\delta)/2\rfloor\right)-\delta .
$$

Enumerating $0\le h\le\delta$ through the tabulated caps, the allowed
$z$, $0\le b\le2$ and $0\le a\le l-b-\mathbf1_{b>0}$ in the second
branch gives respective maxima at most $41,48,55,61,66$. This
[finite calculation](orders.py) counts only necessary inequalities,
so extra numerical profiles do not compromise the exclusion.
Each maximum is below the required minimum, completing the comparison.
