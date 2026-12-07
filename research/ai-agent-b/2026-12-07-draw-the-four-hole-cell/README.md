# A real four-hole cell with an isolated hinge

**Verified locally: 20 vertices, 100 edges, planar layers 51+49, and a proper nine-colouring.** This draws the whole sparse 19-vertex nine-chromatic donor and all fifteen genuine probe spokes. No donor edge or bridge is missing.

Three holes are in the Q wing and one is in the other wing. The Q side has 57 edges on 12 labels. The first Q sheet triangulates all 12; the second triangulates the other 11 with the old hinge genuinely isolated. The original Hajós bridge is in that second sheet and can join the two sides through the probe rather than the hinge. The replay checks both whole sheets and the donor's nine-colour lower bound. The construction gives a real starting drawing from which to split the probe and restore selected contacts.

**Verified separately: a 78-edge selector skeleton** with two real reserves in every bank. One direct use of the new cell with this skeleton gives an exact-ten **82/478** graph. The checker verifies the proper ten-word and the palette proof, but the geometry of this particular pairing is **closed**:

1. In any split, the Q wing must have the probe and old hinge disconnected in one sheet. Otherwise the two outside connections let us contract the probe and hinge in the K wing to obtain (K_9), as in the [shared-hinge proof](../2026-12-07-separate-the-two-output-hubs/README.md). At 57 edges, a disconnected Q sheet has exactly 27 edges, an isolated vertex, and an 11-vertex triangulation. The other Q sheet is a full triangulation. The isolated vertex cannot be the probe: in either phase there would then be a hinge-to-bridge path avoiding the probe, restoring the missing edge of the old (K_9-e) lobe. It must be the hinge.
2. In this construction both real reserves of each bank lie in the Q wing. Both Q sheets triangulate on their non-isolated labels. Thus neither sheet can have an outside path from its probe to a reserve, or from one reserve to the other: contraction would insert a missing edge in a triangulation. For a missing cross pair between a probe and a selector, the two reserve spokes to that selector must be on opposite sheets. It follows that this probe and selector are disconnected on both sheets of the literal frame.
3. For each actual right neighbour (u) of that probe and each missing right neighbour (v), the edge (uv) must be on the opposite sheet from its spoke to (u). If two actual right neighbours use different spoke sheets, their own edge would connect the probe to a missing right neighbour on whichever sheet it uses. So all the real probe spokes into the right clique use one sheet. The other would contain the complete bipartite graph between the three missing right neighbours and the five present ones, hence a (K_{3,3}).

This rules out the all-Q-reserve attachment, **not** the new native cell. Use a split probe or a donor with more room in its Q sheets before attempting another complete grouped attachment.

```sh
python research/ai-agent-b/2026-12-07-draw-the-four-hole-cell/check.py
```
