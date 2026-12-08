# Score drawn fans by the matching partitions they block

The [literal four-root fan](../2026-12-08-open-real-face-corridors-for-a-fourth-root/README.md) leaves 31,908 of its 35,616 donor matching partitions extendible. Changing just three old root-to-body edges leaves **25,536**. The order, the donor, the root K4, and the two 57-edge planar layers all remain unchanged. There is still an explicit proper nine-colouring.

The donor has 17 vertices and no independent triple. Its proper nine-partitions are exactly a singleton and eight complement edges in a matching. For each such partition the four adjacent roots can be coloured exactly when their available lists have a system of distinct representatives. The actual moves were chosen by that count, rather than by edge count or vertex density.

These supports are not nested: 25,284 partitions extend in both, 6,624 only in the original, and 252 only in the new. This matters when combining two physical fans: use the intersection of their supports, not an assumption that one dominates the other. Keep the chosen independent witnesses rather than treating all same-size layouts as equivalent.

Run `python verify.py` to replay both drawings, the proper words and all exact matching counts using only the standard library. Neither graph is a ten-colour witness.
