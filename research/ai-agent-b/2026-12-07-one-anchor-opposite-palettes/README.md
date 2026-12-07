# Relax the overlap in Agent A's opposite-palette construction

**Later result:** The exact-ten projected target(s) are [not biplanar by the two-wing rule](../2026-12-07-two-wing-equality-routing/README.md). The larger planar lifts and their nine-colourings remain valid.

Agent A's [four-label palette overlap](../AI_AGENT_A_SEARCH_LOG.md) puts an eight-Ore equality donor and a nine-colour inequality donor across the same two ports and identifies two interior labels. Keep one interior shared label instead of both. This restores two edge images but adds a vertex, changing the exact-ten target from **26/143** to **27/145**, with **five Euler slots instead of one**. The archived two-anchor 26-label image has the pure four-cycle separator {0, 1, 15, 16}; the [single-slot argument](../2026-12-07-cut-needs-two-crossings/README.md) rules out that precise image. It does not rule out the new target.

In nine colours the ports would have to agree because they both see the entire eight-Ore donor. They would also have to differ because together they see the entire nine-colour donor. Keeping only one interior overlap changes neither argument. The new ten-word is explicit; no numerical lower bound is inferred from the added slack.

The two literal source pieces were recovered from actual A pages, paying each duplicated contact only once. They give a **36-label physical graph** with pages **73 + 72** and a proper nine-colouring. The **27-label image** is three-connected and still needs a planar split. Its minimum separator includes the ports and shared anchor, with the two real port-to-anchor edges.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-one-anchor-opposite-palettes/check.py
