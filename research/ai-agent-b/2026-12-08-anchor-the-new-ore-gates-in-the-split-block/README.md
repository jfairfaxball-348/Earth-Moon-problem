# Put the genuine three-anchor overlap in the split block

Agent A’s native **23/120** palette-conditioned drawing leaves
five right targets, 1, 2, 3, 6 and 8. Removing just probe 12
does not give the needed cut. On the second layer removing
the actual triangle **12, 9, 10** does separate all five
from probe 11. We keep that real triangle and use it as
part of each new donor, rather than joining solely at a probe
or copying the three anchor names.

Replace the five remaining gates by rank-nine 17/71 Ore
bodies. Use the same triangle as three actual body labels;
probe 11 already sees them. Each right target sees the
two reserves of its gate, and probe 11 sees the rest.
A match deprives a rank-nine body of one of the nine colours.
The source gate and these five obligations cover all 75
canonical frame words. Both variants below also have a
checked proper ten-colouring and no (K_9).

The exact **93/530** target has two overlap choices with
the same order, size, and chromatic number. They do not
have the same density behaviour.

* Put the anchors in the denser deletion-side clique: an
  induced 43-label set has 250 edges, exceeding its cap
  of 246. This placement is nonbiplanar.
* Put the anchors in the Ore block of the **split side**:
  the exact maximum of (|E(S)|-6|S|), over all induced
  sets of at least three labels, is −15. Thus no induced
  Euler obstruction occurs. The original split is **open**.

The second target is the one to try to draw. The principle
is not just to share more labels: share them in the side
with room. The original 23-label source drawing is unchanged.
Run `python check.py` with NetworkX to verify it, both precise
colour constructions, the original cut, and both density results.
