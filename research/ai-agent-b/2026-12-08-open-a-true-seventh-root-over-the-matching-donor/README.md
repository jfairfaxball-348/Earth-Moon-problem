# Open a true seventh root over the matching donor

The [six-root clique construction](../2026-12-08-seat-two-four-root-cliques-on-the-same-real-edge/README.md) now grows a real **K7** on the same 17-vertex rank-nine donor. The graph has **24 vertices, 132 edges and two literal 66-edge planar layers**. All donor edges are retained, and the seven root degrees are 9, 16, 9, 10, 9, 9, 9.

The new root is seated using actual boundary regions, with old contacts moved as needed to make room. The verified layout permits 28,972 of 35,616 donor matching partitions, compared with 32,160 in the six-root source. This is a comparison of counts, not an inclusion claim. The [specially colour-optimized four-root layout](../2026-12-08-score-drawn-fans-by-the-matching-partitions-they-block/README.md) still rejects more than either; larger cliques remain a geometric option rather than a guarantee of stronger colour pressure.

The graph has an explicit proper nine-colouring. Run `python verify.py` for the donor graph, the rotations, every matching partition, and the exact root degrees. This is not a ten-colour witness.
