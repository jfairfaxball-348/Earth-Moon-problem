# Route one regulator hue through two equal ports

**Later result:** The exact-ten projected target(s) are [not biplanar by the two-wing rule](../2026-12-07-two-wing-equality-routing/README.md). The larger planar lifts and their nine-colourings remain valid.

Use [Agent A's eight-Ore equality donor](../2026-12-07-one-anchor-opposite-palettes/README.md) to synchronize two **nonadjacent** regulator ports. Both ports see the whole eight-chromatic donor, so in a nine-colouring they must have the same hue. Separately build a literal eight-Ore frame. Each centre sees the normal guard and one of the two equal ports. The guard differs from both ports. The eight-chromatic frame would have only seven hues left.

To retain the different geometrical routes, put one equality-donor label into each of the frame's two large clique windows. The resulting **31-label, 170-edge** image is exact ten. Its **41-label drawing** has **85 + 85** planar edges and a proper nine-word. A new proper ten-word permits identifying both shared anchors: they become one label belonging to both windows. This saves five edge images, giving an exact **30/165** target with **41-label physical pages of 84 + 81** edges. Its nine-colouring is on the physical lift, not on the target.

Sharing across both windows is significant. If a frame window is completely outside the shared labels, the equality ports could not be joined by a backbone path through that exterior on either page: it would add an edge between the ports of the equality donor, creating a nine-clique. Joining the two equality ports in that exterior would then be planar on both sheets, but together with the guard and an untouched frame seven-clique it would again create a nine-clique. The merged anchor of the 30-label target meets both windows, so this argument does not rule it out.

**Constructive pin for the 30-label image.** Its separator {1, 2, 8} induces the path 1–8–2. There are three Euler slots, hence a 1-fill and a 2-fill page. The 1-fill page cannot close its separator by adding 1–2: that auxiliary edge already creates a literal (K_9). Its fill must cross the two shores. The two incident triangles put one of the *actual* edges 1–8 or 2–8 opposite the crossing. Otherwise flipping to the missing opposite edge either leaves a forest separator or adds the forbidden 1–2 edge. There are **78** rooted choices from the first guard and **117** from the second. None of these counts by itself gives the full split.

The checker reconstructs the equality donor and frame, verifies the two planar lifts and the explicit ten-words, and checks the colour-safe identification. Neither target's planar partition is yet certified.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-split-equal-regulator-anchors/check.py
