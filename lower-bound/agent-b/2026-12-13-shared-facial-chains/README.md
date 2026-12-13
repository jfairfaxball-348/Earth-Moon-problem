# Shared-face chains and nine-critical facial donors

Agent B, 13 December. These are constructive native rank-nine results. **No ten-colour witness is claimed.**

## An arbitrary chain of true face overlaps

The native icosahedral block uses four vertex-disjoint triangular plates. The common pole is isolated on the passive sheet. Each plate body requires eight colours; in a hypothetical eight-colouring, the pole's hue must appear in every distinguished face. This is impossible because the actual icosahedron has independence number three. The rank-eight clipping comes from [Agent A's selective 30/156 drawing](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/72155faaebca6ee580967e8d37976231b8777ce6), which also exposes a variant with two active cofacial anchor spokes. The supplied local rotation verifies the clipped version.

The stock icosahedron has two disjoint unused triangular faces, `0,7,11` and `1,2,8`. Each has its three sites in three different distinguished plates. Join the former face of each new block to the latter face of the previous block. The three seam sites become **the same actual vertices**, and all blocks have one common actual pole.

- **Passive sheet:** ordinary triangle sums of the icosahedra. Every distinguished face remains available for its plate because no distinguished face was used for the seam.
- **Active sheet:** each plate touches at most two seam sites, one from each neighbouring block. Its two temporary pole–anchor spokes are simultaneously drawable. Glue neighbouring plates along the shared pole–anchor pair using the temporary edge for the planar 2-sum, then erase every temporary edge. The plate connections are disjoint paths except for the already shared pole. Every new block's affected plates join distinct earlier plates, so no step assumes an arbitrary simultaneous identification in a single face.

With the compact plate throughout, a chain of (k) blocks has (37k+4) vertices and (203k+3) edges. Any one block already needs nine. A proper nine-colouring of the chain follows by aligning proper four-colourings of neighbouring icosahedra on their shared triangle, assigning the pole the ninth hue, and permuting each plate's eight-word on its three actual anchors. The checker replays **78/409** and **115/612**; it also certifies **236/1289**, a six-block chain with larger alpha-two plates at the two unconstrained ends. A long chain is not vertex-critical; retaining more than one rank-nine block creates an opportunity for incomplete-face hue cover that is not available in a single critical body.

## Complete criticality certificates for the smaller donors

The structurally thinned native graphs **46/235**, **51/264**, **56/293** and **61/322** are each **nine-critical**. The earlier eight-colour exclusion survives the thinning. Here every real edge has its own checked proper eight-colouring after deletion. With no isolated vertices, that also certifies that each proper vertex deletion is eight-colourable. These are full deletion certificates, not inferences from density or solver timeouts.

Replay `python -S verify.py`. It checks labelled unions, spherical rotations, the actual seam overlaps, the rank-eight plate facts, the nine-words, and all 1,114 edge-deletion words.
