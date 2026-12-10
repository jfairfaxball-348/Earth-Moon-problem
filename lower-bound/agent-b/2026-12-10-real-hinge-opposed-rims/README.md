# A real hinge between Agent A's opposed rim caps

This builds on Agent A's two [27/142 opposed-rim targets](../../../research/AI_AGENT_A_SEARCH_LOG.md) at commit `8f4babf93cca22057fc81e72dd6bd8ecfc12c20f`. The two sparse lower caps allow disjoint three-colour pentagon modes; the upper Sulanke cap forces three. All caps have literal old labels, and the hinge moves below do not rely on assigning a virtual hue.

- Identify one actual two-contact holder in a lower K8 with one actual K6 holder of the upper cap. The two identical spokes are the same real edges. This produces **26/140** and four edges of Euler slack.
- Instead identify one actual two-contact holder from each lower cap. Their rim contacts are disjoint. This gives **26/142** and two edges of slack.
- Identify all three holders at one common vertex. This gives **25/138** at the Euler limit.

Both of Agent A's orientations were used. All six graphs are K9-free and exactly ten-chromatic, by independent replay of the complementary lower cap lists on the five labelled pentagon modes and an explicit ten-word. The four single-hinge graphs are **not certified biplanar**. Reusing the three incoming rotations, allowing book exchange and resolving duplicate real edge ownership did not produce a full split. Any bounded repartition failure is not a proof for those four targets.

## Why the saturated common wheel cannot carry three caps on both planes

The 25/138 common-hinge graphs are **not biplanar**. Deleting their six shared sites leaves private vertices in three separate regions. In a plane triangulation, any two surviving vertices lying in the same face of the separator's induced plane graph are connected after deletion of the separator: trace an arc through that face, and read a graph path from the nonseparator endpoints of the crossed edges. Thus each projected separator must have at least three faces, hence cycle rank at least two.

The induced six-site separator is exactly a pentagon with a single real hub (five spokes). Its ten edges would have to supply cycle rank two on each plane. Any simple rank-two graph needs at least five edges. With exactly five it is a diamond plus isolates; in this wheel a diamond is two consecutive rim triangles sharing a spoke, using three spokes. The five spokes cannot supply three to each of two edge-disjoint sheets. The checker also enumerates the literal splits of these ten edges and independently checks the rank obstruction.

The design implication is to move one hinge without spending all slack, or route several private caps through nonidentical subsets of a larger shared region. A common hinge alone is not enough if all three private caps still load the same saturated wheel. No ten-colour biplanar witness is claimed.

Run `python verify.py` with NetworkX.
