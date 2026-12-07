# Move four contacts without spending an edge

Start from [Agent A's paired-donor triangle frame](../AI_AGENT_A_SEARCH_LOG.md). Use four newly drawn contacts in place of four old ones. The total remains **170 edges** on the exact **32-label target**, but its vertex connectivity rises from two to three. In particular, added edge **7–24** crosses the old separator {6, 9}. The target has a literal proper ten-word and an independently verified DRAT refutation of nine.

The archived **37-label actual drawing** contains every target-edge image once and still has a proper nine-colouring. The checker verifies the two real page embeddings, exact changes, new connectivity, projection and the CNF. The compressed proof is split into file chunks; the checker reassembles it automatically. No two-page split of the exact-ten image is asserted.

    python -m pip install networkx
    python check.py --drat-trim /path/to/drat-trim
