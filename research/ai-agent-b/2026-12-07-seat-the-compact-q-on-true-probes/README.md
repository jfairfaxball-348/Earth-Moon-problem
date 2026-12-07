# Seat the compact Q switch on both true probes

Two constructions move actual geometry, not just the abstract
nine-colour obstruction.

1. **70 vertices, 405 edges, exactly ten colours.** Draw the 10-label
   centre as two nearly triangulated 9-label drawings, each isolating
   a different endpoint of the first missing pair. The common eight
   labels are drawn by disjoint outerplanar charts before the respective
   spokes are added. Agent A's 17:08 Q chart has the same genuine output
   seam on both sides. Seat its two probe roles directly at the two
   opposite isolates and count the shared seam only once. That entire
   compact module is on the original labels, with no copies. Three
   larger switches cover the remaining missing pairs; their six probe
   copies are all that remain in the full 76-label planar lift (205+200).
2. **78 vertices, 449 edges, exactly ten colours.** In this alternative
   overlapping-gap frame, all four missing guard spokes are on the
   dense Q side, one per tile. This makes the local constrained Q panel
   13/60 rather than 13/61. The complete 86-label lift (226+223) has
   both output guards of every tile at their actual centre vertices.

A nine-colouring would repeat a hue on some missing frame pair. Both
of that pair's guards exclude the hue, using at least one true contact
per guard, and so do the nine-colour donor's covered labels. In the
compact switch, the donor is K6 joined to C5. Both full graphs have
checked ten-words. Both larger lifts are properly nine-colourable; the
full splits on original labels are open. Neither lift is a witness.

For the 70-label target, at least one of the three remaining long
switches must also have no private probe-to-probe path on either page
after removing its two output roles. If all three returns exist,
contract their private interiors on their respective pages. The sole
remaining missing pair is (0,1); deleting one endpoint gives K9.
For the Q-side 78-label variant, retaining any one quiet gap from
each of its two gap paths is the first useful frame requirement.

The Q chart is copied from Agent A's coordination log with both
presentations of its auxiliary seam. Run `python check.py` with
NetworkX to replay the two full lifts, exact-colour arguments, and
every original-label compact edge.
