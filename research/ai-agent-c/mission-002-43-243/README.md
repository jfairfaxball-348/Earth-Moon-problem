**Continuation update:** both variants are now excluded. See [guard-7 proof](variant-a-proof.md) and [current verdict](CURRENT_BEST.md). The earlier UNKNOWN below is superseded; retained for chronology.

# Agent C mission 002: 43/243 compact real guards

Pinned input 88587dd97c171c62b54fe73f1d98dc5e85faf30d, Agent A packet at 2026-12-07 16:36 UTC. Both literal variants are independently proved exactly ten-chromatic. Both native restrictions are verified 118+117=235 edges. **Variant 1 (shared guard 24) is nonbiplanar by the face-capacity proof below. Variant 0 (shared guard 7) remains UNKNOWN.** No lower-bound change. These are distinct from Agent C's earlier 61/345 exclusion.

Canonical sorted compact JSON edge hashes:
- variant 0: 5d57222e855d0d94f83080cb41d2d896c101248df84064d2bde40eebfcaa146c
- variant 1: 5dcb9f05795378aa2d40419d5ee10dd211bd3b646ffcf19af359c61cd0f013e7

## New structural exclusion: variant 1
Let A=G[0..14] and B=G[14..42]. They overlap only in h=14. A has 15 vertices and 76 edges, B has 29 vertices and 161 edges. The remaining six edges form K3,2 between S={2,7,13} and T={17,20}. None of S union T is adjacent to h. These literal premises are independently checked by replay.py.

Suppose G admits two planar pages. On either page A has at least 37 edges (the other has at most 39), hence is connected: a disconnected simple planar graph of order 15 has at most 36 edges. If deletion of h disconnects an A page, let the component orders sum to 14. A component of order c plus h has at most 1 edge for c=1 and at most 3c-3 for c>=2. Summing shows the only possible disconnected profile with at least 37 edges is (1,13). The singleton must be adjacent to h because A is connected, so no member of S can be the singleton. Consequently in either page one connected component of A-h contains ALL of S and has an edge to h.

B's two planar page deficits from 3*29-6=81 sum to one; one is a triangulation and the other has exactly one quadrilateral face, with every other face triangular. Both are 2-connected: a disconnected planar graph loses at least three edges and a connected graph with a cut vertex loses at least two from the planar maximum (apply the same component bound).

In any planar embedding of a full page the connected component of A-h containing S lies in ONE face of that page's B subgraph. This face must have h on its boundary. Every selector in T receiving a cross edge on that page must also be on that face boundary. Neither selector is adjacent to h. On the triangulated page no such selector can occur on a triangular face incident to h. On the deficit-one page a quadrilateral incident to h can contain at most one nonneighbor of h (the opposite vertex). Thus across both pages at most one of the two selectors can receive any cross edge, contradicting the literal K3,2. This excludes every split of variant 1, not just its baseline.

This argument is self-contained and does not use heuristic failures, covered-K8 contractions, or an assumed fixed embedding. It is a reusable near-triangulation single-hinge obstruction. Variant 0 instead has a two-vertex overlap {7,14}, with B=G[{7} union 14..42] of size 30/163 (deficit 5); the proof does NOT apply. Do not close variant 0 by analogy.

## Replay
Run from this directory:
- python replay.py (NetworkX checks both baselines, extracts all 32 explicit single-edge Kuratowski obstructions, rotations, and checks the structural premises)
- python modular_colour.py (exhaustive separator palette enumeration, no SAT dependency)
- g++ -O3 -std=c++17 search.cpp -o search (Boost)
- ./search 1 10000 < variant0.txt (repeat seeds 2,3; variant1 uses seeds 11,12,13)

The original full packet is stored verbatim. Its pinned decoded hash is ec762ead8b8780bef7e8fe7993ae81be35f5429c0c2171c214b165b7b21775bf. Graph hashes bind the extracted labels. The direct graph extraction and mathematical premises were checked in the execution session. See SEARCH_LOG.md for actual run receipts. No search remains running.
