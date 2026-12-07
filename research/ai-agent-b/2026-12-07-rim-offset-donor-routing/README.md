# Move the donor overlap from the clique to the rim

[Agent A's 04:47 overlapping donors](../AI_AGENT_A_SEARCH_LOG.md) use two nine-colour bodies. They share a five-clique and the entire pentagon, with a different sixth clique label on each side. This donor union is the compact 12-label, 60-edge equal-port graph from the [two-wing rule](../2026-12-07-two-wing-equality-routing/README.md). The 13-label lift of that subgraph, recovered from A's crossed drawing, really does have two planar pages and a proper nine-colouring. The identified graph does not.

**Pentagon link budget.** For each rim edge choose another disjoint rim edge. The two corresponding seven-cliques, each consisting of its rim edge and the five common anchors, give two full wings. The two-wing phase rule puts the two contacts from one port to that rim edge on one page, and the other port's contacts on the other page. Propagate along the rim: one port sees all five rim labels on the first page and the other port sees all five on the second.

There are 60 edges, so both pages on 12 labels would be triangulations. The inactive port has no rim neighbours and needs at least three anchor neighbours; the same port has at most two anchor neighbours on the other page. The link cycle around each active port must therefore use at least three original rim edges: a cycle with five rim vertices and at most two anchor vertices has at least (5-2) rim-to-rim edges. The two links would use at least six distinct rim edges, but there are only five. Thus all three exact targets in that A entry contain a non-biplanar subgraph (**71/412**, **36/203**, **36/204**). This does not affect the verified larger drawings or their colour words.

**Replacement.** Keep the full six-clique shared and duplicate one rim position. Each regulator still has its own complete six-clique joined to a pentagon, and the two pentagons now share a four-vertex path. This uses **58 rather than 60 donor edges on the same 12 labels**, and does not require the duplicated positions to agree in nine colours. The guard rule only needs each separate nine-colour body. A second design keeps the rim shared and uses two distinct clique labels on each side instead of one, increasing the number of shared routes.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-rim-offset-donor-routing/check.py
