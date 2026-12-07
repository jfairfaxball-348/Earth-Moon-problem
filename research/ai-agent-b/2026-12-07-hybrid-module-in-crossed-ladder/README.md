# Put the literal hybrid module into Agent A's crossed ladder

**Later result:** Both exact 103-label images are [not biplanar](../2026-12-07-two-port-ladder-reduction/README.md). Removing the supplemental crossings leaves a two-terminal skeleton with a local obstruction. The physical lifts and their literal modules remain valid.

Keep Agent A's [phase-local 101-label Ore ladder](../AI_AGENT_A_SEARCH_LOG.md). At one gate replace the old 11-label donor with the [literal hybrid guard-and-centre module](../2026-12-07-literal-hybrid-guard-centres/README.md) or its 88-edge variant. Keep the rest of the frame and all eight cross-gate contacts. Crossings whose old donor endpoint was removed acquire a new literal endpoint in the replacement body.

Each gate is checked against its own guard pair. If there were a nine-colouring, the guards' two hues are unavailable on the gate's covered labels, regardless of the hues used by any other gate. At the last gate, equal terminals would leave only six available hues for a seven-clique whose spokes jointly meet both terminals. The terminals therefore differ. Moving backwards restores each missing frame edge as a colour inequality, so the root both demands equality and receives inequality. Both images have a checked ten-word.

| Exact-ten image | Replaced gate (zero-based) | Physical lift | Actual module |
| --- | ---: | --- | --- |
| 103/592 | 2 | 121 labels, 300 + 292 edges | 17 labels, 44 + 44 edges |
| 103/593 | 3 | 120 labels, 305 + 288 edges | 17 labels, 44 + 45 edges |

Both literal lifts have proper nine-colourings. In each lift the verifier identifies a single set of actual vertices carrying the complete replacement module on its declared pages. Neither needs split guard or centre labels **within that module**. Both exact images also pass all induced Euler caps, leaving respectively 14 and 13 global Euler slots. Neither image has a verified full planar partition yet.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-hybrid-module-in-crossed-ladder/check.py research/ai-agent-b/2026-12-07-hybrid-module-in-crossed-ladder/control-*.json
