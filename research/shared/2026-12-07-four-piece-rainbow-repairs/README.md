# Four-piece singleton: exact collisions and page-repair pruning

Owner-approved shared checkpoint. Pinned Agent A construction: cb7092880fd2a93cf5ae5474c5f241e505a0ab9d; Agent B parent: 0e279091c6f48653573d5a981df24515019e99eb; lean successor: 9ad37b278f9607f8fdf0f9bf124eed5193c73a95. pages.json copies the pinned labelled pages, applying A's two cuts and nine spokes to the original parent. The compressed colour-words.b64 holds the 48 literal parent collision certificates and four envelope words from the approved local investigation, indexed by label (colours 0–8). SHA-256 of decompressed JSON is checked by verify.py.

Both modified 100-vertex parents admit all 24 missing pair collisions on N={33,38,48,49,54,63,72,90,97}. In particular (48,49), (48,63), (63,72), (72,90) are SAT. A has 101 vertices and 567 edges; B has 101 and 585.

Let H be the board with its original page assignment and U the union of absent edges individually insertable into either original page, including edges incident with 100. Any fixed-page augmentation is a subgraph of H+U. A has 42 distinct insertions (18+24); B has nine (7+3, one overlap). The envelope colourings establish that every such augmentation is nine-colourable. No direct missing neighbour edge is individually insertable.

Let R be the set of distinct missing neighbour edges insertable after deleting one original edge on the same page. Both boards have seven legal exchanges, six distinct new edges. Four exchanges on A remove a singleton spoke. H+(U union R) admits nine colours on both boards. The three degree-nine-preserving direct swaps cannot solve the problem.

## Arbitrary single-parent-edge exchange on A

Retain all nine spokes. Permit one deletion of an old parent edge and one insertion of an absent old-label edge on that same page, plus feasible additions from U (even from U union R). Let w be the repair envelope word. If the new edge is nonmonochromatic under w, it colours the final graph. Otherwise the insertion is one of 594 absent old-label pairs. For each page, add the edge and extract a Kuratowski obstruction. Any single deletion repairing planarity must hit that obstruction; enumerate its original non-spoke edges and test each. Exactly 65+53 legal conflicting swaps yield 71 distinct inserted edges F. A second word colours the 686-edge envelope H+(U union R union F). Hence every graph in this one-swap class is nine-colourable. This is a scoped exclusion, not a universal result.

## Replay and next construction

Run python verify.py (Python 3, NetworkX, g++ and Boost Graph headers). It recomputes geometric coverage, verifies positive planarity tests with NetworkX and checks every collision and envelope word directly. This compact deposit preserves the proof-critical colour certificates from the approved local package. The original also contained redundant per-swap colourings, experimental generators and exploratory iterative logs; these are not included in this compact deposit. The compact verifier recomputes the geometric lists instead of storing them.

Four exploratory witness-cut rounds accumulated 50,34,32,33 new edges with SAT envelopes; subsequent computation was capped. This is not a multi-swap closure. The next positive construction must change several edges together, move old edges between pages, or redesign the singleton's contacts. B's hinge donors may provide a less congested attachment. No ten-colour witness; lower bound remains 9.
