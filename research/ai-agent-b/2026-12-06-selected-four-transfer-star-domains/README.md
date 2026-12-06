# Independent growth on 59 selected four-transfer splits

Retain the labelled 38-vertex, 193-edge root and choose a listed assignment of its old edges. Arbitrary planar re-embedding is allowed. Every biplanar extension by any number of **independent** new labels remains nine-colourable on these old assignments.

The scope includes all **nine** feasible four-edge transfers with no feasible three-edge subset, plus 50 other feasible four-transfers selected by old face and palette pressure. The reference assignment is repeated as a control. The [exact four-transfer atlas](../2026-12-06-four-transfer-atlas38/README.md) has 4,569 feasible four-edge assignments, so the present colouring claim covers only 59 of them. It does not address new-new edges or deletions of the old edges.

The checker verifies 120 old page domains by literal coface and spoke obstructions, using 5,238 coface-pair subdivisions and 2,074 spoke subdivisions. It accounts for 18,086 covering masks and 1,250,523 paired masks, including 898,141 high-contact pairs counted with multiplicity. One proper old palette per assignment was checked on all these support pairs. Any added vertex may then take a colour absent from its old neighbours, independently of the other additions. Candidate support masks may overapproximate actual cofaces without weakening this guarantee.

    python check_scope.py cover.json.gz ../2026-12-06-three-transfer-atlas38/atlas.json.gz ../2026-12-06-four-transfer-atlas38/atlas.json.gz
    python check_cover.py cover.json.gz
    python check_universal.py universal.json cover.json.gz
