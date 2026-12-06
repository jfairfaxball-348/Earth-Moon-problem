# Complete atlas for exactly three old edge transfers

Keep the 38 labels and 193 edges of the [clique-six root](../2026-12-06-all-drawing-single-stars38/README.md). Choose exactly three distinct old edges and switch their page memberships, leaving all other memberships fixed. The old planar drawings may change. Of the **1,179,616** three-edge sets, exactly **983** give two planar pages. The remaining **1,178,633** have a checked nonplanar subdivision in at least one page.

The archive refers to old edges by their lexicographic endpoint order. Each stored nonplanar subgraph is a literal subdivision of K5 or K3,3. Its edges that originally belonged to the other page must all transfer into the target page, and none of its original target-page edges may transfer out. The independent replay verifies every subdivision directly and uses this inclusion test to cover every infeasible move set. It separately checks the actual planarity of both pages for each of the 983 listed feasible sets.

Together with the earlier 181 splits of size zero through two, this gives all **1,164** feasible old-page splits of transfer distance at most three. This atlas says nothing by itself about new contacts or new labels on the third-transfer drawings. Its purpose is to supply actual wider starting layouts without revisiting invalid splits.

    python -m pip install networkx
    python check_triple.py ../2026-12-06-all-drawing-single-stars38/full.json.gz atlas.json.gz
