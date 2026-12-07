# The backbone must expose both regulator apertures

The two [23-label one-packet targets](../2026-12-07-two-pole-sewing/README.md) have a 12-label, 59-edge backbone. Its two pages would have 30 and 29 edges. Both are connected; the first is triangulated, and the second has exactly one quadrilateral face. The regulator (r) is nonadjacent to both chosen centres (x,y); the only backbone edge among these three labels is (xy). Thus (r) cannot share a face with either centre on the triangulated page, and it can share a face with **at most one** of them on the other page. A quadrilateral containing all three would need at least two of their mutual edges.

Choose the centre that never shares a backbone face with (r). On either page a path from it to (r) through donor vertices would have to be inside one face of the restricted backbone. There can be no such path. Identify these two ports in the donor-only subgraph, separately in each planar page: in each page this joins two different connected components and is planar. The result has 12 labels and **61 edges**: the donor's 50 edges plus one universal label seeing all 11 donor labels. That exceeds the two-page cap of 60. This rules out both precise 23-label images. The archived literal backbone shows the obstruction is not merely an inability to draw the frame.

## Give the two apertures room with an Ore frame

Use a seven- or eight-Ore frame from one page-wise splice of two cliques. Put one filter centre in the old common clique, and the other in the fresh clique. The regulator has only three or two labels, respectively. All other centres retain direct regulator coverage. As before, both filter centres see the same three donor labels, and their missing regulator sees the other eight.

Under nine colours every centre must avoid the entire regulator. The Ore frame needs (k) colours, not (k-1): after deleting the initial edge its endpoints must agree in any ((k-1))-word, leaving too few hues for the fresh (K_{k-1}). This gives exact ten with the explicit upper words. One version adds a real edge between the chosen centres without changing the argument.

| New exact-ten target | Backbone | Actual proper-nine drawing | Pages |
| --- | --- | --- | --- |
| 27 labels / 145 edges | 16 labels / 81 edges | 38 labels / 145 edges | 73 + 72 |
| 27 labels / 146 edges, with centre chord | 16 labels / 82 edges | 38 labels / 146 edges | 74 + 72 |
| 28 labels / 148 edges | 17 labels / 84 edges | 38 labels / 148 edges | 76 + 72 |

Each backbone has at least two Euler slots, so the single-quadrilateral obstruction no longer applies. The larger physical drawings still admit nine colours; their exact-ten targets do not yet have a certified split.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-backbone-apertures-and-ore-windows/check.py
