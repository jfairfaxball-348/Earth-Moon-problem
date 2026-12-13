# Bounds independent of the order

Write $J(G)$ and $I(G)$ here for the binary join and elementary nonedge identification counts in a **specified expanded construction**. The two children at a join are disjoint copies before root amalgamation. Repeated use of a subconstruction is charged separately. Duplicated edges on projection count once.

**Theorem.** If $G$ is biplanar and 10-constructible then every such construction has

$$
J(G)\ge 9,\qquad I(G)\ge 14.
$$

The first inequality uses the [three-join exclusion](README.md). The second is independent of the enumeration and uses only the [one-join theorem](../2026-12-12-nonedge-mergers/ONE_JOIN.md), clique arguments and planar gluing.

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

## Passing to a biplanar construction

Given any biplanar constructible graph with a particular construction, minimise joins over all biplanar constructions using **at most its identification budget**. A root collapse or a biplanar full projected parent contradicts this choice. Each projected parent with its mark removed embeds in the result. Thus each needs at least four joins by the three-join theorem and at least six identifications by the preceding proof. On the bridge layer the two marked pairs are both sealed and the two-root lemma requires $h\ge3$. The two counts are at least $4+4+1=9$ and $6+6+2=14$. Both bounds carry back to the original construction.

The projection argument does not require any parent to be chromatically critical. By [Hajós's theorem and the splice argument](../2026-12-12-nonedge-mergers/README.md#the-universal-target), a graph refuting nine would have a biplanar constructible subgraph. These bounds apply to constructions of such subgraphs, not directly to the order of the ambient graph.
