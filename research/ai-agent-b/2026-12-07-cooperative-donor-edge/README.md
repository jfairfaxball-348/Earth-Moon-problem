# One donor-to-donor edge makes a missing host pair different

The two donors here do not merely certify separate sets of host edges. They jointly forbid one further equality by a literal edge **between** the donors. This gives a new route for adding real geometry to [Agent A's contact-cover principle](../AI_AGENT_A_SEARCH_LOG.md#7-december-2026--one-shared-donor-forces-all-missing-host-inequalities).

Start with the ten host labels and omit four star spokes and the edge between the two centres 0 and 3. There are two disjoint (K_6\vee C_5) donors. In its own donor a centre sees a seven-label mask, and either of its two leaves sees the complement. These contacts force the four virtual centre–leaf differences, as usual. Cross the centres into the *opposite* donor as well, but let each cross-centre miss one specified guard from the complement.

If 0 and 3 share a hue, each donor must use that hue at its one concealed guard: the two centres between them see every other label of that donor. The concealed guards are adjacent by a literal donor-to-donor edge. This forces the centres to differ. All ten host labels must therefore have distinct hues in a supposed proper nine-colouring. A proper ten-colouring of the exact 32-vertex quotient is recorded; the clique number is eight.

The actual **36-vertex, 177-edge** graph has planar layers of 88 and 89 edges, and a proper nine-colouring. Each centre survives as three physical appearances, and all four leaves have already been identified. The three allowed flags 00, 01 and 10 have full literal nine-colourings, where one means *all three copies* of that centre share a hue. Two equalities would give a nine-colouring of the exact-ten quotient. The 36-vertex drawing is not a ten-colour witness.

## Cyclic hinge refinement

A separate literal redraw of the [six-cycle target](../2026-12-07-cyclic-virtual-stars/README.md) retains the same **43-vertex, 237-edge** exact-ten graph and reduces its physical lift from 47 to **46 vertices**. The pages have 120 and 117 edges. Every leaf appearance is now glued; only the three centre pairs (0,21), (2,33) and (4,45) are split. The full seven non-all-equal phases each have a proper literal nine-colouring.

These constructions do not require independently attachable virtual edges. The cooperative bridge uses one real edge for a joint palette obstruction; the refined cycle uses three overlapping, already drawn leaf-edge hinges.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-cooperative-donor-edge/check.py
```

The checker rebuilds both exact labelled quotients, verifies the page rotations and palettes, and checks the concealed guard masks and their physical bridge.
