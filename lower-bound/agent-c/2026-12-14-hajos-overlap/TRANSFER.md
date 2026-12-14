# How much can a surviving clique change?

These statements hold at arbitrary order. They use the [classification of frames](../2026-12-13-hajos-four/STARS.md). No conclusion about preservation of planarity under a general identification is needed.

## Almost complete sets after one edge is added

Let $G$ be biplanar and $H=G+e$ for one nonedge $e$. Let $D$ consist of the pairs $rs$ for which some ten-site set induces $K_{10}-rs$ in $H$. Each such set forces $r,s$ to have equal colours in every proper nine-colouring of $H$, if one exists.

The added edge must lie in each such set, since $K_{10}-rs$ contains $K_9$. It misses both $r,s$ as otherwise a nine-clique would remain in $G$. Thus all the sets are frames in $G$ with common gap $e$. The frame theorem gives the following.

1. $D$ is a matching of size at most three, with exactly one ten-set per pair. Their union uses at most twelve sites.
2. Between any two distinct pairs of $D$ exactly three of the four cross-edges are present. This follows directly from the eleven-site path of missing edges, or from the twelve-site list. In the latter the three pairs are $28, 3\,10, 9\,11$ and the other three missing cross-edges are $8\,10,8\,11,9\,10$.

There is also a bound on exterior contacts. In any biplanar graph an exterior vertex $v$ sees at most eight sites of a frame $B$. If it sees nine, replace its missed vertex by $v$. Omitting a gap tip leaves a nine-clique after this replacement, and omitting an ordinary vertex gives a second frame with identical gaps. Ten neighbours include the same obstructions.

If $v$ sees eight sites and misses a tip $r$ of $rs$, its other miss must be ordinary. Missing tips of different gaps leaves eight mutually adjacent neighbours. Missing both ends of the same gap gives, on replacing $r$ by $v$, two frames on the opposite gap with incident remaining gaps. Both are impossible. Thus the other miss is some ordinary $p$ and replacing $r$ gives the frame with new gap $vp$ on the opposite gap. **At most one such $v$ can miss a specified tip $r$.** In the eleven-site case there is only one additional site. In the twelve-site case the original frame must be one of the three frames on the centre gap. For the frames with other gaps $28,3\,10,9\,11$, respectively, the possible eight-neighbour exterior sites and their missed tips are $(11,8)$, $(9,10)$, and $(8,11),(10,9)$, by the displayed list. Any such $v$ must occur in this component.

In particular at a final leaf join using $ra,rs$ and $as$, the old tail $a$ misses $r$ and sees $s$. It can have at most seven further neighbours in the frame. Equality forces the second frame above. With two surviving final cliques there is very little freedom for either of their exterior tails to have eight contacts.

## Lifting through the forced pairs

For a graph $X$ let $j(X)$ be the fewest joins constructing **a subgraph** of $X$, or infinity if none exists. Let $C\subseteq D$. Write $\pi$ for the identification of each pair of $C$, leaving singleton sites alone. Use $H/C$ for the simple quotient.

**Lifting inequality.** Take any graph $P$ given by a construction with $q$ joins, labelled on sites of $H$, with no edge internal to a fibre. Suppose $\pi(P)$ is a subgraph of $H/C$. Change the labels of the vertices of $P$ arbitrarily within their own fibres, with map $\phi$. This includes both interchanges and collapses. Then
$$
j(H)\ \le\ q+\min_\phi |E(\phi(P))\setminus E(H)|.
$$

Indeed the image under each map is constructible with the same join count, since no adjacent pair collapses. For an edge $ra$ of the image missing from $H$, some endpoint must lie in a two-site fibre, say $rs$. If the other endpoint is a singleton, $sa$ is present by the quotient hypothesis. If it lies in another pair, $sa$ is present by the three-cross-edge rule. Join on $ra$ to a new copy of the ten-clique marked $rs$, putting back the prescribed labels by identifications. The three distinguished sites are distinct, and each side injects separately. The added bridge $sa$ and the entire cut clique lie in $H$. This removes one missing edge without adding any absent edges. Iterate. No assertion that $G/C$ is biplanar enters this proof.

