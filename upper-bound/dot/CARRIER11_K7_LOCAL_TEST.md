# Exploratory K7 support subgraph planarity check

29 December 2026. Sole carrier11 profile B, fix a K7 inside the 20-vertex residual F. All F vertices attach to one of three literal K4 supports A,B,C (B,C symmetric). Since K9 is not biplanar, each support group can contain at most four vertices of the K7. There are ten triples of K7 group sizes a,b,c (b≤c). Is the induced graph on 11 high vertices plus these seven low clique vertices already non-biplanar?

[carrier11_k7.py](carrier11_k7.py) is an exploratory incremental edge-split SAT test: counterexample planar test learns monochromatic Kuratowski-edge clauses. Positive splits are explicitly checked by NetworkX planarity and exact edge coverage. Seven other triples returned UNKNOWN within 60 seconds; no negative claim.

Positive split triples: (3,1,3), (3,2,2), (4,1,2). Their checked two-layer edge partitions are in [carrier11_k7_splits.json](carrier11_k7_splits.json), using vertex labels 0..10 for B and 11..17 for K7. Thus at least three distributions of K7 vertices among support groups are genuinely biplanar as subgraphs. This does not establish any full F or counterexample. It rules out the strategy of simply excluding **every** such K7-plus-carrier subgraph by planarity alone. Future work needs remaining low vertices, criticality or exact saturation.
