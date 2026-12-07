# Draw the root and thin relay on the actual labels

These are reusable local pieces for a frame that propagates a colour-equality requirement along arms. They are real two-page objects, not quotients.

- **Root, 10/43.** Delete one rim label from the literal [nine-colour control](../2026-12-06-eleven-label-nine-critical-control/README.md) and close the remaining rim path with an actual edge in a suitable page. The result is a six-clique joined to a four-cycle. Designate two of the six clique labels as guards; the other eight labels induce a clique with two disjoint edges absent.
- **Thin relay, 11/46.** Use another copy of the same root chart. Keep two guards and designate one terminal on a missing pair. Insert the second terminal into a real triangular face with both guards and the opposite label of that missing pair. The inserted terminal has one spoke into a fresh seven-label block, the other terminal has the other six spokes, and a different missing pair remains inside the fresh block.

Both local graphs have explicit eight-colourings and contain eight-cliques. The relay's colour use is conditional: if its two terminals agree in a seven-colouring of the unguarded piece, all seven fresh labels avoid that colour. Their only possible repeated colour is on the outgoing missing pair. The outgoing pair therefore agrees. A distinct terminal palette at a leaf would propagate a contradiction backwards.

The archive contains several labelled face placements, with replayable rotations and the faces that meet their ports. The leaf and full chain require separate geometric checks.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-literal-small-clique-relay-panels/check.py
