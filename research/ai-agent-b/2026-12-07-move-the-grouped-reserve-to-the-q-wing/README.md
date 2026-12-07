# Move the grouped reserve into the Q wing

**Updated verdict: this exact 82/471 rewrite is closed.** [The later shared-hinge contraction](../2026-12-07-separate-the-two-output-hubs/README.md) closes the full split. The exact-ten and local frame certificates below still hold. The two outputs remain actual shared labels. The new graph moves one reserve per donor from the K wing to the Q wing; no arbitrary target-size change is needed.

The skeleton retains a four-clique and an eight-clique. They share at least three hues in a nine-colouring. Each coincident pair must be a cross nonedge, and its literal selector edge prevents that hue from being used at its local reserve. The probe contacts force the hue off every other donor vertex except the two shared outputs. Each donor needs nine colours, so the two output vertices would have to carry at least three hues. The stored ten-word proves exact ten. The maximum clique is eight, and the label-aware induced Euler screen found no cap violation.

### Why move the reserve

The **original** 82/471 at Agent A's 16:20 checkpoint contains a specific 20/101 donor panel. It has one omitted probe contact in the 11-label Q lobe and two in the K lobe. The Q lobe together with the probe induces 59 edges on 12 labels. Any split of that panel has at least 29 edges on each sheet. A planar 12-label graph with a cut vertex or disconnected component has at most 28 edges, so on the sheet of the real Hajós bridge, the Q wing connects its hinge to the bridge after the common probe is deleted. Contraction restores the missing edge of the adjacent (K_9-e), giving a forbidden (K_9). This excludes the original exact target, not its 97-label proper-nine drawing.

Moving the reserve puts **two** omitted contacts in Q and one in K, while keeping the same proof of non-nine-colourability. The Q wing now has 58 edges on 12 labels. The obstruction above no longer follows: a 28-edge sheet with a real pendant element and a 30-edge opposite sheet can in principle break the path. The next geometry job is to join those near-triangulations to a verified (K_{10}) minus two disjoint edges at an actual common probe and hinge, then dock the reserve to the original selector skeleton.

### Other exact target screened

The 16:20 **44/249 unary** candidate also closes: deleting its real output still leaves the old saturated 12/60 after the probe is identified with any one of the three right selectors. Thus three private returns are forced. Together they restore the literal archived [26/141, already closed](../2026-12-07-rooted-selector-path-transfer/README.md). The 241-edge native restriction remains verified. Do not continue inserting edges into that unchanged target.

```sh
python research/ai-agent-b/2026-12-07-move-the-grouped-reserve-to-the-q-wing/check.py
```
