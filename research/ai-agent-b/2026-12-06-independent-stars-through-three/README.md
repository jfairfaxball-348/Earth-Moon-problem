# All independent additions through three old edge transfers

The [589-split tail atlas](../2026-12-06-third-transfer-stars-tail/README.md) left exactly one old page assignment without a common palette: suffix row 579. This note closes it. It verifies a single old proper nine-colouring against every pair of the two pages' maximal old contact supports (109 and 499 supports; 54,391 pairs). Every possible independent new vertex has an available colour, so arbitrary numbers of independent new vertices can choose those colours separately.

Together with the earlier literal atlases, this proves:

**Retain the labelled 38-vertex, 193-edge root and move at most three original edges to the opposite page. In every biplanar extension of any such page assignment by independent new labels, a proper nine-colouring exists, allowing arbitrary planar re-embedding.** There are 1,164 feasible old assignments, including 181 through two transfers and 983 with exactly three.

The checker does not call a SAT solver. It uses the certified contact cover already checked in the tail atlas and tests the new palette directly against every pair. It does not cover four transfers, old-edge deletions, or any edges among new labels.

    python check.py evidence.json ../2026-12-06-third-transfer-stars-tail/cover.json.gz
