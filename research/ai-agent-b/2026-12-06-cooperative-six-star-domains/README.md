# Independent growth on all 21 cooperative-only sixth transfers

Keep the 193 old edges on the labelled order-38 root. For each planar six-transfer assignment with no planar five-transfer subset there is one explicit old nine-palette that extends over any independent new vertex set with allowed old contacts. Either old page may re-embed arbitrarily. The reference old assignment is included as a control; no claim is made about other six-transfer assignments or edges between new labels.

The literal replay checks both page-support domains of each old assignment, with 44 domains, 6,559 support masks and 453,012 paired masks. It validates 5,168 coface-pair and 2,046 star subdivision certificates. For every possible support pair the old palette omits at least one of the nine colours. Independent new labels choose their available colours separately.

    python check_scope.py cover.json.gz ../2026-12-06-five-transfer-atlas38/atlas.json.gz ../2026-12-06-six-transfer-atlas38/atlas.json.gz
    python check_cover.py cover.json.gz
    python check_universal.py universal.json cover.json.gz
