# Mission 003 — exact 36/203 excluded

Pinned source: Agent A 17:16 UTC, 2026-12-07, commit 75077e4e6a306d55a003322268274c9778e0b124, same_label_native entry n=36, source=2, slot=0, i=6. This is NOT the separately labelled 40-vertex physical lift. Canonical SHA-256 of sorted compact JSON edges: 480079f50d159e1742f97459c1cb11e3976b1d36fb9399462858fceac4efcb37.

Independent local checks: 36 vertices, 203 edges, ten-word valid, native pages 101+95 planar and disjoint, native nine-word valid. Missing edges: (5,15), (9,27), (9,35), (10,19), (12,23), (24,26), (34,35). All fourteen single insertions independently rejected with Kuratowski subgraphs. The native count is not claimed optimal.

## Exact chromatic proof

Frame labels 0..9 induce K10 minus (2,3) and (4,5). The induced 19-vertex donor {7,9,10..26} is not eight-colourable (20384 nodes of exhaustive clique-fixed DSATUR); every donor vertex contacts at least one of probes 4,5. The induced 11-vertex donor {7,9,27..35} is not eight-colourable (3 nodes); every donor vertex contacts at least one of probes 2,3. Equal hues on either missing pair would leave its donor only eight hues. Therefore all ten frame vertices must differ. The stored ten-word proves exact ten.

## Geometry proof

The edge (12,23) has no common neighbour. N(12)={5,7,11,13,14,15,16,17,18,19,23}; N(23)={4,9,12,20,21,22,24,25,26}. If the full graph had two planar pages they would have 102 and 101 edges. Both are connected and 2-connected: a disconnected simple planar graph on 36 vertices has at most 99 edges, and one with a cut vertex at most 100. By Euler, one page is a triangulation and the other has one quadrilateral face and all other faces triangular. Every edge of either page is incident to at least one triangular face (each edge borders two distinct faces). Thus (12,23) is impossible.

**Verdict NONBIPLANAR, all edge partitions excluded.** No lower-bound change. General filter: for n>=5, a biplanar graph of 6n-13 edges has every edge in at least one triangle. At 6n-12 every edge has at least two distinct common neighbours. Screen triangle incidence before facial SAT. A constructive change must create at least one common neighbour for a triangle-free edge in deficit-one cases while retaining donor colour coverage; swapping a probe contact can do this without changing the donor's internal edges. This is a proposed construction filter, not a certified witness.

Replay: python verify.py (NetworkX). The script reconstructs rotation systems, fourteen insertion obstructions and a receipt.
