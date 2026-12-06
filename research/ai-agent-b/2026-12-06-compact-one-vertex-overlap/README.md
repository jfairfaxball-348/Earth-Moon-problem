# Two compact eleven-label donors overlapping at one vertex

Retain two induced copies of the [compact pentagon root](../2026-12-06-eleven-label-nine-critical-control/README.md) whose only common vertex is the port. The total order is 21. The biplanar edge budget allows at most 14 edges between their two private sets. Up to old automorphisms and exchange of the copies there are three port types: bank/bank, bank/rim and rim/rim.

Fix an old palette on each copy. Match the port colours, which are fixed. The other eight colours must be matched bijectively with no cross edge between paired classes. A failed extension either has a conflict of the fixed port colour on two private labels, or has a Hall rectangle of size $s$ by $9-s$ in the free colours. With fourteen edges only $s=1,2,7,8$ are possible. The replay imposes those failures on every pair of the five old palettes. It also checks the degree-nine floor from the [known order-twenty exclusion](https://rstation.ai/problems/earth_moon/papers/18/v2), the capacities of either donor plus one to three labels, every literal K9 with or without the port, and safe symmetry reductions.

In the bank/bank case we can additionally require exactly 14 cross edges. Delete the shared universal bank port. Each remaining body is $K_5\vee C_5$, with eight colours, and the same five choices for the singleton rim label. At at most thirteen edges, a matching can fail only by blocking a whole row or column. If no single vertex has weight (cross degree) at least eight, each body can pick a palette with no class of weight eight: its heavy rim pairs are pairwise intersecting because thirteen edges cannot support two disjoint ones, and form a triangle-free graph, so isolate their common endpoint. If a vertex $x$ has weight at least eight, every class of size at most two on the other body weighs at most seven, or two incidence sets would need to overlap in at least three edges. Isolate $x$ on its own side; the other classes then have weight at most five. The opposite 11-label donor plus $x$ has capacity 60, spends 50 old edges and an edge from $x$ to the shared port, so $x$ misses some private label there. Isolate that missed label's colour on the other side. The only possibly heavy class then misses a colour too.

## Replay

    python check.py /path/to/drat-trim

Requires python-sat. Use --case 5-5, --case 5-0, or --case 0-0 for one shape. These are scope checks for two fixed induced donors, not an order-21 theorem without those donors.
