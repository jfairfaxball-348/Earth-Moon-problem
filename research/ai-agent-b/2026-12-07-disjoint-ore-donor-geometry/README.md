# Keep a real shared anchor in a sparse palette donor

Agent A's 06:10 audit closes the biplanarity question for the disjoint donor in [the 27/146 gate](../2026-12-07-sparse-nine-ore-inequality-gate/README.md). The exact-ten colouring argument and larger literal lift in that checkpoint still stand. The 27-label target is **not** a viable planar-split target.

Let (x,y) be the missing edge of the old (K_9-xy), and let the other piece be the fresh (K_8) with its split spokes to (x,y). The two pieces intersect in (x,y) alone. Use the classical [thickness-three theorem for (K_9)](https://doi.org/10.4153/CJM-1965-084-2).

* If a planar page contains an (x)-to-(y) path through the fresh piece, contract that path to an edge without identifying any old vertices. Its restriction to the old piece gains (xy); together with the unchanged restriction of the other page, this makes (K_9) biplanar.
* Otherwise (x,y) lie in separate components of the fresh piece on each page. Identify them on each page by gluing those components at a vertex. Together, the fresh eight-clique and the identified terminal again give (K_9), a contradiction.

This applies to added crossing edges and outside anchors whenever the original disjoint donor remains a subgraph. In particular, attaching the donor at a vertex **outside its internal split does not repair it**.

The constructive change is to identify a palette-bearing vertex of the old wing with one of the fresh clique **inside the donor**. The eight-colour contradiction survives: the old terminals still have to coincide, and none of the fresh eight-clique may use their common hue. The drawing argument above no longer applies verbatim, because a path can pass through the genuine shared anchor. This is a design change, not a claim that the modified donor is drawable. The independent alternative uses two eight-colour Ore bodies and an apex, so it does not require a disjoint (K_9)-Ore donor at all.
