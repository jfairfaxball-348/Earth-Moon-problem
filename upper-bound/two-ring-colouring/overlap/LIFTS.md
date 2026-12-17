# Potential estimates for the identified graphs

All notation and imported results are listed on the [front page](README.md).
Here the interior estimate for a 12-critical graph $X$ means
$$
  \rho_X(C)\ge \rho(X)+134
  \qquad (2\le |C|\le |X|-2). \tag{4}
$$
All potentials are even. We first give two ways of proving (4)
where the earlier potential threshold of 66 is unavailable.

## 1. Small complements

Suppose $X$ is 12-critical, deleting at most two exceptional vertices
leaves a $K_9$-free graph, and no $K_{10}$ consists entirely of low
vertices. In particular $X$ has no $K_{11}$.

**Claim.** Equation (4) holds for $2\le |X-C|\le20$, $|C|\ge2$,
without a lower bound on $\rho(X)$.

Here are the details of the reduction from
[the first potential note, pages 2–4](../twelve/report.tex). Put
$\psi=\rho(X)$. If there is a violation choose a violating set $C$ of
least potential $\sigma$ in the indicated size range. Write $O=V(X)-C$.
For any eleven-colouring of $C$, replace it by a clique of eleven
colour labels and preserve the incidences from $O$ to those colours.
This graph cannot take eleven colours, by permuting back. Take a
12-critical subgraph $F$ using $i$ labels and ordinary sites $U\subseteq O$.
Both parts are nonempty. Let $b$ be the number of edges inside $U$ or
from $U$ to $C$ in $X$ less the number of edges meeting $U$ in $F$.
Let $c$ count missing pairs of used labels. Then
$$
  \sigma-\rho_X(C\cup U)=\rho(K_i)-\rho(F)+22(b+c).
$$
The drop is at least 22. Hence $U=O$ by minimality if at least two
would be left out, and by $\rho_X(V-x)\ge\psi+112$ if only one
would be left out. The small-complement restriction is preserved by
every enlargement used here.

Only one label is possible. For three through ten the drop would
exceed 132. For two or eleven, $F$ would have to be 12-Ore with
$b=c=0$. Every nontrivial 12-Ore graph contains two disjoint
eleven-cliques, one on the edge side after deletion of its edge and
one on the split side avoiding the split site, by induction from
$K_{12}$. With two labels these would require two disjoint ordinary
ten-cliques, each using both exceptional sites. For eleven labels the
strict interiors of the last Ore composition contain an ordinary-or-label
ten-clique and eleven-clique respectively, with no edges between them.
The edge-side ten-clique is obtained by avoiding the ends of the
deleted edge, using the two disjoint eleven-cliques if the edge side
is nontrivial. The eleven-clique needs a label, and the ten-clique
also needs one unless it contains both exceptional vertices. In that
last case the eleven-clique needs at least three labels. To see directly
why a completely ordinary ten-clique in the strict edge side cannot
suffice here, use the following stronger observation. The edge side
retains an eleven-clique after the edge deletion. If the edge graph
is nontrivial it has an eleven-clique avoiding both ends of that edge
(as in the first potential note, page 3). If it is $K_{12}$, its
strict interior consists of ten vertices of degree eleven. They would
all be ordinary, and $b=0$ makes them low in $X$, also impossible.
Thus labels in the two strict interiors would be nonadjacent, contrary
to $c=0$. Finally $F=K_{12}$ with two labels gives an all-low
ordinary ten-clique and with eleven labels gives $|O|=1$.

For one label $F$ is non-Ore since $X$ has no eleven-clique.
Also $\rho(F)\ge130-132=-2$. Gallai's small-order bound excludes
orders 14 through 21 at this potential, order 13 is impossible, and
$K_{12}$ is excluded. Thus $|O|+1\ge22$, proving the claim.

The reduction works verbatim for a minimum-potential violation over
the full range of (4). In that case it yields the single-label
conclusion for every colouring of $C$, with $|O|\ge21$.

