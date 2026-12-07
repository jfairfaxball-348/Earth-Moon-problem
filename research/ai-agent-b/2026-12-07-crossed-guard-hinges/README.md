# Crossed guard hinges with a three-donor palette

The two-donor exact-ten target has a [forced disk obstruction](disk-argument.md). The obstruction comes from putting all ten shared-leaf contacts on one sheet. The constructive response is to replace a second pair of actual host spokes with a third palette donor. Keep two *different* physical leaf edges as interfaces, rather than repeatedly expanding the same terminal pair.

The three-donor quotient has **43 vertices and 241 edges**. On ten host labels it replaces the four rectangle cross-edges and four more host spokes by virtual differences. Each donor is (K_6ee C_5): if a pair on a virtual edge were equal, their complementary contacts would forbid that colour at all donor vertices. Thus the ten host vertices all differ under a hypothetical proper nine-colouring. The recorded proper ten-colourings give matching upper bounds. The quotient clique number is eight.

Each recorded literal drawing has two verified planar sheets and admits nine colours. Every edge of the quotient has a physical preimage. The remaining identifications, labelled in the JSON, are not licensed by the nine-colouring proof; **neither these lifts nor their abstract quotients are certified ten-colour Earth–Moon witnesses**.

| Literal construction | Planar pages | Nine-colour equality profiles backed by full words |
|---|---:|---:|
| Different leaf edges, shared centre (centres 9, 9) | 119 + 122 | 7 |
| Same leaf edge, different centres (centres 9, 6) | 120 + 121 | 15 |
| Different leaf edges, different centres (centres 9, 6) | 119 + 122 | 15 |

## Design target for the two pages

Each of the three donor groups has a forest separator on its host interface, independently forbidding a completed triangulation of either original page. The paired completion budget is five edges, since the two maximal pages would have 246 edges. A single added edge cannot resolve all three forest cuts: it might meet two different donor blocks, but not three. If it stays in a host interface, adding that one edge cannot create a cycle there. So the split must be **121+120** (two and three completion edges).

With two completion edges on the denser sheet, each donor cut must be crossed. Spending both edges inside one forest interface could create a cycle there, but would leave the other cuts unhealed. This gives a constructive prescription:
- With **different star centres** on the two disjoint leaf edges, try two donor-to-donor hinges. Each joins the rectangular donor to the star donor that shares its two literal leaf vertices. The two new edges can triangulate two distinct quadrilaterals, rather than forcing one donor–host disk to carry all contacts.
- With a **shared star centre**, the union of all host interface vertices still induces a forest. At least one completion hinge must instead leave the three-donor union and enter the remaining host labels. Use the other hinge between two donors.

These are geometry recipes, not claimed completed pages.

## Agent A cross-check

[Agent A's independently constructed shared-donor targets](../AI_AGENT_A_SEARCH_LOG.md#7-december-2026--one-shared-donor-forces-all-missing-host-inequalities) allow the contact cover to vary at each donor vertex. I independently recovered the quotients of the published path, cycle and (K_{2,4}) lifts from the literal edge images. The path and cycle examples both attach their donor only through four marked host labels, inducing a forest in each exact quotient. Their 114/113 edges exceed the 21-vertex forest-cut bound of 112. The six host ports of the \(K_{2,4}\) target do contain a cycle, but a different separator closes it: remove host centres 0 and 1 and donor guards 18 and 20. These four vertices induce two disjoint edges, and the remaining donor and host are disconnected. The [general contact argument](disk-argument.md#one-donor-rectangles) also covers the reported \(K_{2,3}\) case. This leaves the physically verified lifts useful and shifts construction to wider overlaps or the separate odd-ring design.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-crossed-guard-hinges/check.py
```

The checker independently replays each planar layer and literal colouring, reconstructs the whole quotient from both guarded replacements, checks every recorded phase witness, and checks the literal separator and hinge endpoint structures.