In particular, if a constructible graph in $H/C$ needs $q$ joins in its displayed construction, choose one representative in each fibre to lift all its vertices. Every choice must leave at least $5-q$ missing edges, by the [four-join theorem](README.md). This is useful even if a labelled copy of the original prefix is unavailable.

## A necessary balance at a minimum example

Suppose $H$ itself has a construction using $j(H)$ joins. Consider the last $m$ joins in a row with leaf siblings, where **all edges of each cut leaf are still in $H$**. The $m$ steps may use the same ten-set repeatedly. Assume the full projections and absence of restored marks, as guaranteed in a minimum example by [substitution](../2026-12-13-hajos-leaf/README.md#projection-and-missing-marks). Let $P$ be the full projected graph just before these steps and $C$ the set of distinct leaf marks among them. Thus $C\subseteq D$.

An edge within one of these fibres could never be removed in the sequence. The deleting join would have to use a leaf mark sharing its root with that edge, hence the very same pair because $C$ is a matching. That would identify the two bridge tails. So $P$ has no such edge. Under $\pi$, each removed edge has the same image as its replacement bridge. Hence $\pi(P)\subseteq H/C$.

Every missing edge of $P$ must have been removed by some step. Using the identity in the lifting inequality gives
$$
m\ \le\ \min_\phi |E(\phi(P))\setminus E(H)|
\ \le\ |E(P)\setminus E(H)|\ \le\ m .
$$
Thus **all $m$ cuts spend distinct original edges of $P$**. A later cut cannot spend a newly created edge in place of one of them. Moreover no relabelling within these pairs can reduce the number of missing edges.

For $rs\in C$ let $m_{rs}$ count its uses, and $b_{rs}$ count all edges of $P$ absent from $H$ incident with either tip. Collapsing this pair to $r$ can leave at most $|N_H(s)\setminus N_H(r)|$ such missing edges, since any new missing $rv$ is supplied by $sv$ in $H$. For an outside singleton this follows from projection, and for a tip in another pair it follows from the three-cross-edge rule. Edges away from the pair are unchanged. Repeat with $s$. Therefore
$$
m_{rs}\le b_{rs}\le\min\{|N_H(r)\setminus N_H(s)|,\ |N_H(s)\setminus N_H(r)|\}.
$$
Both tips already have eight common neighbours in their ten-set. In particular both have degree at least $8+m_{rs}$, also in $G$ because $e$ misses the tips. A fresh tip introduced during this sequence does not occur in $P$, so every use of its pair must put the root at the other tip. A repeated leaf can move two or more old edges only when the final graph has at least that many exclusive neighbours on **each** side. This restriction can be applied without any criticality hypothesis.

## Finite test and limitation

[transfer.py](transfer.py) reconstructs the 3,668 [residual rows](residuals.txt) and checks the longest such suffix among the last three joins. It also tries additional frame pairs on $e$ when the prefix has no internal edge there. For each resulting image the script checks a literal one-join repair for every missing edge, so the test does not assume the residuals are biplanar.

| Length tested | Rows | Fewer joins suffice |
| ---: | ---: | ---: |
| 1 | 610 | 4 |
| 2 | 854 | 68 |
| 3 | 2,204 | 234 |
| Total | 3,668 | 306 |

Run with Python and NetworkX as in [the replay](CHECKS.md#replay), using `python3 transfer.py`. All rows were separately excluded by the main proof. This experiment diagnoses the scope of the inequality. It leaves most rows for geometry, and it does not justify applying the balance condition across a step whose cut leaf loses another edge later. In particular a leaf supplying a later mark jointly with an older child can break this induction.
