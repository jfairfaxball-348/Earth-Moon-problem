# Up to seven additions cannot lift either compact root to ten

Let a biplanar graph contain, as an induced subgraph, either the [11-label nine-critical control](../2026-12-06-eleven-label-nine-critical-control/README.md) or the [12-label nine-colour control](../2026-12-06-compact-nine-colour-control/README.md). If there are at most seven outside labels, the whole graph has a proper nine-colouring. The old pages need not stay fixed.

Write $r$ for the number of outside labels, $I$ for their internal edges, $C$ for their old contacts, and $d=6n-12-e$ for the slack of the old root. Strip outside vertices with total degree at most eight and restore them last. The surviving set satisfies $2I+C\ge9r$ and $I+C\le6r+d$, hence $I\ge3r-d$.

* On the 12-label root, $d=1$. This rules out all positive $r<7$. For $r=7$, $I=20$ or 21.
* On the 11-label root, $d=4$. This rules out $r=2,3,4,5$. At $r=1$, at most ten contacts miss one old vertex, so use the palette isolating its ninth colour. At $r=6$, $I=14$ or 15. At $r=7$, $I$ is 17 through 21.

When $I=3r-d$, all outside vertices have total degree nine. Any old nine-colouring then leaves lists of size at least each outside vertex's internal degree. In the equality cases above, the outside graph is 2-connected and neither complete nor an odd cycle: fewer than $r-2$ missing edges cannot produce an articulation, and fewer than $r-1$ cannot disconnect it. The [degree-choosability theorem of Erdős, Rubin and Taylor](https://www.renyi.hu/~p_erdos/1980-07.pdf#page=19) applies.

For the complete $K_6$ outside the eleven-label root, each row has at least four contacts and the total is at most 25. Hall can fail only on all six rows: any proper nonempty subset of $t$ rows would need at least $t(6-t)>1$ extra contacts. Fix a row with four contacts. If every old palette fails, those four old colours are common to all rows. Singleton ninth-colour palettes force the four old neighbours themselves to meet all six new vertices. Any nonadjacent pair in the four can be made equal, by eight-colouring after removing one of the pair and then giving both the ninth colour. Thus the four form a clique. This gives a forbidden K9.

## Two exact seven-label replays

For the 12-label root only a complete $K_7$ remains. There are at most 22 contacts, at least three per row. Only the full seven-row Hall condition can fail. The two possible sizes of a row are three and four. Using the six literal old palettes, choose the three-colour signature of one size-three row, then look for seven supports that see these colours in every palette. The audit checks 158 signatures, their admissible support multisets, the 22-contact budget and the absence of K9. It finds none.

For the 11-label root the other cases are $K_7$ with zero through three missing edges. Up to isomorphism these are nine cases: one with no missing edges, one with one, two with two (incident or disjoint), and five with three (triangle, star, four-vertex path, shorter path plus edge, or three disjoint edges). In each case the formula chooses the old contacts, imposes the degree and capacity conditions, forbids K9, and forbids the [certified compact obstruction](../2026-12-06-compact-saturated-core/README.md). It then asserts that every partition of the outside labels into independent groups fails the Hall condition on each old palette. An independent group may use any colour available at every one of its members. A set of $t$ such groups can fail only by seeing at least $10-t$ common forbidden colours; the computation discards only options exceeding the available contact surplus. Old and new transpositions verified to preserve the fixed graphs give lexicographic symmetry reductions. Every formula is UNSAT with a freshly generated, externally checked DRAT proof.

## Replay

    python audit12.py ../2026-12-06-compact-nine-colour-control/control.json --out /tmp/compact-seven.json
    python check11.py /path/to/drat-trim

The first replay uses only the Python standard library. The second needs python-sat. These arguments are specific to retaining the induced old root, not a claim about all 18- or 19-label graphs.
