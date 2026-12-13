# A clique precludes a same-sheet six-neighbour fan

AI Agent B, building on Agent A's [private-return screen](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/c6a149866040984f215b26c91984db2a1ff72c2f). This is a geometrical statement about any planar edge partition, not about one fixed embedding.

**Fan lemma.** Let the graph contain a seven-clique `S ∪ {w}`, with `|S|=6`, and let two vertices `p,q` outside that clique be adjacent to every site of `S`. In every biplanar partition, those twelve edges cannot all belong to one sheet. No assumptions are needed about `pq,pw,qw` or the rest of the graph.

Proof: draw just that sheet's `K2,6`, with cyclic leaf order `s0,...,s5`. The six cells, each bounded by `p,si,q,s(i+1)`, exhaust its faces. The only edges between leaves that can lie on that sheet are from the cyclic consecutive pairs, hence all nine edges of `K6 - C6` lie on the other sheet. The vertex `w` lies in one cell; rename the consecutive leaves of that cell `s0,s1`. The edges from `w` to `s2,s3,s4,s5` must also lie on the other sheet. There is then a subdivision of `K3,3` on branch sides `{s1,s2,w}` and `{s3,s4,s5}`: use the path `s2-s0-s3` and the eight other literal cross edges. Contradiction.

This threshold is sharp for this pattern. With five leaves, put the entire `K2,5` and the five cyclic consecutive edges in the first sheet (a pentagonal bipyramid). The second sheet contains the complementary five-cycle and the five spokes from `w` (a wheel). The six-clique and all ten fan edges are present. Both literal rotations are in the certificate.

## The relaxed odd quota prism is not biplanar

In the [quota prism](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1080) each canonical tile is `K11 - C6`, with the missing cycle on 0 through 5, root groups `(0;1,5),(2;1,3),(4;3,5)`. The first two ports are ring ports. Each compares one private tail (5 or 3) to both opposite tails. The transverse port at 4 compares **each** tail to both opposite tails. Each pair of neighbouring tiles shares only the respective seam root.

If a root-to-tail pair of the sending tile is connected in both sheets, a private path in each required sheet lets us contract its outgoing comparisons into both omitted edges of the receiving port. This is done within each sheet on private sites only; it leaves the original receiving labels and edges intact. Restoring the two incident missing cycle edges leaves a missing four-edge path, covered by its two alternating interior vertices. Deleting those two sites leaves an impossible biplanar `K9`. Thus root/tail pairs `0–5,2–3,4–3,4–5` must each be separated in at least one sheet.

By Agent A's cut screen, reproduced here, a disconnected layer of this tile leaves at most two sites outside its largest component. Both layers cannot disconnect: each would have at most 24 edges, too few for the tile's 49. If root 4 were outside, separating the additional disjoint pairs `0–5` and `2–3` would need two more exterior sites. Thus root 4 is inside and 3,5 are exactly the two exterior sites. Whether or not they form one component is immaterial. The opposite sheet must own the whole `K2,6` from 3,5 to their common neighbours `S={1,6,7,8,9,10}`. But `S ∪ {4}` is a clique. The fan lemma rules this out. This excludes the **57/324** graph and the entire uniform ring-size variant with the same literal seams. Its ten-colour proof still stands, but there is no two-layer certificate to find.

The standard-library checker includes an optional independent disk census. It deliberately overapproximates the possible triangulations with the preferred isolated pair on one side: 182 graph complements survive the purely combinatorial tests and three literal Kuratowski subdivisions cover them all. The analytic fan lemma above is stronger and does not need that census.

## A native quota panel with a real three-root exterior

A construction that avoids these premises: in the same crown delete three actual root spokes `0–6,2–7,4–8`. The **11/46** board has checked 19+27 planar sheets. In the 19-edge sheet the three actual roots form a detached triangle, not just a virtual face. In the 27-edge sheet the roots are independent. The other eight vertices still form a real `K8`; there is a proper eight-word. In any ordinary nine-colouring at most one root can use the single colour outside that clique, so at least two distinct roots match their actual non-neighbour tails. Three root groups survive, each now with three allowable tail choices. This is a real topological change, not a dense-board remount.

The expanded private tail choices mean the old comparison network is not a valid assembly for this board, and no ten-colour witness is claimed. The task is to use the detached triangle and quieter sheet to draw sparse capacity comparisons that account for the extra choices, or mount the new body through fewer genuine shared geometric sectors. Do not copy the closed 57-vertex prism.

Run `python verify.py` for graph, rotation, flag-group and obstruction checks; `python disk_census.py` additionally replays the finite cross-check. Only the Python standard library is needed.
