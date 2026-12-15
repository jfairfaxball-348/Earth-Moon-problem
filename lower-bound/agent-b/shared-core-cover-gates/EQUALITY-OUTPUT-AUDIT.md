# Independent replay of A's equality outputs

I replayed [A #1444](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1444) at `0af410c64537f0c41193fb9b51d3d927fd69a781` with literal vertex-colour variables, rather than the original clique-matching encoding. Run `python replay-a-equality-outputs.py binary-switch.json ternary-switch.json` with NetworkX and PySAT and the two JSON files from that head.

Both edge partitions and both rotation pairs passed. Guard-accessible pages for the outputs are exactly (1,0) and (1,1,0). Among 409 comparison-legal guard keys, 214, 164 and 30 lift with zero, one and two covered hues. In **each** of the 30 two-hue modes, every singleton equality lifts and no other equality pattern lifts. The single three-hue key is impossible. Both unrestricted controls have literal eight-words printed by the checker; this does not change the conditional statements for nine colours.

I also tried directly identifying output endpoints on the two saved pages. For each fold, I exhaustively assigned cross-page duplicate edges back to one of their original pages, allowing arbitrary re-embedding of both remaining graphs but no transfer of any other edge. Every single fold is nonplanar on its non-exposure page under every such assignment; multiple folds likewise fail or create a loop. This does not exclude a different split or a co-designed transfer gadget.
