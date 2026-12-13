# Six genuinely quiet ports and one real reserve around a native K8

Each of two three-site port groups jointly sees the entire same old K8. Each port has incident edges on just one sheet, and is isolated on the other; actual ownership is recorded. Both planar drawings have 23 and 22 edges. Their only port-to-port edge, 0–10, is the reserve.

With that edge released there are exactly **202** possible ordinary-nine partitions of the six port labels. Only two monochromatic groups of different colours are excluded: the K8 would have to avoid both colours, leaving at most seven. A common colour for both monochromatic groups is still possible, with an explicit full word. Restoring the actual reserve gives exactly **150** partitions; in particular it prevents both groups being monochromatic. The checker verifies all 203 possible partitions by their exact scope and replays a full ordinary-nine word for each admitted one.

The two groups come from an actual page-based separation of terminals in [the sparse disjoint NAND](../2026-12-13-sparse-disjoint-nand/README.md). The result allows one-sided physical mounting into other native palette constraints. It does not say that a chosen partner can force the two triples monochromatic in a planar assembly.

Run `python -S replay.py`. No change to the Earth–Moon lower bound.
