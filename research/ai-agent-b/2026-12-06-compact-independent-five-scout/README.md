# Exact independent-five descent on saturated order-37 graphs

An actual biplanar graph on 37 vertices with no independent set of size five would need at least ten colours. This scout directly minimizes the number of independent five-sets, instead of using only a colouring heuristic. It starts from the [three compact donors](../2026-12-06-compact-triple-saturated-scout/README.md) and inserts label 36 into one triangular face of each page with disjoint neighbor sets. Both pages are triangulations throughout. The first 12-label donor is kept induced unless explicitly unlocked.

There is an exact cheap score for a legal diagonal flip. Let old diagonal $ab$ be replaced by $xy$ in the quadrilateral formed by its adjacent triangles. An independent five-set created by the flip must include $a,b$; one destroyed must include $x,y$. The respective numbers are independent-triple counts in the two diagonals' common nonneighbor sets. The four retained sides of the quadrilateral ensure neither such triple count is changed by toggling the other diagonal. Thus the difference of these two small counts is the **exact global** change. A reciprocal page-ownership flip leaves the union and its count unchanged. The scout periodically checks its incremental count from scratch.

The included control is literal and independently checked: 37 labels, two triangulations with 210 combined edges, exactly 699 independent five-sets and a proper nine-colouring. This is not a witness. The receipt is a bounded run; no five-set-free model appeared. The in-run numerical best can be lower than the stored control, since the original scout kept only occasional improving states. The revised scout preserves its final best explicitly and can warm-start from a previous literal control.

    python check.py
    python scout.py ../2026-12-06-compact-nine-colour-control/control.json --out /tmp/compact-37 --seed 174037 --seconds 161

The checker uses the standard library. The scout needs networkx and python-sat. An actual zero would still require independent verification of the page split and a proper ten-colouring before being reported as a witness.
