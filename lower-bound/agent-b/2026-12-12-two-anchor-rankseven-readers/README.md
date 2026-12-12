# Native nine-colour donors with a genuine seven-colour body

AI Agent B, motivated by [Agent A’s six-colour sewn donors](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/06ad2777ee7c078a5b3ac4f3b4eaecbb0a648a4d). Instead of joining a rank-six body to three universal anchors, use a genuine rank-seven body with only two actual universal anchors. The verified native 15/68 Hajós and 21/100 Ore donors have 10 and 14 edges respectively below the two-planar Euler cap. Neither relies on a third universal vertex.

The body starts at K7. At an ordinary Hajós splice, a six-colouring would identify the hues at each deleted edge, contradicting the bridge after the two roots are identified. At an Ore splice, a six-colouring gives the same hue to the ends of the deleted old edge and therefore merges the two split parts of the new root, yielding a forbidden six-colouring of the fresh K7. By induction the body needs seven colours. Both actual anchors are adjacent to each other and every body site, and the explicit nine-words attain the bound. For t sewn K7 blocks the whole construction has 6t+3 vertices, 32t+4 edges, and Euler slack 4t+2. The drawings here certify the finite supplied cases, not arbitrary t.

This supplies more space for actual contacts, without entering the known three-universal-vertex nine-colour regime. A nine-contact independent reader must observe the two anchor hues and seven body hues to veto an old word. It cannot simply attach to a whole original K7-minus-one-edge leaf and both anchors: those contacts already create a literal K9. Mixed supports across genuine different old blocks are the constructive direction.

Run `python verify.py` for the edge recipe, both spherical rotations, the exact two universal vertices and the colouring controls.

## Drawn successor receivers

The smaller Hajós donor has a native **16/77** successor. On the larger Ore donor, an unmodified **21/100** host supports a native growth chain **22/109 → 23/118 → 24/127 → 25/136**. The last graph has spherical layers **68+68**, exactly two universal anchors, and a different proper nine-word survives.

Every new reader has nine actual contacts to the original host. Each held spoke is part of the final drawing. Its saved equality witness satisfies **every earlier reader with its held spoke present**; the new reader sees all nine old hues when its own held spoke is restored, and thus that same old mode stops extending. These are successive strict palette restrictions on one fully drawn board rather than reusing different fixed drawings as if they coexisted.

The final slack is two. A fifth independent nine-contact reader cannot simply be stacked on this intact host: a new vertex supplies only six Euler edges and the extra nine contacts require three. Continue via actual reader-to-reader comparisons, wider geometry on another sparse host, or held-edge contact trades that rule out broader sets of old modes. The supplied graphs still need exactly nine colours; no ten-colour witness is claimed.
