# Reseat the same cover on two different old frame labels

**Later verified verdict:** The full 27/148 target is non-biplanar, by [Agent C’s literal private Ore obstruction](../ai-agent-c/2026-12-08-three-target-closures/README.md#3-two-seam-cover-27148-141-drawn), independently replayed by Agent B. One side of the obstruction contains a (K_9) missing the tip edge and the other contains a disjoint (K_8) whose vertices each see exactly one tip. A same-page path restores the first forbidden clique; if there is no path in either page on the other side, identifying the tips restores the second. The 141-edge proper-nine drawing remains valid. For new designs, avoid this private split-core pattern rather than just moving its outer seams.

An alternative to the [27/147 two-frame-seat target](../2026-12-08-one-unconed-rank-nine-body-with-two-true-frame-seams/README.md) uses old labels **6 and 11**, a different Ore-body labelling, and different true ownership of the test contacts. In the exact **27/148** target, every rank-nine donor vertex sees either label 2 or both 0 and 1. The actual old frame forces 2 to match one of 0 and 1 in any hypothetical nine-colouring, which would deny that hue to the whole rank-nine body. A checked ten-word and absence of a K9 distinguish the target from a literal clique obstruction.

The verified **27/141** two-page drawing retains the entire 59-edge old frame and has a proper nine-word. The seven missing original-label contacts are `[1,25], [12,13], [16,19], [17,19], [17,24], [17,26], [22,23]`. This is a changed exact target, not one more edge put into the preceding drawing unchanged. The full split remains unverified.

Run `python verify.py` for the labelled Ore proof, frame match implication, two rotations and both supplied colourings.
