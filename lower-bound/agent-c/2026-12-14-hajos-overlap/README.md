# Four Hajós joins resist every single-edge deletion

**Computer-assisted theorem, 14 December 2026.** Start from copies of $K_{10}$. Allow ordinary binary Hajós joins and identifications of nonadjacent vertices in any order, suppressing duplicate edges. Count binary joins in the expanded tree, so a reused subtree is charged for each copy. If a graph $H$ has such a construction with **at most four joins**, then **$H-e$ is nonbiplanar for every edge $e$**.

Consequently any biplanar 10-constructible graph requires **at least eleven joins**, hence at least twelve leaf copies of $K_{10}$. There is no upper bound here on how many joins a counterexample might need. The Earth–Moon interval remains **9 to 12**.

The new step closes all 14 ordered overlap pairs left by [the order-27 theorem](../2026-12-14-hajos-last-two/README.md). It uses two traversals, an orbit count against labelled triples, and explicit checks of all residual types. [Coverage and replay](CHECKS.md) gives the proof details. The [arbitrary-order result](TRANSFER.md) explains when the last clique joins can be replaced by fewer joins. The same clique can occur repeatedly in the search. Repetition by itself does not justify deleting a join.

## Why eleven follows

Take a biplanar construction using as few joins as possible among all biplanar constructions, if any exist. A graph on one leaf is $K_{10}$ and contains the nonbiplanar $K_9$. At the last join keep the full child graphs before cutting the two marks $xa,xb$. Apply the final identifications to their labels. The bridge $ab$ rules out $a=b$. If $x=a$ or $x=b$, the bridge restores the entire opposite child on its projected labels. That child projects properly since all its edges except the mark survived and the restored mark has distinct endpoints. This gives a shorter biplanar construction.

Otherwise both projections are proper. Identify equal labels inside each full child by legal independent-fibre identifications. This uses exactly the child's original number of joins. Each such full graph with its mark removed is a subgraph of the final biplanar graph, even if an edge has several sources. The theorem forces at least five joins in **each** child. The last join adds one, giving $5+5+1=11$. This argument neither requires critical parents nor identifies the two planar embeddings.

The [elementary Hajós reduction](../2026-12-14-hajos-chain/README.md#why-use-projected-parents) gives a constructible subgraph in any graph needing ten or more colours. Therefore a biplanar counterexample to nine would contain a subgraph requiring at least eleven joins in **every** construction. Also, no graph with a construction through ten joins maps homomorphically to a biplanar graph. Such a map would give a biplanar image by a further sequence of legal identifications. For up to four joins the same argument works even for targets made biplanar by deleting one edge, since the full image itself is constructible.

The earlier [identification bounds](../2026-12-14-hajos-35/README.md) continue to apply. A construction with a biplanar edge deletion needs at least 12 elementary pair identifications. A biplanar construction needs at least 26, rising to 27 one edge short of Euler and 28 at equality.

## Where the proof uses the overlap

By [resistance through three joins](../2026-12-13-hajos-parents/README.md), the [one-plus-two case](../2026-12-13-hajos-four/README.md), the [other nonchain case](../2026-12-13-hajos-leaf/README.md), the [two-mark result](../2026-12-14-hajos-chain/README.md) and the [last two cliques calculation](../2026-12-14-hajos-last-two/CHECKS.md), it suffices to consider a chain on the final labels
$$
\begin{aligned}
U&=(F_t-ud)\cup(Y-u\ell)\cup\{d\ell\},\\
A&=(U-xb)\cup(V-xc)\cup\{bc\},\\
H&=(A-f)\cup(Z-rs)\cup\{as\},\qquad f=ra,\quad G=H-e.
\end{aligned}
$$
Here $F_t$ is a projected one-join graph, and $Y,V,Z$ are ten-cliques. Use letters for their site sets as well. The three losses $xb,f,e$ occur in $U$. Put $n=|U|$, $N=|H|$, $k=|U\cap V|$, $h=|A\cap Z|$. Then
$$
N\le27,\quad n=N-20+k+h\le26,\quad 6\le k,h\le10,\quad
k+h\ge16,\quad\max(k,h)\ge9 .
$$

**Ten old sites.** A cut clique adds only the missing pairs on its sites other than its mark, and possibly the bridge. Every other old nonedge on those sites must be filled, except for subsequent losses. Consequently a previously sealed gap on a surviving support cannot be included unless it stays missing. In particular the last clique $Z$ must have precisely the two gaps $rs,e$ in $G$. At overlap ten both are old pairs. The missing mark $rs$ must already be absent from $A$. Filling any other missing pair of $A[Z]$ uses one unit of Euler slack. The edge $as$ costs another unit unless already present. The same accounting works on $V$ before removing $f,e$.

**Nine old sites.** For $Z$, the new site cannot be $r$ or an end of $e$. If it is $s$, the nine old sites induce $K_9-e$ in $G$ and the new neighbours are the eight sites other than $r,s$ in $Z$, together with $a$. If the new site is ordinary, its neighbours are all nine old sites, which induce $K_9-\{rs,e\}$. These are exact neighbourhoods in $G$. For $V$ the new site is likewise either $c$ or ordinary. In $A-\{f,e\}$ its neighbours are the eight sites other than $x,c$ together with $b$, or all nine old sites, respectively. Indeed $b,x$ and the ends of $f,e$ are old, so a fresh $c$ precludes $bc=e$. On the old nine sites remove precisely those of $xc,f,e$ present there from the clique. In $G$ a new site of $V$ may also acquire neighbours from $Z-rs$ and $as$.

On deletion of a fresh vertex from a proposed split, all its neighbours on each layer must be incident with a single face of that layer. Conversely the two such faces can carry the two stars independently. Nine distinct neighbours require at least nine distinct sites in the union of the two facial boundaries. At deficit zero the two degrees of a degree-nine site must be $3+6$ or $4+5$ up to exchange, and each link is a cycle in its layer. At deficit one the additional possibility is $2+7$, with degree two only on the deficient layer. A site incident with the unique quadrilateral can have a path in place of the cyclic sequence of triangular faces. The proof uses necessary face incidences, with separate connectivity checks where needed. A restriction to any particular embedding would not suffice.

**Common gaps.** If $f$ is absent from $V$, both final frames have gap $e$. They are identical or share eight or nine sites, with a very specific induced union by the [frame-star theorem](../2026-12-13-hajos-four/STARS.md). There is a different possibility when $f$ occurs in $V$ too. The last join deletes both contributions. The two traversals retain this possibility, coincident marks, and deletion of the bridge $bc=e$.

The high overlap makes the remaining domain small enough to prove the result. The two traversals agree on 3,668 residual records by order, ordered overlaps, isomorphism type and multiplicity. There are **429 types**. The old sample accounts for 83 of them. Among the other 346, 71 have direct structural exclusions and 275 have checked refutations, including six cases requiring both choices of a tip. No residual remains UNKNOWN.

## Frontier

The first open parent has five joins. The splits at its last join, counting joins inside each child, are $0+4$, $1+3$ and $2+2$. Both projected children of a minimum example must lose the same extra edge and seal it as well as their marks, by the argument of [the earlier reduction](../2026-12-13-hajos-parents/TWO.md#reduction-at-a-join). A leaf on the last join forces a frame. The new [lifting inequality](TRANSFER.md) restricts a whole sequence of such joins when their cut cliques survive. It gives no general reduction when later marks break the earlier cliques, or when both children are nonleaves. A biplanar edge deletion, if one exists at greater depth, would still require a further argument to produce a biplanar ten-chromatic graph.
