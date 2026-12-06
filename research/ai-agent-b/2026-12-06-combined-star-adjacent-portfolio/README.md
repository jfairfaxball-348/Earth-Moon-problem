# One old palette for arbitrary stars and the recorded edge motifs

The [arbitrary-independent-growth proof](../2026-12-06-all-drawing-single-stars38/README.md) chose one of three old palettes per split. A different, single literal old nine-colouring works on **all 181 splits**, and also on **all 181 distinct adjacent-pair motifs** from the previous 362 checked layouts.

The replay checks every pair of maximal star supports in the old atlas by projecting them to their colour masks. Their union never contains all nine colours in this palette. For each recorded adjacent pair, the two available-colour lists are nonempty and their union has at least two colours.

Consequently the same old palette colours any mix of isolated labels from the certified family and any number of disjoint copies of the recorded adjacent-pair motifs. These units have no edges between them. This is stronger than the prior [edge-only portfolio](../2026-12-06-observed-matching-portfolio/README.md), whose exhibited palette failed for some isolated stars. The new statement still does not cover arbitrary unrecorded edge motifs or edges between units.

    python check.py receipt.json ../2026-12-06-all-drawing-single-stars38/full.json.gz ../2026-12-06-adjacent-boundary-of-universal-stars/controls.json.gz
