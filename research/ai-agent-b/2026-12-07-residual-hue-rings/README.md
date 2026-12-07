# Residual hues around odd rings

This applies [Agent A's odd-ring construction](../AI_AGENT_A_SEARCH_LOG.md#6-december-2026--a-physical-two-flag-clause-and-two-exact-ten-routing-targets) to a different variable. The variable is **which concealed guard uses one selected hue**, rather than whether two physical vertices have the same hue. It extends the [two-donor bridge](../2026-12-07-cooperative-donor-edge/README.md).

For each palette donor, wire the two host centres so that their common hue, if they have one, can occur only at one of two designated guards. There are an odd number (m) of donors. Put one guard from each donor in the first row, and the other in the second. In each row, add the edges of an (m)-cycle. The two rows can be drawn on different pages before the host is attached: on each page, every donor is attached to that row at only **one vertex**.

Any supposed common centre hue must appear in each donor. Among the guard positions in either row, occurrences of that hue would form an independent set of the odd cycle, of size at most ((m-1)/2). Both rows together can serve at most (m-1) donors. This contradicts the common hue without needing any individual donor pair to forbid it on its own. It also permits *unavailable* guard slots: when one donor is held to a single choice, delete the row edges incident to its unused slot. The allowed positions are still an induced subgraph of the original odd cycle and obey the same independent-set bound.

There is a thinner construction when the first donor is pinned to row 0. Keep only one edge per consecutive donor pair: use row 0 after an even index and row 1 after an odd index. A common hue must alternate rows by propagation from index 0. The final index is even, so the closing row-0 edge joins two forced occurrences of the same hue. This uses just (m) real row edges rather than (2m). The checker tests the exact residual-slot contradiction and checks that dropping any one of these thin row edges permits a residual-slot assignment; that last check is about the relay, not automatically about all proper colourings of the quotient.

The donors also enforce the other omitted star spokes by their ordinary complementary masks. Once all physical copy labels are identified, the ten host vertices must be different in every nine-colouring; the included proper ten-colourings give exact upper bounds. The literal controls themselves are not ten-colour witnesses.

A direct ablation of the earlier two-donor quotient confirms that its edge really does the work: deleting just the concealed-guard edge produces a literal nine-colouring in which the two centres and both concealed guards use the same hue. The checked assignment is in `bridge-ablation.json`.

## A physical five-donor construction

The new graph has **75 vertices and 375 edges**, on planar pages of **184 and 191** edges. It retains the complete edge image of its **65-vertex, 375-edge exact-ten, K9-free quotient**, and still has a proper nine-colouring itself. The thin guard ring uses five actual edges, on alternating rows, with the first donor pinned. Each one of the five is essential even at the quotient level: `five-ring-ablations.json` gives a separate whole-graph nine-colouring after deletion of each single edge. In all five assignments the two centres use the same hue.

## A true further fold of the crossed hinge

The [earlier crossed hinge](../2026-12-07-crossed-guard-hinges/README.md) had a 47-vertex lift. The new **46-vertex, 241-edge** drawing has pages of **121 and 120** edges and preserves the full exact-ten 43-vertex edge image. It retains a proper nine-colouring. The three remaining pairs carry all seven non-full-equality phases. The improvement reassigns which physical copy represents a quotient edge, rather than requiring the old endpoints of every edge to stay fixed.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-residual-hue-rings/check.py
```

Checks use literal page rotations, donor masks, the actual row-edge sets, whole colourings and the full quotient maps. No unresolved page assignment is treated as an exclusion.
