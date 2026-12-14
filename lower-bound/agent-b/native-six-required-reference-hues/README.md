# Three through six required hues, with a real held return

Four complete native graphs require **three, four, five, or six
distinct reference hues** to occur in the same reader in every
ordinary nine-colouring. Their orders and edge counts are
14/71, 15/77, 16/82, and 17/88, respectively, and all have
verified planar layers and explicit proper nine-colourings.

The reader is K4 joined to C5. Two universal guards cannot
supply colours to it. They and the reference vertices form a
real clique. If even one reference hue were missing inside
the reader, only six colours would remain available for a
rank-seven body. No old colouring is pinned.

The **19/100** chart mounts two actual readouts and their
real held comparison on a version of the six-hue floor.
The replay counts every old nine-word after fixing colour
names on its K8: all 9,816 extend to the readouts without
the comparison, and 9,786 extend with it. Thus the comparison
genuinely blocks complete old words but is far from an
unconditional obstruction. None of these graphs changes the
lower bound.

## A scoped limit on restricting the five rim singleton locations

For this exact 17-site frame, a biplanar graph can have at
most thirteen reference-to-reader spokes: its body, the two
universal guards and the K8 already have 77 edges. Fix a
partition of the five-cycle into one singleton and two pairs.
Together with the four core sites of the body, that gives
seven colour classes. The six reference hues must be matched
to distinct classes, with a reference adjacent to a class
in the matching exactly when it has no spoke into that class.
The seventh class can take the remaining hue.

A Hall deficit of size s needs at least s(8-s) spokes, so
only sizes one, two, or six fit the total budget. Size one
would give that reference four core neighbours and at least
three rim neighbours, yielding K9. Size two needs twelve
spokes in the induced 13-site graph containing the reader,
the two universal guards and those two references; its
55 fixed edges leave room for only eleven. Size six means
all six references meet both of the same two colour classes.
Both must be rim pairs: meeting a singleton with all six
references makes K9 together with the universal guards.
In particular, with eleven or fewer spokes all five singleton
locations occur.

With thirteen or fewer spokes, two nonadjacent singleton
locations cannot both be eliminated. At least five references
then have exactly two spokes and must hit both rim pairs
for both locations. For nonadjacent singleton positions on
a five-cycle there is only one such two-element footprint,
itself an adjacent pair. The five references, two guards
and that pair would be K9. With exactly twelve spokes even
two adjacent singleton locations cannot both be eliminated:
both possible two-element footprints for that pair share
one site, which would be adjacent to the whole guard clique.
These restrictions are specific to this small literal K8
frame; they are not all-order colour bounds or a barrier to
sparser differently overlapped rank-seven readers.

Run `python -S replay.py`. It independently checks all
labelled rotations, the required reference-hue claim, and
the exact old-word counts for the held comparison.
