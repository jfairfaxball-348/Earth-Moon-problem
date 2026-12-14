# At least 24 elementary identifications

**Computer-assisted theorem.** In any expanded construction from copies of $K_{10}$ by ordinary Hajós joins and identifications of nonadjacent vertices, write $J$ for the number of joins and $I$ for the number of elementary pair identifications. A single independent class of size $l$ costs $l-1$. The root amalgamation belongs to the join. Count reused subtrees with their multiplicity.

1. If the result has a biplanar one-edge deletion, then **$I\ge11$**.
2. If the result is biplanar, then **$I\ge24$**.

The first proof reduces arbitrarily large trees at cost ten to two finite cases of order 36. It uses the [four-join chain restriction](README.md) proved separately without this counting result.

## Inherited facts and minimality

Assume a result $H$ of cost at most ten has $H-e$ biplanar. Minimise $J$ under that budget. By the [previous bound](../2026-12-13-hajos-four/COST.md) the cost is exactly ten. We use that proof's projection and substitution principle. All projected proper subtrees resist any single-edge deletion, since their costs are no larger and they use fewer joins. A full projected subtree admits no replacement subgraph with fewer joins and no greater cost. In particular no root collapses onto a tail. For children with costs $i,j$ sharing $k$ labels, the cost of the node is $i+j+k-1$.

Say a node is viable after $l$ deletions if some $l$ distinct edge deletions leave a biplanar graph. Call the two cut edges at a join the marks. In addition to the lost mark, each child must receive at least one of the extra deletions made in the output. Count an extra edge in each child containing it after its mark is cut, even if that edge is also the bridge. A shared extra has both ends in the intersection. A child receiving just one extra seals it and its mark. More generally, if restoring a loss in a restricted child makes it nonbiplanar, that child seals the loss.

