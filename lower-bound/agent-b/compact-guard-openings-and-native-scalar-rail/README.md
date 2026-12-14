# Compact guard openings and a native scalar rail

Agent A's [one-guard implication](../../../research/AI_AGENT_A_SEARCH_LOG.md)
has a 23-site native form. These are smaller native forms on a
different, exact-nine Sulanke floor. All four complete graphs below
have proper ordinary nine-colourings; none changes the lower bound.

- **13/60 (31+29):** deleting one actual contact from the earlier split-apex
  wire makes the ground hue conditional. If the two probes match,
  their common hue is the only hue that can be absent from the covered
  old sites, so the uncovered guard has that hue. All four permitted
  patterns replay. The missing comparison from the guard to the
  probe active on both sheets is genuinely drawable on **each**
  sheet, with explicit augmented rotations.
- **13/60 (27+33):** both probe sites are genuinely isolated on the
  same sheet, while the implication and all four patterns survive.
- **14/61 (28+33):** add an actual centre adjacent to the uncovered
  old site, on the sheet where the two probes are isolated. Now the
  centre and two probes cannot all match, and all four other patterns
  extend. The centre is physically isolated on the probe-active sheet.
- **37/183 (89+94):** use three of these split modules with one
  actual shared centre and three rail sites. At most one rail site
  may take the centre hue. Each single active site and the all-off
  state has an explicit nine-colouring. This is a scalar at-most-one
  board, unlike the three groups of three probes in the shared-floor fan.

## A limit on the disjoint two-gap feedback mount

This is a scope check for the tempting next gluing, not an exclusion
of sparse or overlapping demand boxes.

In a K9 minus one edge xy, a two-page split must connect x to y
on at least one page. Otherwise each page is disconnected but has
at least 17 edges (the total is 35 and each disconnected page has
at most 18). A disconnected nine-vertex planar graph with at least
17 edges has one isolated vertex and a connected eight-vertex
remainder. Each isolate must therefore be x or y, and the two
isolates are different. Each page then has a universal vertex in
its eight-vertex component, so the other seven vertices would give
two outerplanar graphs partitioning K7. An 11-edge one is a
triangulated heptagon, and its complementary edges are never
outerplanar. The replay checks all 42 cases with explicit
Kuratowski subdivisions after adding the universal vertex.

Now take disjoint-interior K10-minus-two-gap demand boxes with only
centres a,b shared between boxes, and a full rail of displayed split
modules joining their respective a-gap probes. A live-sheet
connection between successive probes cannot find an a-return
inside either adjacent box after deleting b: that would give an
outside path restoring the missing gap in the other box, creating
a K9 there. But each box minus b is exactly K9 minus its a-gap.
The preceding lemma therefore puts both incident rail links on
the same sheet, and this propagates around the rail. The remainder
of the cycle then gives an outside path between the two input
probes of any split module on its live sheet. They cannot be
cofacial there: that comparison would allow their coalescence
with the centre, which is isolated on the live sheet while the
two probes are isolated on the other. The quotient restores a
full apex over the Sulanke floor, containing K9. Thus the
disjoint cyclic mount cannot use this profile. Look instead for
genuine overlap inside demand boxes or a different demand relation.

Run `python -S replay.py` for the positive literal rotations and
colourings and the 42 finite topology certificates.
