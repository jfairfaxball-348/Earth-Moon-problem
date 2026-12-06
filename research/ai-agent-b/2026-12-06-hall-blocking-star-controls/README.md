# Actual Hall-blocking stars beyond the fixed face drawings

A fixed old proper nine-colouring gives a list of available colours at each new vertex: omit the colours used by its old neighbours. If the new vertices form a clique, that old palette extends exactly when these lists have distinct representatives. The search used the negation of this condition for a growing bank of old palettes, while looking for genuinely planar labelled pages. Old edges can change pages, but the entire old clique-six 38-vertex union is retained.

These are concrete results rather than just abstract palette pressures:

| New vertices | Actual checked two-page controls | Old page changes used | Block the fixed palette from the ring proof |
| --- | ---: | --- | ---: |
| One | 16 | 0, 2, 3, 5, or 6 | 15 |
| Two, joined by one edge | 3 | 0 | 0 |

Both searches began by rejecting 29 checked old palettes. Each successive concrete graph rejects those palettes and every old palette discovered from prior concrete graphs in its run. The verifier checks this ordering, the actual layer splits, and the proper nine-colouring of each graph. The full graph can still be nine-coloured by changing the old palette; 15 single-star examples show why the one inherited palette that suffices for the [fixed face-ring construction](../2026-12-06-exact-triangle-face-rings/README.md) does not suffice in the wider geometry.

The native search budgets do not close these larger geometry scopes. None of these examples needs ten colours.

    python -m pip install networkx
    python check.py controls.json.gz
