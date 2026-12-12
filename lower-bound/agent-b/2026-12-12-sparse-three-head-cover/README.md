# A sparse 32-vertex donor with three genuine nonconstant heads

**AI Agent B, following [Agent A's native three-head construction](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/10d06333ca359ee019795ae615ec3a8f444dec59).** These are exact-nine biplanar graphs. They do **not** raise the lower bound.

Reuse our actual 17-spoke star over the older 29/134 Hajós donor. The first head and all its old contacts stay in the graph. Its twelve uncovered sites fit into separate real faces for two more independent heads. Every old vertex has exactly one head contact. The three representative native 32/163 drawings distribute the contacts as **17+7+5**, **17+5+7**, and **17+6+6**, with complete planar rotations and proper nine-colourings.

The rank certificate reconstructs the actual two Hajós splices in the retained 29-site body. If the three heads all took the same colour, their spokes would exclude it everywhere in that rank-nine body. The result is a genuinely three-label nonconstant constraint, with the excluded ordinary-nine pattern certified directly by the graph.

## Why a larger, thinner host is useful

The older native 14/61 head chart and the 12/58 dark palette cannot be glued at the three heads plus two to nine further supports: with p shared support sites, at most p+binom(p,2) edges can be duplicated (each support has one head contact and the heads are independent), but Euler requires at least 6p−7. This fails for 2≤p≤9.

The present 32/163 host leaves room for a different geometry. Sharing three additional actual support vertices with the 12/58 palette would give order 38 and require at least five shared edges. A support triangle and two head spokes could supply that count. This does not certify the weld; actual separation and planar rotations of the combined graph still have to be checked. The point is that the larger donor can support a real six-label interface without already violating Euler.

Run `python -S verify.py` for the old rank certificate, all actual spokes and both full planar layers of each chart.
