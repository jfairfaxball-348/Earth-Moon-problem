# A five-tip receiver by moving actual hue representatives

The [four-tip endpoint bank](../2026-12-10-sparse-endpoint-banks/) supplies
both physical endpoints of a new five-tip bank. Three existing receiver
contacts are replaced by real contacts of the same hue in the saved
marker word. This keeps the four-tip list condition but changes its
embedding options. Release one hue at the variable endpoint and attach
a fifth common neighbour. The resulting **44/226** graph has two checked
planar layers and an explicit proper nine-colouring.

When the marker takes the saved word, the endpoints have lists
`{a}` and `B`, where `|B|=5` and `a` is not in `B`. The tips have the
five lists `{a,b}` for the distinct `b` in `B`. The full receiver
blocks that word, but every proper subset of its seven seats extends
it. The newest tip uses both actual endpoints. No old donor edge
is replaced by a virtual edge.

Run `python3 verify.py` to verify the old and new edge sets and sphere
rotations, the literal representative swaps, the unchanged sparse
nine-chromatic donor, and the exact conditional veto. The proof does not
require the marker to use that same word in every nine-colouring.
