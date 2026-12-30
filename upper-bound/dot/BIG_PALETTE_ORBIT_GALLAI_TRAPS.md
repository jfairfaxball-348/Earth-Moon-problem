# Arbitrary-H one-big-palette orbit: large-side access or true Gallai trap

30 Dec 2026. Generalization of exact combined residual lock mobility without assuming H4 or a high-free big side. Fix any high precoloring from a one-defect coloring obtained by deleting a degree11 root. Split eleven labels into one large palette A of size r=11-p and p>=2 singleton labels. Minimize q then Phi, then nonsingleton deletion cost. q=1 and it lies in a singleton by LEXICOGRAPHIC_ONE_DEFECT_REACHABILITY. All singleton low degrees <=1, big side properly list-colorable with low degree <=r+1 (possible overloads anticomplete to reachable critical lows).

Hold A and all high labels fixed. Explore only zero-cost critical switches among singleton palettes; same-palette deletion-marker changes also allowed. If some attainable critical low v in singletons has d_A(v)=r, its zero switch into A is available (q remains1, creating a critical deletion in actual big-side lists). This is the **big-side access** alternative; no claim that it immediately repairs.

Otherwise every critical low reached in singleton-only orbit has its UNIQUE forbidden palette A, thus original d12, d_A=r+1 and exactly one neighbor in EACH singleton label. All other singleton destinations zero. As usual any low neighbor in other singleton palette becomes critical after switching; same-palette low neighbor already critical. Consequently entire connected low component D of the induced union of singleton sides containing original sole defect is reachable (and all reachable vertices remain within D for these switches). Every v in D has full original degree12, total residual degree p, and same high neighbors of these labels all distinct (at most one each). Since A fixed, combined p-label lists have exact size |L_D(v)|=d_D(v).

If D were L_D-colorable, recolor it properly across those singleton labels, leaving A and all other low components and high labels fixed. Entire G colors, contrary hypothesis. Thus D is a true canonical bad degree-list Gallai tree, not merely a stalled local move.

In particular:
- p=2,r=9: D is an odd cycle all-low (no high neighbor among two singleton labels), or a path (possibly singleton) whose endpoint high labels prevent 2-list extension. Every vertex of D has exactly10 A-neighbors. A can contain arbitrarily high original vertices; no BK maximum-degree inference.
- p=3,r=8: D subcubic Gallai, blocks edges/triangles/odd cycles, full residual degree3 with high boundary, all vertices have exactly9 A-neighbors.
- p=4,r=7: D degree4 Gallai, each vertex8 A-neighbors; if H4 and A high-free, previous batch repair route applies when A actually cap7, otherwise overload-aware board needed.
- larger p yields smaller forbidden palette, potentially better planar boundary activation.

This is an ALL-ORDER dichotomy for arbitrary high graph and actual one-deletion state. Neither branch is proved impossible. The key next issue is exploit the big-side critical deletion in first branch (which may allow many low neighbors to become critical), or pay the true Gallai trap in second branch using actual lists/high boundary constraints. No universal bound improvement.
