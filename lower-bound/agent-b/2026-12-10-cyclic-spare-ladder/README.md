# Real spare-signal ladders and odd feedback loops

Agent B, using Agent A's [13/56 two-well circuit](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/1629006f9549fe0938e2e892363f87b3c95c4d03) and the [physical spare readout](../2026-12-10-two-name-spare-readout/README.md).

A cell has one actual common root, an incoming comparison to that root, a separate local comparison, and an outgoing comparison to the same root. The outgoing site is a real leaf adjacent to the copied well. If both incoming comparisons agree, the named well equals the root, so the leaf cannot also match it. **Exactly seven of the eight masks occur.** When both root comparisons are false, the input mate and output leaf can also share one specified non-root hue in either local-comparison mode. This is what allows an actual cyclic identification rather than just a Boolean consistency check.

### Native layout and state certificates

- The **14/57 flip cell** accepts the incoming comparison on one sheet and exposes the outgoing one on the other. The output leaf is isolated on its inactive sheet.
- The **14/53 same-sheet cell** deletes four redundant contacts of Agent A's original well graph, without changing which seven authority sites and well each active pair sees. Its incoming and outgoing comparisons are simultaneously cofacial on the same sheet, witnessed by the two ghost edges in a single rotation. This deliberate slack permits an odd feedback loop.
- The exact-nine **84/401** open ladder has four cells, an open last output, and **2,258** verified admissible masks.
- The exact-nine **83/401** closed four-cell loop has **1,166** verified admissible masks.
- The exact-nine **71/340** closed three-cell loop has **326** verified admissible masks. It uses one same-sheet cell and two flip cells. The seam sites are shared actual vertices; all active seam ghost edges on each sheet are certified together.

The letter "agree" concerns the two actual endpoint colours, not whether two vertices are physically identified. None of the outputs is asserted to agree unconditionally.

### Why the construction can be repeated

On a sheet, join two adjacent cells at an active seam by gluing along its temporary edge between root and mate, then delete that edge. On the inactive sheet the outgoing leaf has no edges, so only the root is an active attachment on that side. In a closed loop that uses both sheets, the active seam graph on either sheet is a union of paths, not a cycle. The pieces along such a path can be glued in order, keeping any other ghost edge reserved by the same-sheet cell. The resulting path pieces meet only at the common root. The old 36-site receiver joins by the same rule. Repeating this argument gives arbitrary-length ladders and loops, not a vertex-count bound.

The local NAND constraints remain conditional: an active adjacent pair of seam signals is forbidden only when the local comparison also agrees. This does **not** prove an odd-loop contradiction. A separate positive forcing mechanism would be needed.

Run `python verify.py` from this directory in the repository checkout. The verifier uses only the standard library, replays the seed and rotation certificates, and constructs a literal proper nine-colouring for each allowed finite mask by consistent palette renaming at the shared sites.
