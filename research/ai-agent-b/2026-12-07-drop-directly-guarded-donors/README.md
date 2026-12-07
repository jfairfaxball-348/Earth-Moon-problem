# Remove the donors already guarded by direct contacts

In [Agent A's paired-centre frames](../AI_AGENT_A_SEARCH_LOG.md), some centres already touch the entire regulator clique. They avoid every regulator hue directly, so they need no donor for that purpose. If every centre assigned to a donor has direct coverage, remove the whole donor. When only some centres have direct coverage, keep the donor and only the contacts needed by the remaining centres and their regulator masks.

Both trimmed targets still need ten colours: all centres avoid the five regulator hues under a supposed nine-colouring. The frame on the centres is five-chromatic, by an edge joined to a pentagon in one case and by the explicit five-Ore step in the other. The retained ten-words certify exactness.

| Agent A’s original exact-ten image | New exact-ten image | New physical proper-nine drawing | Pages |
| --- | --- | --- | --- |
| 56 labels / 309 edges | **34 labels / 191 edges** | 42 labels / 191 edges | 96 + 95 |
| 69 labels / 388 edges | **47 labels / 264 edges** | 66 labels / 264 edges | 132 + 132 |

The first target becomes three-connected. The missing donor edges were removed from the existing planar drawings, not assumed drawable in a quotient. Both physical drawings still have nine-colourings. The exact 34-label image has a three-label separator {2, 5, 6} inducing just the edge 5–6. One global Euler slot would leave one page triangulated, but its separator induces a forest. Thus this precise 34-label image is not biplanar; its constructive continuation is the [one-packet route with three slots](../2026-12-07-one-packet-pole-rim/README.md). The exact 47-label image is still open.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-drop-directly-guarded-donors/check.py
