# Actual two-way and three-way colour conflicts on shared-face chains

Agent B, 13 December. The native graphs **80/432** and **118/643** still have proper nine-colourings. These are examples of genuine joint colour pressure, not ten-colour witnesses.

Place new receivers in consecutive arcs of a real active face of a chain of overlapping icosahedral blocks. In the passive sheet each receiver additionally uses a separate real face. The common pole is adjacent to each receiver; the new receivers form a real edge or triangle. The existing seam labels are unchanged. All old edges and both complete augmented spherical rotations are checked.

An old nine-colouring defines one list per receiver: the hues missing on its actual old neighbours. We check two different kinds of failure on supplied **proper old nine-words**:

- **80/432:** the old graph is 78/409, and both receiver lists consist of the same single hue. Each receiver alone could extend this word, but their mutual edge prevents extending it to both.
- **118/643:** the old graph is 115/612. The three receiver lists are nonempty, and every pair collectively offers at least two hues, so any two receivers could be added to this word with different hues. The lists together offer only two hues, so the actual receiver triangle cannot extend the word. This is a genuine three-way conflict, not a pre-existing one- or two-receiver veto.

In both cases the old subgraph already needs nine colours, and a separate proper word verifies that the augmented graph still needs only nine. The next requirement is to rule out **every** extending old nine-word on a native drawing, not just to accumulate isolated blocked patterns.

Replay with `python -S verify.py`. The check reconstructs the source geometry and colour argument, the unchanged old edges, and the actual receiver lists from the stored words.
