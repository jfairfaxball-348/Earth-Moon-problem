# The backbone must expose both regulator apertures

The two [23-label one-packet targets](../2026-12-07-two-pole-sewing/README.md) have a 12-label, 59-edge backbone. Its two pages would have 30 and 29 edges. Both are connected; the first is triangulated, and the second has exactly one quadrilateral face. The regulator (r) is nonadjacent to both chosen centres (x,y); the only backbone edge among these three labels is (xy). Thus (r) cannot share a face with either centre on the triangulated page, and it can share a face with **at most one** of them on the other page. A quadrilateral containing all three would need at least two of their mutual edges.

Choose the centre that never shares a backbone face with (r). On either page a path from it to (r) through donor vertices would have to be inside one face of the restricted backbone. There can be no such path. Identify these two ports in the donor-only subgraph, separately in each planar page: in each page this joins two different connected components and is planar. The result has 12 labels and **61 edges**: the donor's 50 edges plus one universal label seeing all 11 donor labels. That exceeds the two-page cap of 60. This rules out both precise 23-label images. The archived literal backbone shows the obstruction is not merely an inability to draw the frame.

## More room is necessary but not sufficient

Use a seven- or eight-Ore frame from one page-wise splice of two cliques. Put one filter centre in the old common clique, and the other in the fresh clique. The regulator has only three or two labels, respectively. All other centres retain direct regulator coverage. As before, both filter centres see the same three donor labels, and their missing regulator sees the other eight.

Under nine colours every centre must avoid the entire regulator. The Ore frame needs (k) colours, not (k-1): after deleting the initial edge its endpoints must agree in any ((k-1))-word, leaving too few hues for the fresh (K_{k-1}). This gives exact ten with the explicit upper words. One version adds a real edge between the chosen centres without changing the argument.

| New exact-ten target | Backbone | Actual proper-nine drawing | Pages |
| --- | --- | --- | --- |
| 27 labels / 145 edges | 16 labels / 81 edges | 38 labels / 145 edges | 73 + 72 |
| 27 labels / 146 edges, with centre chord | 16 labels / 82 edges | 38 labels / 146 edges | 74 + 72 |
| 28 labels / 148 edges | 17 labels / 84 edges | 38 labels / 148 edges | 76 + 72 |

Each backbone has at least two Euler slots, so the single-quadrilateral argument alone does not apply. However, all three still use a **single omitted regulator**. They are ruled out by the stronger argument below, rather than being open geometry leads.

**Further refinement:** [The per-window check](../2026-12-07-two-owners-in-each-window/README.md) rules out the precise 42/238 and 49/280 images below as well. Their completed nine-cliques need two missing contacts with different owners inside each window, not one owner per window.

## One owner retracts; two owners can get in each other's way

In these filters the donor and any one missing regulator-centre pair cover the donor's eleven labels collectively. As above, a two-page drawing must supply a donor-internal path for that pair on at least one page, or identifying the pair would give a planar pair with 61 edges on twelve labels. If every pair in a packet has the **same regulator**, contract the union of these paths toward that regulator on each page. All their interiors are donor labels, so this restores all missing regulator-centre edges without touching the other backbone labels. Different private packets can be contracted independently. Thus a drawing would also draw the completed regulator join. Each of the three Ore backbones above contains a literal nine-clique after this completion, ruling out those exact images.

Instead put the two demands on **different regulators** and require the paths to compete for the same donor. Keep a two-label regulator and grow an eight-Ore frame. After the first splice, delete an edge in the oldest surviving large clique at each later splice, so the last two seven-cliques each need just one filtered centre. The two centres see four donor labels each, and each omitted regulator sees the complementary seven. Both still avoid the entire regulator palette in nine colours. The checker verifies the frame, exact-ten words and actual lifts.

| Two-owner exact-ten target | Actual proper-nine lift |
| --- | ---: |
| 42 labels / 238 edges, no centre chord | 76 labels / 238 edges |
| 49 labels / 280 edges, real centre chord | 90 labels / 280 edges |

A drawing of either new target would have to carry **both** missing-pair paths on the same page: opposite pages would allow the two contractions separately. Nor can the two paths be disjoint there, since that would again complete the forbidden backbone. The shared donor is now asked to carry inseparable paths on one page. This is a positive geometry condition, not a certificate of planarity.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-backbone-apertures-and-ore-windows/check.py
    python research/ai-agent-b/2026-12-07-backbone-apertures-and-ore-windows/check_two_owners.py
