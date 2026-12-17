# A Dirac bound on the reachable omissions

**Proposed theorem.** Let $q\ge3$ and let $H$ have chromatic number
$q+1$ and no $(q+1)$-clique. Begin with any $q$-colouring omitting
one vertex. At the omission we may take a colour occurring exactly
once on its neighbours, leaving its former owner uncoloured.
Write $D$ for all vertices reachable as omissions, including the
start. For $z\in D$ put
$$
 \delta_z=d_H(z)-q,\qquad M=\{z\in D:\delta_z>0\},\quad m=|M|.
$$
Write $b_1,b_2$ for the two largest values of $\delta_z-1$ on $M$,
padding with zeros if necessary. Then
$$
 \boxed{\quad \sum_{z\in D}\delta_z\ \ge\ m+b_1+b_2\ \ge\ q-2.\quad}
$$
Equality on the right forces $D$ to be a whole connected component
of $H$, a Hajós graph of order $2q+1$. In particular there is
equality on the left as well in that case.

Here the Hajós graphs consist of a clique of size $q-1$, two
nonadjacent vertices complete to it and a separate clique of size
$q$ partitioned into two nonempty sets, each joined just to its
corresponding vertex of the pair. They have chromatic number $q+1$
and total excess $q-2$. Thus the bound is attained for every $q$.
Indeed deleting one of the two specified vertices permits $q$
colours, and the theorem then forces the reachable set to be the
whole graph.

