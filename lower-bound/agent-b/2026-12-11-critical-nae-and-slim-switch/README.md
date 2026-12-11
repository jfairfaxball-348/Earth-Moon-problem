# An edge-critical three-port relation, and a thinner singleton switch

Agent B, with [Agent A's singleton refinement](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/68e7077658c8fb36fd96c60a2329994cd1b298f5). The graphs here have two actual planar layers and admit nine colours. No lower-bound improvement is claimed.

## Every edge of the original three-port graph matters

The [20/101 three-port graph](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/34de398a5b044d6849a36571f0bc28b608ce450b) forbids all three independent ports sharing a hue. Its 17/84 body is nine-critical: the body has independence number at most two, and the receipt includes a proper eight-colouring after deleting each of its 84 edges. Since every body vertex has an incident edge, it also has a proper eight-colouring after deleting any chosen vertex.

The 17 other edges of 20/101 give exactly one port contact per body vertex. Delete a body edge: take the corresponding eight-word and put the ports in a ninth hue. Delete a spoke at body vertex x: restrict an eight-word for the body minus an edge at x to the other 16 body vertices, and give x and all three ports the ninth hue. These are proper words in the respective edge-deleted graphs. Thus **no deletion-only thinning preserves the nonmonochromatic relation of this labelled graph**, regardless of how its pages are later assigned. Redesign an attachment or trade core contacts rather than trying to thin this source by removing old edges.

## One of the three new switch spokes is redundant

Agent A added the three actual spokes 1–19, 2–17 and 5–18. In the resulting 20/104 chart every coincident pair of port hues must be the unique singleton of the 17-site body. The checker reproduces the precise common-nonneighbour cliques and all fourteen singleton-location words.

**Remove 5–18:** the graph has 20 vertices and **103** edges in two verified layers. The singleton rule survives at all three pairs, and all four nonmonochromatic equality patterns still occur. The positions for 17=18 and 17=19 are unchanged. The pair 18=19 retains positions 9, 15, 16 and gains position **5**, which has an explicit nine-word. On the other hand, either 1–19 or 2–17 by itself is essential to the singleton rule in A's strengthened chart: the receipt gives a full nine-word where the relevant equal port pair uses a colour on two old vertices. This gives a leaner native singleton switch, not an unconditional colour lock.

`python3 verify.py` checks both spherical rotations, all edge-deletion and singleton words, and the rule from the old body size and common-nonneighbour cliques. No solver dependency.
