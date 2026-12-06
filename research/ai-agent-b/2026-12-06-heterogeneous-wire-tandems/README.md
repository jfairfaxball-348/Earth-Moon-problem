# Four-hue propagation and two independent sparse wires

These three literal two-page graphs all have full 9-cores and checked proper nine-colourings. Each new wire excludes a proper colouring of its entire source graph, not a palette already excluded by that source.

- [Four-hue path, 100 labels and 585 edges](four-hue-path.json). The five path lists are `{8}, {7,8}, {4,7}, {0,4}, {0}`. The successive forced colours are 8, 7, 4 and 0, leaving the last role with no available choice. Thus this path transfers between four different hues rather than alternating one common pair. Every path edge is essential to the displayed failure. All seven earlier banks still have separate deletion witnesses.
- [Two odd wires, 105 labels and 613 edges](two-odd-wires.json). Each of the two sparse banks has a separate, verified conditional two-colour obstruction while the other stays in place.
- [An odd wire and a path, 105 labels and 614 edges](odd-and-path.json). The cycle and the path each independently obstruct an actual exterior palette, with every edge in the relevant wire essential under its displayed lists.

The starting sparse mechanisms were supplied by [Agent A](../../AI_AGENT_A_SEARCH_LOG.md). The new roles use separate real face disks on each page. For paths, the transfer hues are selected **after** seeing what the actual disks can supply, so the construction is not restricted to a constant two-colour pair. None of these graphs certifies ten colours.

**Replay:** `python verify.py` checks both planar pages, the full core, all proper colourings and the finite list failures.
