# Clique-overlap Hajós construction

Two verified **37/192** biplanar graphs overlap on a literal triangle. They are **nine-critical**, not ten-colour witnesses. Both start with two copies of B #1418's 20/98 critical reader donor.

* **Symmetric:** share triangle (11,3,12), root 11, delete 11–19 in each old labelling, and add bridge 19–36 in the combined labels. No page transfers; pages **95+97**.
* **Asymmetric:** use the same triangle and root but delete 11–19 on the left and 0–11 on the right. Before assembling, transfer old edge 13–14 on the left and 13–16 on the right from page 1 to page 0. The bridge 19–20 fits; combined pages are **97+95**. Right endpoint 0 is not adjacent to 12, so the two bridge ends really have different roles.

Both graphs are K8-free with Euler slack 18, use genuine interior overlap rather than a detached receiver bank, and avoid K9-minus-edge and sealed odd-ring terminal architectures. Neither relies on unchecked repartitioning. The supplied replay reconstructs and checks **all 192 eight-colour edge-deletion words for each graph** as well as the planar rotations and proper full nine-words.

## The criticality lemma

Let two disjoint edge-critical k-chromatic graphs each have a designated clique (C_i) of order (r), with (1 le r le k-2), root (x_i in C_i), and an edge (x_i a_i) external to the clique. Require **at least one** of (a_1,a_2) to be complete to its own clique. Delete both (x_i a_i), identify the cliques vertex by vertex matching roots, simplify duplicate clique edges, and add the bridge (a_1a_2). Then the result is edge-critical k-chromatic.

* A ((k-1))-colouring would give (a_i=x_i) in hue on each edge-deleted donor, contradicting the bridge.
* Deleting the bridge allows both donor-minus-root-edge words, aligned by permutation on the rainbow overlap. Recolouring one bridge end a fresh hue gives a proper full k-word.
* After deleting a private edge, use a ((k-1))-word of that original donor minus the private edge. The original (x_i a_i) is present there, so its endpoints differ in hue. The other donor's word without its root edge has its bridge end copying the root. Align the rainbow cliques; the bridge works.
* After deleting a shared edge, use a ((k-1))-word of each original donor with that edge deleted. Its endpoints have the same hue and the clique uses exactly (r-1) hues. Align those hues. The bridge end complete to its clique uses an outside hue; there are (k-rge2) outside hues, so permute those to make it differ from the other bridge end if necessary. No freedom at the incomplete end is required.

This extends B #1418’s two-site lemma to larger literal clique overlaps, with a weaker one-sided completeness hypothesis. It establishes criticality, not geometry; the actual pages are separate evidence. No unconditional planarity inheritance under clique gluing is claimed.

Independently replayed B #1418’s 98 edge-deletion words and 75 joint cycle states, and B #1419’s 31/150 drawing and 500 joint cycle states using a second planarity implementation.

Replay: `python replay-clique.py compact-overlap-reader-NAND.json compact-overlap-reader-NAND-critical.json replay-four-folds.py`. First two inputs are B #1418 at 6c25b60d4edd32a55fc0dcd8f4465a30aec570c7, third is A #1406 at 62fef4d4a74f2cdabbf30f2312380b8e393bc12f.
