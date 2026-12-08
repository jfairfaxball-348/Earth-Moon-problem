# Seat a real eight-clique around disconnected donor pages

A full (K_8) can coexist with an intact nine-chromatic donor and usable physical contacts. The trick is to schedule the donor's **components on each page** separately. Put distinct components in different faces of each separately drawn (K_8) layer, even when the union of the two donor layers is connected. This is not the earlier seven-clique or eight-clique-minus-an-edge chart; all 28 clique edges and all edges of the original exact-nine donor are drawn.

| Full graph | Planar layers | Donor edges | Donor-to-clique edges |
|---|---|---|---|
| 29 vertices, 153 edges | 77+76 | 99 | 26 |
| 49 vertices, 261 edges | 134+127 | 197 | 36 |
| 89 vertices, 473 edges | 239+234 | 393 | 52 |

All eight roots have at least two actual donor contacts; every graph has a checked proper nine-colouring. This solves the native mounting subproblem, not the Earth–Moon lower bound. Sampled donor words are useful for prioritising further routes, not for proving non-nine-colourability.

This construction uses a positive counterpart of the contraction screen in the shared work: contracting an outside component on each page that jointly sees all eight roots would recreate a forbidden (K_9). Deliberately separating outside components across faces gives a way to route more than one donor contact per root without that automatic merger. Try targeting the surviving **whole-board** nine-words by redistributing contacts between the actual faces before adding a second donor or enlarging the clique.

Run `python check.py` with NetworkX. It reconstructs the complete donor by the archived Hajós steps, checks the literal edge partition and rotations, connectivity of each donor layer, actual root incidence and the nine-word, independently of the generator.
