# Bounds independent of the order

Write $J(G)$ and $I(G)$ here for the binary join and elementary nonedge identification counts in a **specified expanded construction**. The two children at a join are disjoint copies before root amalgamation. Repeated use of a subconstruction is charged separately. Duplicated edges on projection count once.

**Theorem.** If $G$ is biplanar and 10-constructible then every such construction has

$$
J(G)\ge 9,\qquad I(G)\ge 16.
$$

The first inequality uses the [three-join exclusion](README.md). The identification count reaches fourteen using just the [one-join theorem](../2026-12-12-nonedge-mergers/ONE_JOIN.md), clique arguments and planar gluing. The improvement to sixteen also uses [two joins](TWO.md) and the [four-site theorem](FRAME.md).

## Projection and accounting

At the last join use root $r$, tails $a,s$, marks $ra,rs$, and bridge $as$. Work with the images in the terminal graph under the final chain of identifications. A collapse $r=a$ restores the opposite parent via the bridge. Its full projection is proper since $r\ne s$. The case $r=s$ is symmetric. Without either collapse, restrictions to both **full** parents are proper. Each projection is itself constructible by identifying vertices of the induced independent fibres in each parent.

If $d_1,d_2$ count vertices lost on the two restrictions, and the projected parents meet in $h$ sites, the number of identifications after the join is $d_1+d_2+h-1$, by subtracting orders of the two unions. Charge each parent the identifications within it and its own $d_i$. Write $i,j$ for these two costs. These suffice to construct the respective full projections, and
$$
I(G)=i+j+h-1.
$$
In particular neither projected parent needs additional budget beyond that of the given tree.

## An edge-deletion witness costs at least six identifications

