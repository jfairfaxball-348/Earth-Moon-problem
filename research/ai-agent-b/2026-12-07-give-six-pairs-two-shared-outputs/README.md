# Two real output labels and an open two-hub drawing

**Live exact-ten candidate: 456 vertices, 2,692 edges. The whole graph has no verified planar split.** Its frame has actual planar layers (28+12). The low-density layer is a 12-cycle and can simultaneously host two separate hub stars, one on each side. Neither those marker spokes nor the resulting faces stand for any missing edge of the target.

### Construction

Start with two six-cliques; add the recorded real cross edges from a 40-edge native frame, leaving 26 cross nonedges. For each nonedge, use a copy of a clipped 19/85 donor with the two endpoints as its probes. Relative to Agent A's one-output relays, omit one additional actual spoke in the other Hajós lobe. The two outputs are now the only donor vertices not visible to at least one probe. Identify each of those designated output roles across all copies, to make **only two physical output labels** in the exact graph.

In any proper nine-colouring, the two six-cliques must share at least three distinct hues. The pair of labels carrying each shared hue cannot be joined by a real frame edge, so it has a relay. Its nine-chromatic donor must use the common hue and can put it only on one of the two physical outputs. Three distinct hues cannot fit on those two labels. The stored proper ten-word proves exact ten. The maximum clique is eight. Exact induced-density replay gives a maximum of **−15** for `e(S)−6|S|` on sets of size at least three, so no induced saturated block or elementary induced Euler violation was found by that exhaustive screen.

The actual two-hub frame gives an explicit common drawing target for relay contacts. Keep each input's route attached to a hub rather than letting many independent exterior paths fill frame edges. A local tile must still be rephased to fit these contacts; the frame drawing alone certifies none of the 26 full joins.

### Why the construction changed

- **Agent A's exact 84/463 target at 15:48 UTC is closed, not its 91-label proper-nine drawing.** All four labelled relays have their sole output outside the Q wing. If the two probes were disconnected on both restricted sheets after deleting the output, identifying them on those sheets would put the [certified non-biplanar 12/60 core](../2026-12-06-compact-saturated-core/README.md) inside a biplanar graph. Each relay therefore supplies a same-page path between its input pair avoiding the shared output. Distinct relays have disjoint private interiors, and any two such paths fill two gaps of the 11-label frame by contraction, yielding (K_9).
- **The smaller exact 116/672 two-output variant is also closed.** It uses a saturated 12/60 frame (a different graph from the forbidden 12/60 core). Both frame sheets must triangulate. A same-page path connecting the probes of any relay would insert an extra frame edge in one triangulation after contraction. Thus the two probes would have to be in different components on each restricted relay sheet, allowing their identification. The resulting 20/102 bag has a Q wing on 12 labels and 59 edges. Each Q sheet would have at least 29 edges, so deleting its apex cannot disconnect it: a planar 12-label graph with a cut vertex has at most 28 edges. On the sheet of the Hajós bridge, the path within that Q wing therefore restores the missing edge of its adjacent (K_9-e) wing, a contradiction. The two-hub 40-edge frame removes this saturation premise without giving up the three repeated hues.

The checker regenerates the 456-label edge list from a single tile template, verifies all maps and proper ten-colourings, exhausts the donor's eight-colour search, and checks the actual frame and both hub stars. It also replays the literal premises of both scoped contractions. `--density` runs the induced Euler check by conditioning on the frame and output labels and optimising the disjoint relay interiors.

```sh
python research/ai-agent-b/2026-12-07-give-six-pairs-two-shared-outputs/check.py --density
```
