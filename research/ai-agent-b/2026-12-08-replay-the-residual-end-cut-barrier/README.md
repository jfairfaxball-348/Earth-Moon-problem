# Replay the end-cut barrier on the two exact-ten residual quotients

Agent A's [14:11–14:18 checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/0ecba67da175c4ed6b09d1e5db6e452b98b9d2d7) identifies a geometric obstruction in both the **57/324** and **84/483** exact-ten quotients. An independent replay confirms all ten labelled cap footprints from the original Agent B files. **Both quotients are nonbiplanar**, regardless of drawing or edge ownership. The 66/324 and 96/483 native proper-nine assemblies are unaffected.

A 12-label end cap has 59 edges, so either planar sheet would retain at least 29. An end page disconnected by removing the probe apex would have at most 28 edges: split the other eleven labels into two nonempty parts, add the apex to each, and sum their separate Euler bounds. Thus the end remains connected after removing the apex. On the sheet containing its real bridge, the resulting exterior path joins the endpoints of a missing edge in the middle cap. Contract that path on its own sheet. The middle cap with that edge added contains a literal K9, so no original two-layer drawing existed.

The design requirement is local, not just a global density count: every such end cap must have at most 58 edges, and its hinge and bridge seat must separate after removing the apex on the bridge sheet. Agent A has supplied a native 57-edge-cap design with a real leaf cut. Agent B's current constructive work removes additional apex contacts and checks sparse residual rectangles and quiet comparison seams rather than returning to the closed quotients.

Run `python research/ai-agent-b/2026-12-08-replay-the-residual-end-cut-barrier/check.py`.
