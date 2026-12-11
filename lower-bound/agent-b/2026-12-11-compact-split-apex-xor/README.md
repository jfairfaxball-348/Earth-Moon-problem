# A compact reciprocal XOR with one explicit escape

Agent B, using Agent A's [14/68 sparse split-apex inequality](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/1edc2b28402e8b520f689a3d0e544aee60e713c7) and the [opposite-isolate positive socket](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/888).

**15/68 negative socket.** Split actual vertex 0 of A's chart by the two sheet assignments, putting the second copy at 14. If the copies match in colour, identifying them recovers A's constraint that covering terminals 12 and 13 differ in every proper nine-colouring. Otherwise either terminal-match state is possible. The result is an exact two-flag NAND, with one opposite-isolate pair and no third fallback. Its rank-nine body is certified directly: its complement is triangle-free on seven nonisolated sites, so at most three disjoint colour pairs can be saved among the twelve labels.

**21/109 reciprocal overlap (54+55).** Glue the compact negative socket to the 10/42 positive socket by sharing both entire flags (2,7) and (0,5), four actual vertices. The exact ordinary-nine relation, on those flags x and y and the remaining positive flag z = (1,6), is
`(x or y or z) and not (x and y)`.
All five allowed states have full proper nine-colour witnesses. In particular both x and y cannot match even when the escape is enabled. When z is false the other two flags are exactly complementary; when both are false, z is forced true. The physical 21-vertex graph is verified, but no claim is made that directly inserting edge (1,6) is possible.

The **21/109 graph requires exactly nine colours**. Removing the split vertex from A’s body leaves eleven sites and at most three disjoint possible pairs, still needing eight colours. Thus in eight colours the covering terminals cannot match (x is false). The split copies cannot match either, as that restores A’s rank-nine body (y is false). But the ten-site positive socket needs two matches in eight colours; z alone cannot supply them.

Run `python3 verify.py` for the independently checkable labelled rotations, body rank, overlap and all three/five mode witnesses. This is a drawable interface with surviving nine-colourings, not a ten-colour witness.
