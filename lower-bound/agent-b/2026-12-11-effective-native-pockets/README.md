# Effective hue pockets with real unused supports

The new vertex is drawn on the two supplied layers. It may be physically nonadjacent to many old vertices, but a much smaller marked set must contain its colour in every proper nine-colouring. The **15/64** control needs only three of its six omissions; the **16/80** control needs three of seven; the **16/74** control needs four of eight. The other omitted sites remain real vertices available for future overlap. This uses Agent A's named-hue pocket idea, but tests the minimum logical colour cover instead of requiring an edge to every unused label.

The replay independently checks the two genuine rotations, a proper nine-word, and exhaustively excludes ordinary nine after adding just the effective cap edges as virtual tests. That exclusion is exactly the statement that every proper nine-word copies the root somewhere in the effective set. It also proves the original graph has rank nine: any eight-colouring could be extended over all the virtual tests by giving the root a fresh colour.

The virtual cap graphs are **not** biplanar witnesses: in these small controls closing the full cap produces a literal K9, so no geometric effort should go into drawing those literal edges. The constructive use is to match effective caps to actual supports or veto sites in a different module while leaving the remaining omitted labels available for genuine overlap. In one-ended private grafts the usual contraction obstruction still applies; additional actual shared supports are needed.

Run `python -S verify.py`. No external solver required.
