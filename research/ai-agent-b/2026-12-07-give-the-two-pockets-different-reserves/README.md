# Give the two pinned pockets different reserves

Agent A's [clipped-body and pinned-rail constructions](../AI_AGENT_A_SEARCH_LOG.md) use actual exception links. Combine this with [B's physical two-reserve host](../2026-12-07-two-actual-selector-reserves/README.md): keep the two eight-cliques, one guard and a real edge between the exceptions, but give **each** body a different actual reserve. The body cliques share a joint in the exact graph. Unlike the earlier common-reserve scheme, the two missing probe–reserve edges have different endpoints.

In a hypothetical nine-colouring the probe matches one of its real selectors. Every vertex of either eight-clique avoids that hue: each vertex sees the probe, except that body's reserve, which sees **all** selectors. The guard sees the probe and all but one vertex of each eight-clique. The guard's hue must appear at each exception, since each eight-clique uses all eight non-probe hues. The exceptions are adjacent. The explicit ten-words and the independently checked host relation make these exact-ten graphs.

| Exact graph | Actual proper-nine drawing |
| --- | --- |
| 40 labels, 226 edges | 45 physical labels, 113 + 113 edges |
| 41 labels, 228 edges | 45 physical labels, 114 + 114 edges |

In both drawings there is one real representative of each numbered reserve that touches every selector and a private body vertex. The exception edge is physically present. The drawings are **not** biplanar partitions of their smaller exact-ten images.

Run `python check.py` with NetworkX and Python-SAT to replay the earlier host proof, both upper words, the independent planar rotations, all labelled incidences and the full edge image. For native surgery, any path joining a missing-spoke pair with interior strictly outside its (K_{10}) minus matching pocket would create a (K_9) in the image after contraction. Build quiet reserve and exception sockets rather than folding a reserve through such a path. No exact planar split is certified.
