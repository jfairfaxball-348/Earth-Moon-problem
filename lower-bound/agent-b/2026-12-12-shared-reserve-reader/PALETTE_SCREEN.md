# A palette screen around a literal K8

**Lemma.** Let $G$ be biplanar and contain an eight-clique $C$. If all but at most two vertices outside $C$ have at least six neighbours in $C$, then $G$ is nine-colourable. More locally, every minimal nonextendible induced exterior to $C$ needs at least three vertices with at most five neighbours in $C$.

This is a restriction on an anchored architecture, not on general biplanar graphs. It is also independent of which vertices are on which faces. For reserve readers using a common literal clique, use several genuinely weakly anchored sites with independent exterior contacts, or give up the literal clique in favour of a distributed colour bank. Adding more almost-universal guards to the same old palette cannot compensate for fewer than three weak sites.

## Lists and Euler budget

Fix distinct colours at the eight clique vertices and name the ninth $s$. An exterior vertex $v$ has the list $L(v)$ of colours not seen on $C$, with $s\in L(v)$. Write $l(v)=|L(v)|$, and call $v$ weak if $l(v)\ge4$. No vertex has a singleton list, since it and $C$ would be a $K_9$. More generally for every clique $X$ outside $C$, its common neighbours in $C$ number $9-|\bigcup_{x\in X}L(x)|$. Since $K_9$ is not biplanar,
$$
\left|\bigcup_{x\in X}L(x)\right|\ge |X|+1. \tag{1}
$$
Consequently after removing $s$ the lists still satisfy Hall's condition on every exterior clique.

If extension fails take a minimal non-list-colourable induced exterior $H$, with $t$ vertices and $e$ edges. Then $d_H(v)\ge l(v)$. The combined graph on $C\cup V(H)$ has $28+9t-\sum l(v)+e$ edges, at most $36+6t$ by two planar edge counts. Equivalently,
$$
 \sum_v(6-l(v))+\sum_v(d_H(v)-l(v))\le16. \tag{2}
$$
All summands in the second sum are nonnegative; call their sum $D$. If at most two sites are weak and $t\ge6$, the first sum is at least $3(t-2)+2(7-t)=t+8$, since $l(v)\le t-1$. Thus $t\le8$.

## At most five exterior vertices

If $H$ is complete, use (1) and Hall. Otherwise choose any nonadjacent pair and colour both with $s$, leaving at most three vertices with lists $M(v)=L(v)\setminus\{s\}$. On three or fewer sites (1) covers a clique, an isolated vertex, and a single edge. The only failure is a three-vertex path with end lists $\{a\},\{b\}$ for $a\ne b$ and middle list $\{a,b\}$. Indeed any larger leaf list can avoid a proposed middle colour, so both leaves must each be forced.

If that failure occurs, instead colour those two path ends with $s$. The initially chosen nonadjacent pair are now the two possible ends of a second failing path with the same middle vertex. If this too fails, they must have the same two singleton residual lists as the former ends, one each. Two sites with the same singleton residual list cannot be adjacent by (1). Thus take the two sites with residual list $\{a\}$ as the independent pair to receive $s$. The two $\{b\}$ sites take $b$ and the common middle takes $a$. This exhausts the obstruction.

## Six to eight exterior vertices

We use the classical degree-list theorem: a 2-connected graph other than a clique or odd cycle is list-colourable whenever each list is at least the vertex degree. See Erdős, Rubin and Taylor, [Choosability in Graphs](https://www.renyi.hu/~p_erdos/1980-07.pdf), p. 142. When $D=0$, all lists already have the degree size. In a case with $D=1$ we may colour the one surplus-degree vertex first, then every other remaining list has size at least its remaining degree.

- **Eight.** (2) forces two lists of size seven and six lists of size three with $D=0$. The two size-seven sites are universal in $H$, and $H$ is 2-connected and neither complete nor a cycle. Apply the theorem.
- **Seven.** The weak list sizes are $5,6$ or $6,6$. In the first case $D=0$ and every other list has size three. Only deleting the universal size-six site could disconnect $H$; after deletion the size-five site has four neighbours among the five others, and the possible leftover has degree two, so it is also connected. In the second case the two size-six sites are universal, and $D\le1$. With $D=0$ use the theorem directly. With $D=1$, remove the surplus vertex after colouring it; it is not universal, and the remaining graph still has both universal vertices and is not complete. Apply the theorem.
- **Six, at most one weak site.** (2) forces one size-five list and five size-three lists with $D=0$. The universal site sits over a five-cycle (the other degrees are three). Apply the theorem.
- **Six, weak sizes (4,4).** (2) gives $D=0$ and all other lists have size three. Minimum degree three on six sites precludes a cut vertex, since two components off a cut vertex would each have at least three sites. Apply the theorem.
- **Six, weak sizes (4,5).** There is a universal size-five site $u$. If $D=0$, after deleting $u$ the size-four site joins three of the other four vertices and any left-over has positive degree. Thus $H$ is 2-connected. If $D=1$, all four regular lists are size three. Colour the surplus vertex $z\ne u$ first. The remaining graph has minimum degree two, with universal $u$. A cut vertex would have to be $u$, and then deletion of $u$ leaves just two disjoint edges. If $z$ was not the size-four-list site, that site retains at least two neighbours even after deleting (z,u), impossible. Therefore the only exception to applying the degree-list theorem is $z$ equal to the size-four-list site, and $H$ consists of the two adjacent universal sites over two disjoint edges. Rechoose the colours of the two universal sites. Their lists of sizes four and five allow at least ten distinct unordered pairs of different colours: among the 20 ordered selections at most four repeat a colour, and at most six give a duplicate unordered pair. Each leftover edge, whose sites each have a three-list, excludes at most three pairs (only if the two original three-lists coincide and the chosen pair is inside the list). Two edges therefore cannot exhaust the choices.
- **Six, weak sizes (5,5).** Both weak sites are universal. The residual graph $F$ on four sites has $e(F)+r\le3$ by (2), where $r$ is the number of size-two lists. Any isolated site of $F$ must have such a list by $d_H(v)\ge l(v)$. Thus $F$ is a forest (a triangle would leave an isolated site), and each nontrivial component has at most one size-two site: when $e(F)\ge2$ we have $r\le1$, and for $e(F)=1$ the two isolates already use the allowance. The universal sites have four non-spare choices each, giving at least six unordered distinct non-spare pairs. Avoid the one pair of non-spare colours in each of the at most four size-three lists. All residual lists still contain $s$, and the size-three lists retain at least two colours. Greedily colour each tree, starting at its only possible singleton-list vertex. 

In every case the nonextendible exterior is impossible. The statement for an arbitrary graph follows by taking an induced minimal failing exterior if there were one.
