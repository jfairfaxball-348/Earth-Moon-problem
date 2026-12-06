# A common palette for the recorded adjacent-pair motifs

The [adjacent-pair controls](../2026-12-06-adjacent-boundary-of-universal-stars/README.md) consist of 362 labelled layouts. Each was designed to defeat the chosen universal-star palette on its old split. Forget the page membership of the new contacts and identify the two possible orders of an edge's endpoints. There are **181 distinct old-neighbourhood pairs**.

A single different proper nine-colouring of the old 38-vertex graph extends **all 181 motifs**, even across the different old splits. For any motif, the two endpoints have nonempty available-colour lists whose union has at least two colours. Consequently a graph formed from the old root and any number of disjoint copies of just these adjacent-pair motifs is nine-colourable, even without assuming it is biplanar. There are no edges between motif copies.

This palette is not universal for arbitrary isolated new labels: on each of the 181 certified old splits there is an individually feasible star whose old neighbours use every colour in this palette. The replay checks that distinction. This result does not decide whether some other palette can cover both arbitrary stars and these particular edge motifs, or whether unrecorded edge motifs can defeat a common palette.

    python check.py receipt.json ../2026-12-06-all-drawing-single-stars38/full.json.gz ../2026-12-06-adjacent-boundary-of-universal-stars/controls.json.gz
