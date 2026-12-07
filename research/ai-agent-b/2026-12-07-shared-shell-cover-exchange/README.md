# Share the cover contacts as well as the shell labels

[Agent A’s overlapping-shell construction](../AI_AGENT_A_SEARCH_LOG.md) shares two choice labels and one interior anchor. The marked nonedges are still three choices in each ten-label shell. A proper nine-colouring must repeat on one marked pair in each shell. The common eight-clique and its contacts force both repeats to use the same ninth hue, but every combination of repeated pairs meets a literal conflict edge.

A regulator neighbour can cover a marked pair in **both** overlapping shells. Choose the actual cover edges and sheet assignments together rather than leaving the two shell cover counts independent. The new routing uses **20 regulator contacts instead of 24**, keeping the complete shell shapes, every marked-pair coverage check, and three cross conflicts. The resulting **25-label exact-ten target has 132 edges** rather than 136, with minimum degree nine. Its **28-label, 132-edge** physical lift has disjoint planar pages **64 + 68** and an explicit proper nine-colouring.

No planar split of the new exact-ten target is claimed. Run `python check.py` with NetworkX installed to replay the overlapping-choice proof, the four-contact saving, and the complete literal pages.
