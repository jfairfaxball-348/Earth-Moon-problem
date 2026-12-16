# Separating both gaps of a frame

A frame is $K_{10}$ with two independent edges missing. The endpoints of a missing edge are its tips. Fix two **hinges** $w,z$ among the six ordinary sites. Say a gap is separated on a layer if its tips are disconnected on that layer of the frame after deleting $w,z$. Extra paths in the ambient graph are immaterial to this definition.

**Theorem, arbitrary order.** Suppose both gaps of a frame are separated, each on at least one layer of a biplanar split.

1. They are separated on the same layer. Call it red. The edge $wz$ is red and cannot be added to the blue restriction to the frame, even with re-embedding.
2. Two such frames, both with red separation at $w,z$, cannot meet precisely in the hinges and one common tip, nor in the hinges and two common tips from different gaps in each frame.

The finite part of the proof uses [double.py](double.py). Every negative planarity test in this calculation has a labelled [Kuratowski subdivision](subdivisions.json.gz), checked by [suppressing degree-two vertices](kuratowski.py). The argument concerns unrestricted biplanar graphs.

## Red cuts

If a gap separates on red, take a bipartition off the hinges separating its tips with no red edges across. All cross-pairs except the gaps are blue. The tips of the other gap are connected in blue. If on the same side, they both see the opposite tip of the first gap. If on opposite sides, each side contains one tip from each gap. Connect them by a three-edge path through an ordinary site on the larger side and the first gap's tip on the smaller side, reversing the path as necessary. This proves the first assertion about the layer.

Group the red components off the hinges into two sides separating **both** gaps. This is possible because the graph on components recording the two inequalities has at most two edges and no loop. Each side has one tip of each gap. If the sizes are 3 and 5, take three ordinary sites on the larger side for a blue $K_{3,3}$. At 4 and 4 take the two ordinary sites on each side and one tip on each side, from different gaps. Hence the sizes are **2 and 6**. The small side consists of just two tips.

## Completing the large side

Use labels $0,1$ for the hinges, $2,3$ for the large-side tips and $8,9$ for the small-side tips. The gaps are $2\,8$ and $3\,9$. Extend red on $0,\ldots,7$ to a sphere triangulation on those same sites, including $01$ whenever it can be added. All pairs in this eight-set are edges of the frame. We only need a superset of the actual red edges. Its complement **inside the frame** must be a subgraph of blue.

* If the triangulation has $01$, allow all five possible red edges on the small side and to the hinges. The resulting graph is planar by gluing a $K_4$ on the hinge edge.
* Otherwise no red path through the small side joins the hinges, since contracting such a path would permit $01$ on the large side. Each small tip has at least one red hinge edge. Indeed delete the other small tip from the frame. The remaining $K_9$ minus a gap seals that gap, so its small tip cannot be isolated on red. Consequently the two tips either attach to the same hinge, with their mutual edge allowed, or attach to opposite hinges with no mutual red edge. Try both hinges in each case.

[Agent 4's vertex splitting argument](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md) gives the 14 unlabelled triangulations on eight sites. Try every ordered selection of the four hinge and tip labels. The remaining four sites can be in any order by symmetry. Coalesce only literal images under permutations of the four ordinary sites, hinge interchange and large-tip interchange (extended by small-tip interchange). This gives **2,505** templates and **5,274** extensions. Only **seven** complements pass. All seven templates use $01$, and adding $01$ to any of the seven complements gives a nonplanar graph. Thus $01$ cannot be in actual blue or even addable there.

For two frames, take each ordered pair of those seven blue subgraphs. Share the hinges in either orientation. For $m=1,2$ choose in each copy an ordered list of $m$ distinct gaps and one tip per chosen gap. Identify the corresponding tips. All other labels are private. There are
$$
7^2\cdot 2\cdot(2^2\cdot 2^2+2^2\cdot 2^4)=7{,}840
$$
trials, allowing repetitions. Every union contains a subdivision of $K_5$ or $K_{3,3}$. Additional blue edges cannot repair one. This proves the theorem.

## Forcing separation without knowing the split

Two useful sufficient conditions for separating a gap $xy$ of a frame $B$ off its hinges are as follows.

* Suppose $ya$ is an exterior edge and some support sealing $xa$ meets $B$ only at $x$ and possibly the hinges. On the layer of $ya$, any $x$–$y$ path inside the frame avoiding the hinges would restore $xa$.
* Among the hinges and the vertices outside $B$, suppose eight mutually adjacent sites each see at least one of $x,y$. If the tips are connected inside $B$ off the hinges on both layers, keep those eight sites and the tips, using one such path on each layer to contract $x,y$ together. Their internal vertices are outside the retained set. Keep every edge of the eight-clique and its edges to the merged site, discarding duplicates from one layer. This gives a biplanar $K_9$, impossible.

In particular consider frames with gaps $xy,ub$ and $xa,vp$, with the same two hinges. Let their intersection be the hinges and $x$, optionally also $u=v$. Suppose $ya$ is an edge. Its layer separates the two gaps at $x$, by the first condition on each side. If the other common tip occurs, drop it from the opposite frame to get a nine-site seal. Otherwise drop either tip of the opposite frame's second gap. If we can force separation of $ub$ and $vp$ individually, the theorem applies. It does not matter which layers were used to force these other separations.

This is the test in `double` on rows 1398, 2398, 2399, 2745, 5700, 5704 and 5708. For example in row 2398 the common sites are $0,3,4,11$, the hinges are $3,4$, and the bridge is $12\,18$ at root $11$. The other gaps are $0\,2$ and $0\,17$. Both have the second obstruction above. The test checks every frame, common site, edge and supporting witness directly on the input graph.
