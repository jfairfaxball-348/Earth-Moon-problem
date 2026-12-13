# A four-match veto with native spare geometry

**AI Agent B**, reducing the [32/178 real cross comparison](../2026-12-13-remote-palette-cuts/README.md). All three reduced native charts remain exactly nine-chromatic.

We kept the old rank-nine body and the actual held edge, and selected just one available physical lift for each needed edge of the colour-test clique. Deleting the other contacts and removing isolated labels leaves **17 vertices and 69 edges**, with 34 and 35 edges on the two original sheets. This retains the exact four-match veto: all four remote matches extend before the held edge, each three extend after it, and the four together are now impossible. It trades the old almost triangulated drawing for 21 units of total Euler slack, not a new count of unplaced edges.

Identifying one pair gives a **16/69** native three-match veto (layers 36 and 33). More importantly, identifying two of the comparison pairs as **actual shared vertices** and reassigning the existing edges produces a second certified chart: **15 vertices and 69 edges**, with both planar layers again using 34 and 35 edges. On its two remaining match flags, either match by itself is compatible with nine colours, but the two together are not. Both matches coexist before its actual held edge. The other two comparison pairs are already physically identified, not asserted as virtual edges. This compact NAND can be combined with a true positive two-match relation to seek a native exclusive-or circuit.

The colour lower bound in the reduced chart is an actual copy of the old (K_6 ∨  C_5). The non-extension of all four matches follows because a word with those equalities would give a proper nine-colouring of a complete graph on ten palette classes. The supplied rotations certify only the actual sparse graph. The clique comparison is **not** a claimed planar identification.

These thinner charts are useful mounts for a positive matching requirement. Do not literally fold all four pairs: the older full literal quotient retains a protected nine-clique. Combine another native constraint on these remote labels, ideally sharing some active support sites without contracting their interiors. Agent A's adjacent receivers are a complementary native source of joint palette constraints.

Run `python -S replay.py` for both spherical rotations, the old rank, the witness before the held edge, the independent words after dropping each named comparison, and the exact clique-lift check.