Suppose a constructible $H$ has $H-e$ biplanar with $I(H)\le5$. Minimise joins subject to these conditions, allowing any $H,e$. The zero-join case is impossible. The two projected full parents each resist any single edge deletion by minimality, which also precludes either root collapse. The [reduction at a join](TWO.md#reduction-at-a-join) now gives the following.

* Both arms contain $e$ before the deletion. Neither mark occurs in $H$. Their double deletions are biplanar and restoring either missing edge makes each nonbiplanar. We call such a missing pair **sealed**. Either layer alone must become nonplanar on restoration, even allowing re-embedding.
* $4\le h\le6$. The lower bound is the one-hinge lemma on the common gap $e$. In particular, every surviving nine-clique of a full parent after cutting its mark contains $e$ and meets the other parent in at least four sites, by applying the same lemma on that smaller support.
* A zero-join parent forces $h\ge5$. Its two deleted edges are disjoint to avoid a nine-clique. Dropping $r$ from that parent still leaves a sealed copy of $K_9-e$.

Two elementary packing facts suffice. A nontrivial pure join tree contains two vertex-disjoint nine-cliques. At its last join select one in each child avoiding the root. A leaf can avoid any given vertex, and two disjoint cliques also permit avoiding any one vertex, proving the induction. A nontrivial construction with at most one identification contains two nine-cliques meeting in at most one site. If that identification follows the last join, project the two disjoint cliques. Otherwise select a clique avoiding the **marked edge** in each child. This is inductive because the two cliques from a nontrivial child have disjoint edge sets, and a leaf can avoid an endpoint.

Here is the useful general restriction. Suppose one projected full parent contains two nine-cliques $X,Y$ meeting in $k\le1$ sites. Say its mark is $ra$. Precisely one clique, say $X$, must contain the mark. They cannot both contain $ra$, and if neither did, $e$ would have to be in both. Then $e$ lies in $Y$ and is absent from $X$. At least four of the $h$ shared sites lie in $Y$. Consequently $X$ meets the opposite parent in at most
$$
h-4+k
$$
sites. If $as\ne e$, this upper bound must be at least three. Indeed $X-ra$ seals $ra$, the opposite arm seals $rs$, and the [two-root lemma](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex) applies to the bridge $as$. If $as=e$, the tail $a$ belongs to both $X$ and $Y$, so $k=1$. Also $h$ cannot be four in this exception, since $Y$ would contain all the shared sites including $r$, giving two common vertices with $X$.

Now exhaust the three possible overlaps.

* $h=4$. Neither parent is a leaf. Since $i+j\le2$, one has cost at most one. Its two cliques contradict the restriction above, even in the bridge exception.
* $h=5$. Here $i+j\le1$. If a cost-zero side is nontrivial, use $k=0$. Otherwise one side is a leaf, so $e$ avoids its tail and $as\ne e$. The other side has cost at most one, giving the contradiction with $k\le1$ if nontrivial. Two leaves are already excluded by the one-join theorem.
* $h=6$. Both costs vanish. A nontrivial side gives $k=0$ and again only two available shared sites in $X$. Two leaves are excluded as above.

This proves $I(H)\ge6$ at every order.

## Raising six to seven

The [four-site theorem](FRAME.md) and the two-join calculation now rule out $I(H)=6$ as well. Minimise joins under the new budget of six. The preceding projection, minimality and packing arguments apply unchanged, except that $h$ can now reach seven. Whenever one full projected parent is a leaf, a nine-clique on the opposite side surviving its mark must meet that leaf in **at least five** vertices. Use the four-site theorem with the leaf minus its two disjoint gaps. In particular when $h=5$ every nine-clique on the opposite side contains $r$, since a clique avoiding $r$ survives the mark.

* At $h=4$ the two costs sum to at most three and a nontrivial side of cost at most one gives the same contradiction as before.
* At $h=6$ they sum to at most one. A nontrivial pure side is impossible by the old restriction with $k=0$. Against a leaf, if the other parent has cost one and is nontrivial, $Y$ now takes at least five shared sites, leaving $X$ at most $6-5+1=2$. The bridge survives because a leaf forces $e$ disjoint from both marks.
* At $h=7$ both parents are pure. Take a nontrivial one. The disjoint cliques $X,Y$ above need at least three and four shared sites respectively, so $Y$ has exactly four. The opposite full parent has a ten-site leaf still missing at most one edge after its mark is cut. Indeed, in a pure tree with $l\ge2$ leaves each leaf loses at least one edge and the $l-1$ joins remove at most $2(l-1)$ original leaf edges altogether. There are at least two leaves with just one cut. Distinct leaves meet in at most one site, so the new mark can hit at most one of them. A parent that is itself a leaf has the same property directly. The surviving ten-site piece must lose $e$ as a second disjoint edge or retain a nine-clique. The four-site theorem applied to it and $Y-e$ gives a contradiction.

It remains that $h=5$ and $i+j\le2$. Any nontrivial pure side is impossible. If neither side is a leaf, both have cost one and the old restriction requires $as=e$.

### Two cost-one sides, with the bridge deleted

In one such parent $P$ all nine-cliques must contain $a$, since both gaps $ra,as$ use it. If its sole identification precedes its internal last join, choose a nine-clique surviving the internal mark in each child. At least one child is pure and can avoid the internal root. The two cliques would be disjoint. Thus the identification follows the internal join of two pure trees. If it acts on only one side, the two cliques chosen to avoid the root are still disjoint. Therefore it matches two private sites.

Choose one nine-clique in each child avoiding the internal root. The cliques must meet at the matched site $a$. One contains $ra$ and the other $as$, since each must lose an edge and their only intersection is $a$. In particular $r,s$ lie in opposite private parts. Neither internal tail can be $a$. Otherwise both cuts in that child use $a$, leaving a nine-clique avoiding $a$ by purity. Thus the internal bridge survives. Each internal side has lost its internal mark and one further edge. Restoring just the internal mark leaves a pure child minus one edge, still nonbiplanar. The sides meet only at their root and $a$, contradicting the two-root lemma.

### A leaf opposite a cost-two side

Let $P$ be the nontrivial side of cost two, $C$ the leaf and $f=ra$ the mark in $P$. The gaps $f,e$ are disjoint. Every nine-clique in $P$ contains $r$. There cannot be two meeting in at most one site by the old restriction at $h=5$, since $as\ne e$.

Consider the last internal join of $P$. If no identification follows it, one child is pure or both have cost one. In the latter case both offer nine-cliques avoiding their respective marked edges, giving an intersection of at most one. In the former case take a nine-clique in the pure side avoiding the internal root. It contains $r$, which is therefore private. The opposite child must lose $e$ as well as its internal mark or it already contradicts minimality. The first child must lose $f$ for the same reason. Neither of these two gaps can be the internal bridge, as each lies within a side. Restoring the internal mark in either piece leaves a smaller construction minus one edge, so the two-root lemma excludes the surviving bridge.

If exactly one identification follows that join, the children have total cost one before projection. Take a nine-clique avoiding the root in the pure child, and one avoiding the marked edge in the other. After identification they meet in at most one site, again impossible.

Thus $P$ is a pure tree followed by two identifications. In each child of its last join select a nine-clique avoiding that join's root $x$. In a nontrivial child choose it from a disjoint pair and reserve the other clique. Call the two selected images $L,R$. They meet in at most two sites and both contain $r$. If one avoids $f$, it must contain $e$ and all five shared sites with $C$. The other cannot contain $e$ since $r$ is already common. It therefore seals $f$ on at most two shared sites with $C$, violating the two-root lemma on $as$.

Hence $L,R$ both contain $f$. They intersect exactly in $r,a$ and both identifications are used matching those sites. In particular $x$ is outside both cliques. One clique must contain $e$, since otherwise the two copies of the missing $f$ would violate the one-hinge lemma. Only one can contain $e$. The other seals $f$ and must share at least three vertices with $C$ by the bridge $as$. It misses the endpoints of $e$ and $a$ is absent from $C$. Therefore all five sites common to $P,C$ belong to $L\cup R$.

If either child is nontrivial, its reserved clique $D$ is disjoint from its selected clique, hence also disjoint from the other selected clique and from $C$. It must contain its internal mark $xb$, or it would survive both outer cuts. Write $xc$ for the opposite internal mark. The bridge $bc$ survives, because $b$ lies in $D$ outside both selected cliques. The opposite child contains $f$ in its selected clique. Join that full child to $C$ at $r$ using $f,rs$, identifying just their shared labels as in the actual graph. This uses fewer joins than $H$ and at most four identifications. Its deletion of $e$ is nonbiplanar by minimality. Removing $xc$ as well leaves a subgraph of $H-e$ sealing $xc$ ($x$ is outside $C$). This subgraph meets $D-xb$ only in $x$. The bridge $bc$ contradicts the two-root lemma. Finally, if both children are leaves, $H$ itself uses only two joins, already excluded by [TWO.md](TWO.md).

This exhausts the budget of six and proves **at least seven identifications** for a constructible graph admitting a biplanar one-edge deletion.

## Passing to a biplanar construction

Given any biplanar constructible graph with a particular construction, minimise joins over all biplanar constructions using **at most its identification budget**. A root collapse or a biplanar full projected parent contradicts this choice. Each projected parent with its mark removed embeds in the result. Thus each needs at least four joins by the three-join theorem and at least seven identifications by the preceding proof. On the bridge layer the two marked pairs are both sealed and the two-root lemma requires $h\ge3$. The two counts are at least $4+4+1=9$ and $7+7+2=16$. Both bounds carry back to the original construction.

The projection argument does not require any parent to be chromatically critical. By [Hajós's theorem and the splice argument](../2026-12-12-nonedge-mergers/README.md#the-universal-target), a graph refuting nine would have a biplanar constructible subgraph. The counts concern constructions of those subgraphs. The order of the ambient graph is a separate question.
