# Two pivots are already one piece in the nonclique regulator ring

Keep the exact [45-label odd-ring target](../2026-12-07-odd-two-spare-demand/README.md), using the four-clique plus pentagon regulator instead of the seven-clique. Its physical drawing now has **48 labels / 243 edges** on pages **124 + 119**, down from the original 51-label lift. Every target edge is preserved.

There is just one split pivot, at target label 31. The other two seams are at regulator labels 2 and 3, so the remaining task differs from the three-pivot seam pattern on the seven-clique regulator. In the last step two copies of target label 3 were identified after redistributing the incidences, not by weakening the spare-hue requirement.

The 48-label graph still has a proper nine-colouring. Run `python check.py` to verify the two planar draws, the copy counts, the colourings and the unchanged target edge image. The target's exact ten-colour proof is in the linked parent.
