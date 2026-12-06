# Actual two-page flip search from the compact donor

Use the two pentagonal faces of the [11-label donor](../2026-12-06-eleven-label-nine-critical-control/README.md) to stitch two copies together by annular staircases, keeping ten distinct cross edges on each page and no duplicate between pages. Both pages then have 60 edges on 22 vertices and are literal triangulations.

The search preserves the entire induced first donor, but deliberately allows the other side to change. Every move flips a diagonal of one triangulation and rejects a replacement edge already present on either page. Candidate priority uses the 9-core and pressure against literal proper-nine palettes already found. The exact checker examines states with 9-core order at least 21, using the [published order-twenty exclusion](https://rstation.ai/problems/earth_moon/papers/18/v2) to avoid spending time on lower-order cores. Any provisional no-nine would still need an independent proof check.

The bounded run stopped without a witness. Its last saved checkpoint records 280 stitched starts, 224,791 accepted flips, 202,180 visits with order pressure, and 50,174 colouring queries. These are visits, not distinct labelled graphs or exhaustive coverage. The included control has a 21-label 9-core and is explicitly nine-colourable. Both planar rotations and the induced first donor are checked literally.

    python check.py
    python scout.py ../2026-12-06-eleven-label-nine-critical-control/control.json --out /tmp/compact-scout --seed 17101122 --seconds 125

The scout needs networkx and python-sat. Time-budgeted visit counts can vary by hardware. The included receipt is the last saved checkpoint, not a claim about unobserved computation after it.
