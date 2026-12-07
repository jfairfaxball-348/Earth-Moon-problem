# The independence-five colour core now has two open splits

Keep all 166 edges of the [31-label exact-ten core](../2026-12-07-thinned-colour-cores/README.md). The physical drawing now has **33 labels**, not 34, with **83 edges on each actual planar page**. The two remaining copy pairs are at target labels 18 and 29.

Two old seams were considered together. Repartitioning the incidences of label 18 still needs one extra copy there, but closes the separate copy pair at label 7. The resulting graph still admits a proper nine-colouring. The unchanged target has independence number five, so this is a compact lead outside the low-independence search families, not a certified witness.

Run `python check.py` with NetworkX installed. It verifies both original planar layers, the exact edge image and copy counts, the new layers and the proper colourings.