## 2. A one-vertex split at potential 46 or more

Suppose $X$ has order $k\le88$ and a biplanar lift $Z$ splitting one
vertex into two independent sites with an edge bijection. Then it is
$K_{10}$-free. If $\psi\ge46$ we claim (4). The
[through-99 lemma](../through-99/report.tex) covers $\psi\ge66$.
For $46\le\psi\le64$, the lift has deficit
$D_Z=(2k+\psi-132)/22\le4$.

Suppose there is a minimum-potential violation over the full range.
Use section 1 with $w=e_X(C,O)$ and
$t=1+\lfloor(\sigma-\psi-44)/22\rfloor$. The single-label conclusion
gives
$$
 1\le t\le5,\qquad \sigma\ge\psi+22t+22,\qquad w\ge11 .
$$
In each colouring all but at most $t-1$ crossings end in one colour
on $C$, and at most $t-1$ crossings repeat an $O$ endpoint beyond
its first occurrence. These are two separate consequences of $b\le t-1$.

The repeated-endpoint count from [critical cuts, pages 2–3](../critical-cuts/report.tex)
gives at least $6-D_Z$ repeats. Indeed lift each side to all its
preimages. On $O$ we have $e_X(O)\ge5|O|-2$ by $w\le|O|+4$.
On $C$ we have $\sigma\le196$. Each side has a component of size
at least three in each page. Otherwise even allowing one extra site
the two pages on that side have at most $3.5(m+1)-6$ edges for $m$
original vertices, impossible in both cases ($|C|\ge3$).
Each completed page costs at least three repeats. Removing added
edges loses at most $D_Z$, and merging the split vertex cannot
decrease repeats since edges correspond bijectively. Thus $t\ge3$.

For $x\in C$ let $w_x$ be its crossing count. Minimality applied
to $O+x$ gives
$$
 22(w-w_x)\ge 2\sigma-\psi-130\ge44t-40,\qquad w-w_x\ge2t-1 .
$$
Form $t$ disjoint pairs of crossing edges, each pair having different
$C$ ends. Even one or two prescribed valid pairs extend to such a
pairing, since with $j$ pairs left at least $2j$ edges remain and
at least $2j-1$ are outside every one group. Add the corresponding
edges to $X[C]$. Every colour would miss at least $t$ crossings,
so the augmented graph has a 12-critical subgraph $A$. If it uses
$b'$ distinct new edges, minimality on its vertex set gives
$$
  \rho(A)\ge\sigma-22b'\ge68+22(t-b').
$$
In particular $b'\ge t-1$. At $t-1$ it must be Ore. Two disjoint
eleven-cliques need at least five additions, three on a clique
avoiding the split site and two on the other. Indeed removing one
endpoint of each new edge must reduce the remaining clique to at
most eight or nine respectively. For $K_{12}$ the at most four
missing edges have no vertex cover of size two, since $X$ is
$K_{10}$-free. Two missing edges are disjoint and one of the other
two perfect matchings on their ends consists of old edges. Otherwise
two more missing edges blocking the alternatives share an end, and
that end and its mate in the original matching cover all missing
edges. Reroute the two pairs along the old matching. This would
leave at most $t-2$ distinct new edges available, impossible.

Thus every pairing needs $t$ distinct new edges. By prescribing pairs,
the $C$ boundary is independent and at most one site has multiple
crossings. At least $2t-1$ sites have exactly one. In the completed
lift mark the two incident faces at each such crossing. Every mark
needs an added edge. For an opposite vertex over $O$ the second
crossing is new by uniqueness. For one over $C$ either the other
crossing or the edge within the lifted $C$ is new by independence.
An added crossing pays at most one mark per face. An added internal
edge pays at most one per endpoint, since a singly incident endpoint
cannot have the same opposite vertex on both faces. Therefore
$2t-1\le D_Z\le4$, contradicting $t\ge3$. This proves (4).
The argument adapts [deficit, pages 11–12](../deficit/report.tex).
The lower threshold uses $68+22>86$ and $68+44>108$.

