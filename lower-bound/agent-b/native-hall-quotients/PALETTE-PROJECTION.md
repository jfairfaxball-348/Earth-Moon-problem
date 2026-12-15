# Exact palette projection for the double quotient

In [the direct Hall quotient](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1404), the two folded sites are adjacent and have the eight shared old neighbours H={22,24,25,26,27,28,29,30} in source labels. H is K3 joined to C5 (its five nonedges form another C5). Thus up to hue renaming it has **11** proper partitions: five with six hues, five with seven and one with eight. On the five cycle sites a non-singleton hue class is a missing-edge pair; there are five one-pair choices and five disjoint two-pair choices.

* All ten non-rainbow partitions extend even to the double quotient, with explicit lifted full words.
* The rainbow partition extends to the original relay and to the fold 11=23 alone, with an explicit lift. It cannot extend to the fold 21=35 alone or to the double: that folded site and site 11 both see all eight common hues and are adjacent. They would both need the ninth hue.

So on this eight-site boundary the first fold adds no rejection beyond the second. This is a complete projection for the literal labelled interface, not a count of sampled colourings.

## A ten-anchor boundary sees a genuinely joint cut

The same conditional double-fold obstruction from #1404 can be pinned on just ten old vertices, not all 45 vertices outside the four endpoints. The two sets of eight anchors are:

* for 11=23: 17,20,22,24,26,27,28,30;
* for 21=35: 22,24,26,27,28,30,37,40.

On the checked common partial word each set has eight distinct hues, with the same ninth hue missing. The two separate folds admit this boundary word in the full graph. Applying both forces the same missing hue at adjacent vertices, regardless of how *any* unpinned vertex is coloured. This is an unconditional obstruction on that fixed boundary assignment and a strict joint projected rejection. We do not claim that ten is minimum over all possible interfaces.

## Design consequence

Every missing edge among the eight common neighbours is a chord of their C5. It creates a triangle on those five sites. With the K3 and the adjacent folded sites it makes a literal K8, even before geometry is considered. In particular a K8-free strengthening cannot simply add one of those five comparisons as an edge. It needs an indirect colour relation, altered overlap, or a different palette subgraph. The existing double quotient remains exactly nine.

Replay: `python replay-quotient-palette.py hall-relay.json native-direct-fold-hall.json quotient-palette-profile.json`. Use the [pinned A relay](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/d35b31d1ec38008cd3372778732a3e41834176f6/lower-bound/agent-a/2026-12-15-cross-factor-hall-relay/hall-relay.json) as the first input. All positive words, enumeration and the rainbow contradictions replay without SAT.
