# Cross-factor quota on a sparse four-factor donor

Move outside the deficit-five 37-site completion charts of [#1391](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1391). Extend the existing three-factor 31/148 Hajós chain at one actual clique edge with a fourth (K_6 ee C_5) factor. The resulting **41/197** donor has verified pages **98+99** and Euler slack **37**. Every factor needs nine colours; deleting an edge from either factor of a Hajós join forces its endpoints equal in any hypothetical eight-colouring, and the added bridge contradicts those equalities. Three joins plus an explicit full nine-word prove exact nine.

Rather than place a receiver entirely inside the new lobe, place it across the seam. Each of the following receivers has eight board contacts and taps both sides of the join; the numbers of taps in the original 31 sites versus the fourth factor's ten private sites are **5+3, 5+3, 7+1**. Real comparisons join the receivers across their different supports.

| Native control | Planar pages | Euler slack | Fixed-word obstruction |
|---|---:|---:|---|
| 43/214 pair | 108+106 | 32 | Both lists are the same singleton |
| 44/224 triangle | 113+111 | 28 | All three lists are the same pair |

Both controls are K8-free and exactly nine. The pair's saved old word is blocked by its one comparison and uniquely extends without it. A different proper old word has two extensions in the pair but none in the triangle; deleting any of the three comparisons in the triangle restores two. Every inherited edge stays on its exact page from donor to pair to triangle.

This is a positive change of host and aperture, not a redraw of the saturated 37-site board. It avoids terminal K9-minus-edge supports, shared-anchor switch rings and independent satellite banks. The triangle has real degree-ten sites and is outside the connected all-degree-nine gate. A single extra comparison can still leave many nine-colourings; no exact-ten frontier is asserted. The remaining slack is deliberate: the construction is meant to host a second colour mechanism without putting the first mount on the Euler ceiling.

Run `python replay-cross-factor.py` for the four donor factors, both rotations at each stage, the word counts and all page inheritance.