## 3. Two more descents

Call a critical choice after deleting a low root and merging two
nonadjacent neighbours a **descent** if it omits at least two original
vertices, counting the root and counting both terminals as retained.
Let $Y$ be a 12-critical graph with a one-vertex split as above and
$\psi=\rho(Y)\ge46$. We show
$$
   |Y|\ge49,\qquad (|Y|,\psi)\ne(49,78). \tag{5}
$$
Only orders at most 49 need consideration. The
[one-split lemma, deficit page 20](../deficit/report.tex) gives
$k=|Y|\ge38$, $\psi\le78$ and $D_Z=0$ if $k\le48$.
Thus below 49 we have $38\le k\le43$ and $\psi=132-2k$.
In the additional case $(49,78)$ the lift deficit is two.

If no descent exists apply [equation (2)](COUNT.md) with $b\le1$.
At $d=12,D_Z=0$ this requires $1000k\ge52073$. At
$d=16,D_Z=2$ it requires $1000k\ge60885$. Both fail.

For a descent to a critical graph $X$ let $A$ be the lift of its
vertex set in $Y$ and $a=e_Y(A)-e(X)\ge0$. Then
$\rho_Y(A)=\rho(X)+130-22a$. Deleting the merged site leaves
a subgraph of $Y$, so $X$ is $K_{11}$-free. By (4),
$\eta=\rho(X)\ge\psi+4\ge50$. Its order $l$ is at most $k-11$.
Indeed omitting $p=2,\ldots,9$ vertices costs at least
$112p-22\binom p2>216-\psi$ by minimum degree. Deleting at most two
exceptional vertices of $X$ leaves a biplanar graph.

There is no all-low ten-clique in $X$. It would contain both exceptional
sites. Its exterior, on at most 28 ordinary vertices, remains
eleven-colourable even after three edge additions. Otherwise a critical
subgraph on $m$ such vertices would have potential at least
$264-2m-66>108$. In every exterior colouring each clique vertex sees
the same two exterior colours, both distinct, by Hall's theorem.
Three different exterior contacts could be made a triangle. With just
two contacts the clique extends to an eleven-clique, also impossible.

We need (4) for $X$. At $\eta\ge66$ use the through-99 lemma. Otherwise
$k\le43$ and $l\le32$. A minimum-potential violation would have
$|O|\ge21$ by section 1. It also has $|C|\ge12$. Indeed the pairing
construction in section 2 still works up to the existence of $A$,
using $\eta\ge50$, $w\ge11$ and $1\le t\le5$. No split or repeat
estimate is needed for that step. A graph on at most eleven vertices
takes eleven colours even after additions. This contradicts $l\le32$.

**A second descent is compulsory.** Otherwise the low vertices of $X$
are independent. To protect a low neighbour of a low root one can
choose a nonedge among the ten others since $K_{11}$ is absent.
Deleting the independent low set leaves a graph requiring at least
eleven colours and without an eleven-clique. It has at least 73 edges
by Gallai and the general critical bound at eleven colours. But
putting $d_X=(2l+\eta)/11$, the remaining edge count is at most
$6l-23d_X/2$. For $l\le32$, $\eta\ge50$ this is at most 65, and for
$l\le38$, $\eta\ge82$ it is at most 55, using that $d_X$ is an even
integer.

The new critical graph after this descent is non-Ore. Deleting its
merged site eliminates all eleven-cliques, which excludes both
$K_{12}$ and a pair of disjoint eleven-cliques. Its potential is at
least $\eta+4$ by (4). Again at least ten sites are omitted. If
$l\le32$ its order is at most 21, impossible at positive potential
for a non-Ore graph by Gallai. Otherwise $\eta\ge82$, so the last
potential must be 86 and the order at most 27. Integrality forces
order 23. Removing at most three exceptional sites leaves a
$K_9$-free graph, precisely the excluded case of
[deficit, pages 13–15](../deficit/report.tex). This proves (5).
