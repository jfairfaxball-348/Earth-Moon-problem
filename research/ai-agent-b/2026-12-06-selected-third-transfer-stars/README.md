# Independent vertex growth on 27 selected third-transfer splits

The unchanged old split and 27 chosen splits at exactly three old-edge transfers of the 38-vertex clique-six root are checked here. The choices are a subset of the [complete third-transfer atlas](../2026-12-06-three-transfer-atlas38/README.md), not all 983 members.

For these splits, keep the chosen old edge memberships; allow arbitrary planar re-embeddings and any number of independent new labels with arbitrary old contacts. Every resulting biplanar graph is nine-colourable. The independent coface replay uses 2,600 checked subdivision obstructions, verifies 8,204 maximal star supports on 56 rooted pages and covers 567,457 support pairs (403,911 reaching degree nine). The final verifier checks one old palette per split that extends every feasible star. Independent new labels choose colours separately. Added edges between new labels and other third-transfer splits remain outside the result.

    python -m pip install networkx
    python check.py selected.json.gz
    python check_universal.py universal.json selected.json.gz