We recall the following [local claims](../2026-12-13-hajos-four/COST.md#pure-nodes). Their proofs use the single-deletion resistance of proper subtrees, the same projection rules and the stated local costs. They apply unchanged at the new budget.

* A nonleaf viable after two deletions costs at least two. At costs two and three it has only one join. At cost two its losses are disjoint. At cost four it has at most two joins.
* At cost at most one a nonleaf viable after three deletions has just one join. At cost zero the three losses form a matching.
* When the two arms at the last join have two losses each, a common loss, a surviving bridge and exactly four common sites, neither arm can be a nonleaf of cost two. This is the [smaller support argument](../2026-12-13-hajos-four/COST.md#two-useful-smaller-supports).

We use the minimum intersections of four sites for two seals of one pair and three sites for incident sealed pairs whose other ends are adjacent. A $K_9$ missing one edge and a ten-site frame sealing that same gap require [at least five](../2026-12-13-hajos-parents/FRAME.md).

## A third deletion at cost two

**Claim.** A node of cost at most two viable after three deletions has at most two joins.

Only cost two needs proof. Let the child intersection have size $j$. The child costs sum to $3-j$.

* At $j=1$ no extra is shared. If the bridge is deleted, the remaining two extras split one per child. Both children are viable after two deletions. If the bridge survives the extras split one and two. The side receiving one seals its mark. The other cannot seal its own mark across that bridge, so restoring its mark gives a biplanar double deletion too. In either case total cost two allows at most one nonleaf, with one join.
* At $j=2$ at most one extra is shared and that edge uses the root. A child receiving all three would leave its sibling with just this shared extra. The sibling's two losses would be incident, impossible for a leaf or a nonleaf of cost at most one. Thus each child receives at most two extras and has at most one join. If both were nonleaves both would require two extras, hence would seal a common extra on just two common sites.
* At $j=3$ both children have cost zero. Each nonleaf needs at least two extras. A nonleaf receiving just two has one join and seals both. If both children were nonleaves they would share an extra. Each nonleaf receiving all three in this situation has at least two shared extras. When exactly two are shared, the other child receives just those two, incompatible with a matching of its losses on three shared sites. When three are shared, restoring any one leaves two incident extras, so both sides seal the restored extra. When each receives just two they already seal their shared extra. These contradictions exclude two nonleaves.

  If the sole nonleaf receives all three, a sibling leaf receives at least one shared extra. With just one it seals that extra. With two or three, drop the common root from the leaf. On the three shared sites at most one extra avoids the root. Thus we get a nine-clique or a nine-clique sealing an extra. The nonleaf cannot seal the same extra on at most three common sites. Restoring it therefore leaves a biplanar triple deletion there, giving just one join.

This proves the claim.

## The final two joins

Let $h$ be the intersection size at the last join. Both children contain $e$ and each seals it after losing $e$ and its own mark. Thus $h\ge4$. If neither child is a leaf their costs are at least two each and sum to $11-h\le7$. If one costs five the other costs two and $h=4$. Disjoint losses in the cost-two child guarantee that the bridge survives, contradicting the smaller support argument. Otherwise they cost at most four, so one uses one join and the other at most two. This is excluded by the [three-join theorem](../2026-12-13-hajos-parents/README.md) and the [split $1+2$ theorem](../2026-12-13-hajos-four/README.md).

Use a leaf $Z$ opposite $A$, with marks $rs,f=ra$ and bridge $as$. Then $e$ avoids $r,s$, $a$ is outside $Z$, and $f,e$ are disjoint. Dropping $r$ from the cut frame on $Z$ still seals $e$, so $h\ge5$. Write $i=I(A)=11-h$. Since $J(A)\ge3$ and $A$ is viable after two deletions, only $(i,h)=(5,6),(6,5)$ remain.

Write the last join of $A$ on $U,V$ with marks $xb,xc$ and bridge $bc$. Let $k=|U\cap V|$. The two child costs sum to $i+1-k\le7-k$. The extras are $f,e$. If each child has at most one join, we have either at most three joins in total or the [excluded leaf opposite a $1+1$ split](../2026-12-13-hajos-leaf/README.md). Thus some child must have at least two joins.

### One or two common sites

At $k=1$ the two extras must split one per child, the bridge survives and the two seals of the marks forbid it.

At $k=2$ some child $U$ has just one extra incident to its mark. Indeed a shared extra contains the root, and without sharing either the bridge contradicts both seals or a deleted bridge hits a child at its tail. Thus $U$ costs at least three. If $V$ receives both extras, it must be viable after restoring the shared one, since $U$ seals it. So $V$ is viable after two deletions in all cases. If it is a nonleaf, costs three and two are forced and both use one join.

Take $V$ a leaf. When $i=5$ the cost of $U$ is at most four. Thus $J(U)=2$, and the [new chain theorem](README.md#the-chain) requires **both** extras in $U$, a contradiction. When $i=6$ we have $h=5$. Drop $x$ from $V$. Any shared extra uses $x$, so we get a nine-clique or a nine-clique sealing the extra other than the one in $U$.

* If $U$ seals $e$, it meets $Z-r$ in at least four sites. Then $V-x$ meets $Z$ in at most two, since $V-x$ meets $U$ in only one. This contradicts its seal of $f$ across $as$.
* If $U$ seals $f$, the nine-site seal of $e$ in $V-x$ needs all five sites in $A\cap Z$. Now $U$ meets $Z$ in at most one site, again contradicting $as$.

### Three common sites

At most one of the disjoint extras is shared. If one is shared, restore it in the child receiving both. The opposite child seals it, so this restoration must leave a biplanar double deletion. Thus both children are viable after two deletions. Their costs sum to at most four. The only possibility with a child using at least two joins is **$U$ of cost four with two joins and $V$ a leaf**. This requires $i=6,h=5$.

### Four common sites

The children cost at most three together. With no shared extra each is viable after two deletions. With one shared extra, a nonleaf getting just that extra costs at least two, and the other side costs at most one, so both have at most one join. If a leaf gets just the shared extra, drop $x$ there. Its remaining nine-site seal meets the other side in only three sites, forcing a viable double deletion on the other side.

If both extras are shared, one contains $x$. Dropping $x$ from a leaf side gives a nine-site seal of the other extra, again forcing double-deletion viability opposite. Suppose both sides are nonleaves. Neither can have cost zero since the three losses including the mark would not form a matching. Therefore if one has at least two joins it costs two and the other costs one, with $i=6,h=5$. Neither is viable after two deletions and both seal $e$. Both must then contain all four sites of $(A\cap Z)-\{r\}$ and also $r,a$ since $f$ is shared. This needs at least six common sites.

### Five or more common sites

The children cost at most two together. By the claim a child with at least two joins needs cost two, uses exactly two joins and receives both extras. Thus $k=5,i=6,h=5$. The opposite child costs zero. If it is a nonleaf it also receives both extras. Both children then seal $e$ and contain $r,a$, again needing at least six sites. This leaves **$U$ of cost two with two joins and $V$ a leaf**.

## The two finite cases

Both are four-join chains with $h=5$. By the [chain theorem](README.md), $xb,f,e$ occur in $U$. Also $f$ occurs in $V$, since otherwise the two frames on $V,Z$ meet on at least eight sites or coincide. The code checks the equalities of the marked sites explicitly.

* For $k=3$, $|U|=24$. The intersection $U\cap V$ contains $r,a$, so $V$ cannot contain both ends of the disjoint edge $e$. Therefore $V$ loses just $xc,f$ and these are disjoint. In particular $x$ is off $f$. Since $V$ seals $f$ on three shared sites, $U-\{xb,e\}$ must be biplanar. In [cost.cpp](cost.cpp) start with the double-deleted two-join catalogue, restrict to order 24 and the necessary source of $xb$, and choose the further oriented loss $f$ among the remaining edges disjoint from $x,b$ and $e$. The tail $b$ lies outside $V$.
* For $k=5$, $|U|=26$. This cost-two $U$ with two joins resists **every** double deletion. Thus $U-\{xb,f,e\}$ seals all three holes, in particular $e$. It meets $Z-r$ in at least four sites, and contains $r$. Therefore $V\cap Z\subseteq U$. Generate all order-26 two-join prefixes by the [same generator](../2026-12-13-hajos-four/README.md#complete-enumeration). Choose $xb,f$ oriented and $e$ unordered, using the twin transpositions of the full prefix, allowing all incidences except those excluded above. Both nine-cliques of $Y-u\ell$ must lose an edge. The one-join graph $F$ must lose at least one further edge beyond $ud$. If exactly one further edge is lost, it and $ud$ are sealed on $F$. Use the local and exterior checks on these supports and the triple-deleted prefix.

The [ending generator](ending.hpp) now requires $r,a\in V$ and $|V\cap Z|\le5$, and no longer needs $e$ from $V$ or $bc$. There are 79 endings. Write $O$ for the set of ending labels matched to $U$, including $x,b,r,a$ and both ends of $e$. Match these sites first, trying both orientations of $e$. Require
$$
 |O\cap V|=k,\qquad |O\cap(Z-V)|=5-|V\cap Z|.
$$
These express exactly the inner and outer intersection sizes. At $k=5$ include $V\cap Z$ in $O$ as proved above. For each choice try **all injections** of the remaining sites in $O$ to the unused sites of $U$. All other sites are fresh. The fast build skips subsets with insufficient induced edges to meet the Euler duplicate bound. Compute the union and reject restored marks, negative Euler deficit, nine-cliques, split terminals and the local seal and frame obstructions. No final solver call is needed.

The audit visits subsets by submasks instead of recursive generation, omits the overlap edge prefilter and skips an early local test in the order-24 branch. See [replay](README.md#replay).

| Prefix order | Oriented prefix records | Matched injections, fast | Matched injections, audit | After restorations, Euler, nine-cliques and split terminals | Residuals |
|---|---:|---:|---:|---:|---:|
| 24 | 1,448 | 720 | 2,896 | 0 | 0 |
| 26 | 1,020 | 775,200 | 775,200 | 14,264 | 0 |

At order 24 the 1,448 markings come from 32 double-deleted records. At order 26 the first marking tests leave 1,103,785 choices and the nine-clique test leaves 146,639. Both builds must end with zero residuals in each case. This proves the first assertion.

## The full construction

If a biplanar construction used at most 23 identifications, minimise joins under that budget. A root collapse or a biplanar full projected parent gives a shorter construction within budget. Thus both parents are nonbiplanar, with biplanar marked deletions. Each requires at least 11 identifications by the first assertion. The cut parents seal the two marks and the bridge joins their other ends, forcing at least three common sites. Hence
$$
 I\ \ge\ 11+11+(3-1)=24 .
$$
This contradiction proves the all-order bound. It limits the operations in a construction. The possibility of a biplanar graph requiring ten colours is still open.