This is an all-order draft. The [classical theorem of Dirac](https://kostochk.web.illinois.edu/docs/2000/dm1998Stieb.pdf#page=2)
counts the total excess of an entire critical graph. Here $H$
need not be critical, vertices outside $D$ can have arbitrary
degree, and only two vertices of $D$ can contribute more than one
to the middle quantity.

## 1. Low components and distinct colours

At every omission all $q$ colours occur, so $\delta_z\ge0$ on $D$.
A low vertex in $D-M$ can transfer the omission to every neighbour.
Every neighbour of a low vertex belongs to $D$. At $z\in M$ the
neighbours outside $D$ use at most $\delta_z$ colours, since each
of those colours must occur at least twice among all neighbours
when $z$ is omitted. The colours on $H-D$ are fixed through all
moves.

Any $(q+1)$-critical subgraph of $H$ contains $D$ and every incident
edge at each low vertex, by its minimum degree. By [Gallai's
low-vertex theorem](https://kostochk.web.illinois.edu/docs/2000/dm1998Stieb.pdf#page=3)
every component on the low vertices is a Gallai tree. Its blocks
are cliques or odd cycles. If $M$ is empty, Brooks colours the
$q$-regular component of the omission, a contradiction.

Assume $m+b_1+b_2\le q-2$ and put $t=q-m\ge2$. Thus
$$
 \delta_z\le t-1,\qquad
 \delta_z+\delta_y\le t\quad(z,y\in M,\ z\ne y).
 \tag{1}
$$
Keep the exterior fixed and give all $m$ members of $M$ distinct
colours greedily, since each has at least $q-(t-1)=m+1$ choices.
Some low component $C$ must fail to extend. Its minimum internal
degree is at least $t$.

Let $L$ be the noncut vertices of a leaf block, or the whole
component if it is a single block. The [local list tests](BLOCKS.md#1-what-prevents-extension)
apply with $q$ in place of eight. Exterior colours must be the
same set at all vertices of $L$, with no repeat at an individual
vertex. Otherwise a greedy extension and the clique or cycle
list test colour $C$. See also [Kostochka and Stiebitz, Theorem 1.3](https://kostochk.web.illinois.edu/docs/2000/dm1998Stieb.pdf#page=4).
Since all sites in $M$ have distinct colours, the **neighbour
sets in $M$** are identical on $L$.

## 2. Every leaf uses all of $M$

For a leaf clique write $l=|L|\ge t$, let $c$ be its cut vertex,
and put $R=N_H(L)-L$. This is $c$ together with $q-l$ common
neighbours in $M$. There exists a colouring of $H-L$ obtained
by reaching an omission in $L$. In any such colouring $R$ must
be rainbow, since a repeat would leave $l$ colours for the clique.
Freeze the colours outside $L\cup R$. The lists on $R$ have sizes
at least
$$
 l+d_R(z)-\delta_z
$$
with $\delta_c=0$. They exceed the internal degrees by (1).
Thus the lists on any independent set are pairwise disjoint, as
a repeat could otherwise be prescribed and $R$ finished greedily.

Vertex $c$ has another block, so it cannot see all $q-l$ common
contacts. Extend $c$ and a missed contact to a maximal independent
set $I$ of $R$. It dominates $R-I$. The total list size on $I$
is therefore at least
$$
 |R|+(l-1)|I|-(t-1)(|I|-1)
 = q+(l-t)(|I|-1).
$$
Consequently $l=t$ and all $m$ sites touch the whole leaf outside
$c$.

For a single clique of order $s\ge t+1$, take $R$ to be its $q+1-s$
common neighbours. There is a nonedge by the clique exclusion.
Extend it to a maximal independent set $I$ of size $j\ge2$.
The same list argument now uses
$\sum_{z\in I}\delta_z\le jt/2$, by summing (1) over pairs.
The list sum is at least
$$
 q+1-s+(s-1-t/2)j \ \ge\ q+s-1-t\ \ge\ q.
$$
Thus $s=t+1$, $R=M$, $j=2$ and all inequalities are equalities.
This holds for **every** such nonedge and every colouring of $H-L$.

For a longer odd cycle, single or leaf, every member of $L$ has
internal degree two. Therefore $t=2$ and again all of $M$ sees $L$.

## 3. Multiple blocks and cycles

If $C$ has multiple blocks, each site in $M$ has at least $2t$
contacts in $C$, from two leaves. The same is true for a single
long odd cycle since $t=2$. In a colouring of $H-C$, freeze
everything outside $M$. Lists on $M$ have size at least
$2t+d_M(z)-\delta_z\ge t+1+d_M(z)$. A repeat on $M$ suffices
to colour $C$, by the strict list inequality at any noncut leaf
vertex and greedy colouring towards it. If there is a nonedge
in $M$, extend it to a maximal independent set. Its lists are
pairwise disjoint by greedy completion, yet their sizes sum to
at least $m+2t>q$. Hence $M$ is a clique.

Every site in $M$ now has degree at least $m-1+2t=q+t-1$,
attaining the maximum in (1). It has no further neighbours,
so $D$ is a whole component. If $m\ge2$, (1) gives $t=2$.
In either case $m=1$ or $t=2$ the total excess is $q-2$.

We use the following conclusion here and again below. Whenever
$D$ is a component with total excess $q-2$, any critical subgraph
as in section 1 lies on exactly $D$. Dirac's bound requires
excess at least $q-2$, so it includes every edge of $H[D]$.
Dirac's equality theorem gives the asserted Hajós graph.

## 4. A single clique and its two sets of contacts

It remains to consider $C=L=K_{t+1}$. Every nonedge in $M$ is a
maximal independent pair, and its endpoints have no common
neighbour in $M$, by the equality in the domination count of
section 2. Thus $H[M]$ consists of two anticomplete nonempty
cliques $X,Y$. Indeed a shortest path between nonadjacent sites
in one component would exhibit a nonedge with a common neighbour.

In every $q$-colouring of $H-C$ freeze the vertices
$W=V(H)-(C\cup M)$. The lists on $X$ are all the same set
$P_X$ and on $Y$ all the complementary set $P_Y$, since every
cross pair has disjoint lists summing to $q$. Equality in the
list sizes also says that for each $z\in X$ its neighbours in
$W$ have the colours of $P_Y$ exactly once each. The reverse
holds for $Y$. In particular $|P_X|\ge |X|+1$ and
$|P_Y|\ge |Y|+1$ by (1).

**All neighbours of $M$ lie in $D$.** Begin with a reachable
omission at $u\in C$. Its $q$ neighbours are $(C-u)\cup M$,
all of different colours. Fix $z\in X$ and a neighbour $a\in W$
of colour $i\in P_Y$. If $i$ is on $C-u$, choose any $y\in Y$.
Transfer $y$'s colour to $u$, then colour $y$ by transferring
$i$ from its owner in $C-u$. This is a single move since $i$
is in $P_Y$ and the colours on $M$ were distinct and avoided $i$.
The omission is again in $C$, now with $i$ on $Y$. If $i$ was
already on $Y$, no change was needed.

Transfer the colour of $z$ to the current omission in $C$.
Now $a$ is the only source of $i$ at $z$, since $z$ misses $Y$
and the colours at its contacts in $W$ are distinct. Thus $a$
is reachable. The same argument applies from $Y$. This proves
the claim and shows that $D$ is a whole component.

If $m=2$, (1) and equality on the missing pair give total excess
$t=q-2$. Section 3 finishes the proof. We next exclude $m>2$.

## 5. A third high site would permit a swap

Let $m>2$. In any colouring of $H-C$, a neighbour $a\in W$
of $M$ cannot change colour alone. At a site seeing $a$, the
set of colours seen in $W$ would have to change, since repeats
are impossible. If a site in $M$ misses $a$, its unchanged list
fixes the two complementary palettes. Such a site exists because
$a$ cannot touch both $X$ and $Y$, whose required exterior
palettes are disjoint.

By section 4, $a$ is low. Its $q$ neighbours all lie in $H-C$.
They use all $q-1$ colours other than its own, with exactly one
repeated colour. Any neighbour in $M$ can change colour alone
since its clique has a spare colour in its palette. Such a
neighbour must have the repeated colour, or its change would
allow $a$ to change too, contradicting the same argument applied
in the new colouring. Since the neighbours in $M$ have distinct
colours, **$a$ has exactly one neighbour in $M$**.

Take a component of low vertices in $W$ touching $M$. It has
minimum internal degree at least $q-1$. If $q=3$ then $m>2$
is already impossible. For $q\ge4$ a leaf or single block has
to be a $q$-clique. Each of its at least $q-1$ noncut vertices
has a single contact in $M$. They cannot all use the same site,
since the site has at most $q-2$ contacts in $W$ by the palette
sizes above.

Take two such vertices $a,b$ with different contacts $z,w$.
They can exchange their colours after a suitable choice of the
colours on $M$. If $z,w$ lie in the same clique, the colours of
$a,b$ already avoid that clique's palette. If in opposite
cliques, choose the colours on each clique so that $z$ avoids
the colour of $b$ and $w$ avoids the colour of $a$. This is
possible by the spare colour in each palette. The swap preserves
properness since $a,b$ are noncut vertices with exactly the
stated exterior contacts.

But a third site of $M$ sees neither swapped vertex, so its
unchanged list fixes both palettes. At $z$ exactly one exterior
colour changed, contradicting the required occurrence of each
colour exactly once. This proves the theorem.

## Consequences

* In eight colours the middle quantity is at least six. At six
  the omitted vertex moves throughout a 17-vertex component
  containing an eight-clique. If every reachable degree is at
  most nine the separate [eight-omission proof](EIGHT.md)
  gives eight instead.
* In eleven colours on a biplanar graph it is at least **ten**
  whenever a one-omission colouring cannot be completed with
  eleven colours even by arbitrary recolouring. Equality at nine
  in the theorem would require an eleven-clique, whereas even
  [a nine-clique is impossible](https://jgaa.info/index.php/jgaa/article/view/paper582).
  This concerns a graph actually requiring twelve colours. A
  failed search using single moves alone does not certify that
  premise.
