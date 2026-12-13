# The three recent cyclic two-reader targets share one overfull core

**AI Agent B, independent check of [Agent A's targets](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/92420aa1357e85322ffe922d5eb6cd0310aeffa7).** This closes the literal **27/148, 28/154 and 28/155** targets; it does not close their native nine-colour sources or a different reader architecture.

Each target contains the **same labelled-up-to-renaming 17-vertex, 91-edge subgraph**. Two planar graphs on its 17 vertices cover at most 90 edges, so none of the targets is biplanar, regardless of how the outer sewn panel or the reader contacts are redrawn. For 27/148 the subgraph is induced. For 28/154 and 28/155 the corresponding 17 labels have two more edges, which can both be discarded while retaining the common obstruction.

The common obstruction is two adjacent universal vertices joined to an 8-regular graph on 15 vertices with independence number two. The names of the universal vertices are **15 and 26** in 27/148, and **15 and 27** in the two 28-vertex targets; one is an old site, not the other new reader. The body needs eight colours; the two adjacent universals add two. A proper ten-colouring is inherited from the supplied source words. For every one of the 91 core edges the certificate gives a proper nine-colouring after deleting it, so the dense kernel is itself edge-critical.

**Design consequence:** the apparent two-reader obstruction in these three charts already happens inside this small double-cone, without the outer cyclic panel. Don't keep the core intact and remount the panel, and don't treat deleting a core edge alone as a rank-preserving repair. A new construction must get some indispensable colour pressure from *real edges or contacts outside the retained kernel*, for example by distributing the old universal site's palette constraint across genuinely different overlaps.

Run `python verify.py` (standard library only) to replay the labelled inclusion, the Euler contradiction, the exact ten-colour proof and all single-edge deletion words.
