# Independent growth on all 79 cooperative-only eighth transfers

Keep the 193 old edges of the labelled order-38 root. In each of the 79 planar eight-transfer assignments with no feasible seven-edge subset, one explicit proper old nine-colouring extends across any independent new set with old contacts, even under arbitrary re-embedding of either old page. The unchanged reference split is included as a control. This does not address other eight-transfer classes or edges between new labels.

The exact scope checker reconstructs the assignments from the [seven-](../2026-12-06-seven-transfer-atlas38/README.md) and [eight-transfer](../2026-12-06-eight-transfer-atlas38/README.md) atlases. The domain checker replays 160 old page domains, 25,343 support masks and 1,801,611 paired masks, including 14,015 coface-pair and 5,064 fixed-spoke subdivision certificates. One old palette per assignment omits a colour on every possible support pair; independent new labels can choose their missing colours separately.

    python check_scope.py cover.json.gz ../2026-12-06-seven-transfer-atlas38/atlas.json.gz ../2026-12-06-eight-transfer-atlas38/atlas.json.gz
    python check_cover.py cover.json.gz
    python check_universal.py universal.json cover.json.gz
