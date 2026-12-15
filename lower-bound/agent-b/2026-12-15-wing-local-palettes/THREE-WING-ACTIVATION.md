# Three local wing flags and two drawable orientations

Agent B, 15 December. Extends the two-wing cover using Agent A's
31/148 native Hajós chain. All graphs here have verified splits,
clique number seven and chromatic number nine. No ten-colour witness.

## The actual three-wing chart

On each old wing, two local guards jointly see all of that wing.
There are six guards, no edges among them, and no single guard pair covers the full donor.
When the two guards in a wing agree, that wing locally loses their
hue. Write the three monochromatic-guard flags from left to right.

The outer deleted edges are (2,5) and (11,23). The middle wing
has two deleted edges, (5,15) and (11,17), and the real bridges
are (2,15) and (17,23). Each restored base wing is K6 join C5
and requires nine colours. An activated outer wing therefore
forces its cut ends equal. An activated middle wing forces
**at least one** of its two cut pairs equal: if both differed,
restoring the edges would yield an eight-colouring of that wing.
When all three flags are on, whichever middle pair agrees
violates the corresponding bridge. The ambient hues omitted in
the three wings need not be the same.

The actual chart is **37/181 [89+92]**, with 16 and 13 free Euler
edges. Every three-flag word except 111 occurs; both planar
rotations and seven literal nine-words are saved.

## Actual one-edge orientations on the same labelled pages

| Added old-body edge | Pages | Additional impossible flag word | Why |
| --- | --- | --- | --- |
| (5,15) on page 0 | 90+92 | 011 | The middle flag forces the other cut (11,17) equal; the right flag equates (11,23). |
| (11,17) on page 1 | 89+93 | 110 | The middle flag forces (5,15) equal; the left flag equates (2,5). |

Each row inherits the 111 exclusion, and every one of its six
other flag words has a literal proper nine-word. No edge is
virtual; the same native base supports both individual restorations.
Do not combine both literal restorations if K8-free is required:
that would restore the full middle K6 join C5.

This is a native conditional direction switch, not a rank-ten
graph. Straight identifications to turn on all three flags in the
base or the two forbidden flags in an oriented chart give exact-ten
abstract quotients, but the actual pages fail. The 34/181 base
quotient fails the existing contact screen; the two 35/182 oriented
quotients fail the linking screen. These are checked closures, not
solver targets. Use the local equality transfer in a different
assembly with private overlap, or replace the middle donor while
preserving its cut-pair disjunction, rather than trying to redraw
these three quotients unchanged.

Run `python replay-Achain31-wing-flags.py` with NetworkX. This
checks the old edge receipts, both rotations of each actual chart,
every displayed flag word, and the elementary wing argument.
