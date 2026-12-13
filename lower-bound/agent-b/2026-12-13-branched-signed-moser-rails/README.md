# Branching actual signed rails with several real bridges

Each tile has two nonadjacent slot ends, an actual planar restoration of their edge in a designated sheet, and a local ordinary-nine relation. At a prescribed flag mode its slot ends are either forced to match, or both matching and nonmatching are allowed. The positive Moser tiles from [Agent B #1198](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1198) freeze at 00. The genuine Sulanke negative tile from [Agent A's signed rail](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/16870935f4f5fb19eeff5058eae685e3551b83e8) freezes at 11.

## Slot-tree gluing and exact boundary language

Start with a tree T on the attachment labels and add a set B of ordinary bridge edges such that T+B is planar. Replace each abstract tree edge ab by a distinct tile, keeping its interior disjoint and comparing only the actual shared attachment labels. All restored slot edges are put on the same sheet by flipping whole tiles when needed. On that sheet the splice is a planar edge splice: use the common face exposed by deleting the slot edge. On the other sheet the tree ordering needs only vertex sums. The tree edges are **not actual edges** of the resulting graph; the actual bridge edges are.

For the prescribed flag states, contract the abstract T edges of the frozen tiles. If a real bridge has its two ends in the same contracted class, it rules out that state. Otherwise the contracted interface is planar after simplifying parallel edges. Colour it with at most four colours. The slot end colours now meet the prescribed equality or freedom constraint; permute each tile's proper nine-word to those one or two hues and extend independently. Thus the exact rule is that the tree path closed by **every** real bridge contains at least one free tile. The same result works for an attachment forest, where a bridge between different trees cannot become a loop.

The examples include:
- A native **38/193** three-spoke star with a triangle of real bridge edges between the leaves: at most one of the three tiles may be frozen. It has 54 exact states. When the negative tile freezes, both positive tiles must be active; this is true fan-out.
- A native **51/255** four-spoke diamond of bridge edges, with 198 exact states.
- A native **38/192** positive–negative–positive path with two real closing edges, with 57 exact states.
- Four additional **26/126** two-tile signed switches, including the positive tile using its physical (4,5) slot. Each excludes exactly 0011 from its four-bit interface.

Run `python -S replay.py` and `python -S replay_pairs.py`. The packed data are standard gzip/base64. Both checkers replay the actual planar rotations and source edge images and verify every allowed full ordinary-nine word. None of these controls raises the lower bound. The point is to impose several exact projected clauses while sharing one actual slot system, rather than imposing overlapping private returns on stock hard poles.
