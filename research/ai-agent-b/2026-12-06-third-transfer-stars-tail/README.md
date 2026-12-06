# The remaining 589 third-transfer single-star scopes

Fix the labelled 38-vertex, 193-edge root. Keep all original edges, and choose one of the named old page assignments. Arbitrary re-embedding is allowed. This suffix covers all 589 feasible exactly-three transfers not in the prior [27 selected](../2026-12-06-selected-third-transfer-stars/README.md) or [367 prefix scopes](../2026-12-06-third-transfer-stars-lex/README.md). The reference assignment is repeated as a control.

**Every single new vertex extends a proper nine-colouring on every feasible old assignment through three transfers.** With arbitrarily many independent new vertices, one old palette per split is verified on all but **one** feasible assignment through three transfers. That is 1,163 of the 1,164 feasible old assignments (181 through two transfers, plus 982 of 983 exactly-three). The unresolved case here is suffix row 579: move 24–32 and 29–35 from page 2 to page 1, and 33–37 from page 1 to page 2. This split still has the full single-vertex cover; it does not yet have a checked common palette for all such contacts at once. No new-new edge or old-edge deletion is covered by these conclusions.

The suffix replay checks 590 scopes including the reference, 1,180 page domains, 178,454 covering masks, and 12,439,853 mask pairs, including 8,855,777 high-contact pairs counted with multiplicity. It verifies 4,626 coface-pair subdivisions and 2,307 spoke subdivisions. Coverage is by explicit literal nonplanarity witnesses; the candidate contact masks may overapproximate actual cofaces. The colour checker tests one literal old palette per certified split and does not rely on the search solver. The single-vertex cover on row 579 uses the whole verified palette basis, not a single common old palette.

    python check_scope.py cover.json.gz ../2026-12-06-three-transfer-atlas38/atlas.json.gz ../2026-12-06-selected-third-transfer-stars/selected.json.gz ../2026-12-06-third-transfer-stars-lex/cover.json.gz
    python check_cover.py cover.json.gz
    python check_universal.py universal.json cover.json.gz

For the residual case, any potential non-nine independent extension reduces to at most seven new labels. Peel any new vertex with at most eight old neighbours. The remainder has at least nine old contacts per new label; if its size is r the two Euler budgets allow only 6r+23 new edges. Therefore r≤7. This does not establish that every seven-label independent extension of row 579 is nine-colourable.
