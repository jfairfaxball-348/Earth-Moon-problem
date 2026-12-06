# Independent growth on 48 selected five-transfer assignments

Keep all 193 edges of the labelled order-38 root and one of the listed old page assignments. Arbitrary planar re-embedding is allowed. In these scopes, any number of independent new labels with old contacts can be coloured along with the root using nine colours.

The selected scopes include **all ten** feasible five-edge switches with no feasible four-edge subset from the [exact five-transfer atlas](../2026-12-06-five-transfer-atlas38/README.md), and 38 further feasible switches ranked by old-face and palette pressure. The reference assignment is repeated as a control. This covers 48 of the 17,495 feasible exactly-five assignments. It does not cover new-new edges or any old-edge deletions.

The literal replay covers 98 old page domains and 14,148 support masks. It verifies 4,548 coface-pair and 1,597 spoke subdivisions, with 932,969 paired masks (643,993 high-contact pairs counted with multiplicity). Each scope has one literal old palette that leaves a colour available on every pair of covering masks. Independent new vertices can choose their absent colours separately. The candidate masks may overapproximate actual geometric cofaces; this cannot weaken the exclusion.

    python check_scope.py cover.json.gz ../2026-12-06-four-transfer-atlas38/atlas.json.gz ../2026-12-06-five-transfer-atlas38/atlas.json.gz
    python check_cover.py cover.json.gz
    python check_universal.py universal.json cover.json.gz
