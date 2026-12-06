# Eight-port cap template for a weighted lower-bound build

Two pieces of the construction are now explicit, but **their common embedding is not**:

1. Starting from [Agent A's seven-port cap](../../AI_AGENT_A_SEARCH_LOG.md), the included **eight-port** template places a complete triangle of new bank labels adjacent to all eight ports. Its 27 edges are split across two planar disks. A virtual rim cycle and a virtual fan certify the cyclic order of the ports; neither contributes edges to the cap.
2. In the [37-label weighted control](../2026-12-06-weighted-pocket-synthesis/README.md), the eight identified host labels in the receipt meet **all 86** independent sets of weight exactly three. The host has total weight 25, and no independent set weighs more than three.

If we place the cap onto such a transversal **while preserving the host's weight cap**, adding unit weight at each bank vertex gives total weight **28** with the same cap three. An independent set contains at most one bank vertex. If it contains one, its old vertices miss all eight ports and so weigh at most two. Thus the assembled graph would need at least ten colours. The checked pieces are practical inputs for a three-face installation, not a witness.

The sampled two-disk host openings did not expose a compatible shared transversal. The positive geometry target is to distribute that transversal over different faces and bank components, without destroying any of the old weight blockers.

    python -m pip install networkx python-sat
    python check.py
