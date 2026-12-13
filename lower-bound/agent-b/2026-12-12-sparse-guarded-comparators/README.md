# Compact guarded comparisons with genuinely separate observed edges

Two **12/46** native graphs compare the palettes of actual disjoint edges (0,1) and (2,3). Vertices 5–11 are one real K7; guard 4 touches every private site and both endpoints of edge (0,1). Every private site sees the guard and exactly one whole observed edge, in a 2/5 split. The guard's colour is outside the first observed palette. The comparison is exact: with the marked private edge present, an ordinary nine-colouring is possible exactly when the two observed unordered colour pairs differ. Without that edge all five-port patterns consistent with the actual old edges extend. Both versions use an actual drawable reserve. The second moves nearly all observed-edge contacts to opposite pages, but has one real leaked spoke in addition to a guard detour.

## A design constraint, not a failed partial split

Neither unconditional layout can have all its active observed ports cofacial on each page, in *any* re-embedding of the same pair. In fact suppose a common test apex could be attached to the four observed ports on each layer, putting any inactive labels in the same face. In each augmented planar layer contract the apex fan to a single vertex. The four observed ports collectively hit every vertex of the K8 made by the seven private vertices and the universal guard. Thus the resulting simple union contains a K9, which is not biplanar. This argument also rules out such two-disk attachments after changing edge ownership, for the same labelled adjacency. The existing standalone rotations don't contradict this: they do not put the four ports simultaneously on the required faces.

## A conditional escape with actual opposite supports

There are also native **12/41** and **12/42** rank-six clique comparators. The entire first observed edge and all of its private contacts live on one sheet; both its labels are isolated on the opposite sheet. The entire second edge and its contacts live on the other. Replace the universal single guard by two actual guard vertices; the 42-edge version includes their edge.

These versions remove exactly two normalized six-port patterns when their marked edge returns. The exact condition is that the observed edge palettes are equal **and** the two guard hues are distinct and outside that palette. Each private site's list has at least five colours. Hall can fail for K6 only when all six lists are the same five-set. This condition explains both the strong guarded comparison and an ordinary escape when guard colours are free.

This separates the geometric difficulty from the palette need: both observed edges can now be docked into suitably owned real host edges, but a productive mount must also couple the guard colours without reverting to the obstructed universal-guard geometry. No graph here raises the lower bound.

Run `python -S verify.py` for all rotations, held-edge words, and exact partition tests.

The pure single-guard route also has a separate scoped exclusion. If *all* seven guard spokes and one whole observed bank are on page 0, that bank has at most two private vertices (otherwise those private vertices, the guard and two endpoints give a K3,3). The private graph on page 0 has at most eleven edges by the planar bound with its universal guard. Page 1 has only nine active sites and needs at least 25 minus twice the size of the first bank in edges. Thus the bank must have size two and exactly eleven private edges must lie on page 0. `python -S verify_pure_guard.py` exhausts precisely those 352,716 edge assignments and independently validates the obstructions as subdivided K5 or K3,3. This excludes the pure-spoke route, not mixed guards or the separated conditional rank-six graphs above.
