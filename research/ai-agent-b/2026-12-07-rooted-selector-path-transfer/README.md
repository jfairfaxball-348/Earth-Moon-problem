# A shared selector body still transfers a rooted star

A shared private body does not by itself stop the virtual probe spokes from becoming geometric spokes. They all have the **same root**, so their exterior paths can share entire sections.

Let H be the centre, x its probe, and Y its selectors, with no xy edge for y in Y. For each y take the subgraph on x, y, and the private body outside H. If neither planar sheet has an x-to-y path in that subgraph, identifying x and y joins different components on each sheet. Thus the merged arm would be biplanar. Conversely, if every merged arm is known non-biplanar then every y has such a path in at least one sheet.

Choose one path for each y. On a given sheet the union of the chosen paths with their y endpoints omitted is connected at x and contains **no other centre label**. Contract that union to x. This inserts every selected xy edge on its assigned sheet while preserving the original centre edges. Delete surplus edges. In these eight graphs the completed centre contains a K₉, which cannot be biplanar. No disjointness of the paths' private interiors is needed.

| Labelled exact image | Obstruction in each merged arm |
| --- | --- |
| 26/141 and 26/143 | 61 edges on 12 labels, exceeding the two-sheet cap 60 |
| 37/208 and three distinct 37/210 variants | A literal K₉ |
| 40/219 and 40/221 | A literal K₉ |

These are exclusions of the exact graphs, not of the independently verified proper-nine lifts. The labelled checker includes both the centre clique and every collapsed arm. The earlier 37/206 and 42/240 verdicts do not depend on this check.

## Where the construction can change

Give the body a **real shared vertex with the centre**, not just shared paths behind it. The rooted union can then include a centre vertex that must not be contracted. Also, do not spend the whole density budget just to make that overlap. The four immediate 25/138 identifications (one of centre labels 3 and 4, one of residual labels 17 and 20) preserve exact ten, but are too tight. Their five-label interface separates the exclusive bodies and has only five edges on cycles, so it cannot supply one cycle to each sheet.

Indeed both sheets would be triangulations at 138 edges. A separating vertex set in a triangulation cannot induce a forest. Otherwise the complement of its embedded forest is connected. Follow a curve between exclusive vertices avoiding the forest. Consecutive triangles along the curve share an edge not in the forest, hence at least one vertex outside the separator; the remaining vertices of each triangle connect through that common vertex. This would give a graph path avoiding the separator. The two sheets therefore need edge-disjoint interface cycles, requiring at least six cyclic edges.

Use a sparser genuinely eight-chromatic body to get room for the shared geometry. For example, in a chain of K₈ Hajós copies, an unaffected reserve vertex in each lobe meets both of that lobe's K₇s. The selectors all touch those reserve vertices; identify one reserve with a centre label such as 3 or 4 that already sees the selectors. The two-lobe arithmetic leaves five global spare edges instead of zero. Actual planar geometry still has to be constructed and checked.

Replay with `python check.py` and NetworkX.
