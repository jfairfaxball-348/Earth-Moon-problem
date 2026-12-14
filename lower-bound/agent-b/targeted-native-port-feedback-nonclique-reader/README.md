# Native port feedback on the nonclique reader

The compact 29/136 nonclique reader can take ten simultaneous real
old-old chords without moving any existing edge. The enlarged
29/146 graph is natively biplanar (75+71) and still exactly nine.
Its eight old reader ports now have **142** feasible nine-colour
partitions instead of **436**. An independent standard-library
census verifies both counts and that the *same* unique fixed-word
blocking partition survives.

The extra edges were selected using exact conditional colouring,
not by filling spare faces. For each old port partition, I tested
whether an individual possible chord would violate every old
nine-colouring in that partition. A single learnt blocking clause
per nonplanar edge combination then selected a simultaneously
drawable batch of chords. The chosen ten edges jointly remove 294
old states. The original held contacts, the two literal planar
layers, all nine reader vertices, and the displayed blocked old
word are retained.

Many nine-colourings still escape. Even the union of individually
eligible, fixed-owner old chords admits nine. Further progress
therefore requires a genuine remount, a different edge menu, or
contact changes that preserve a controlling hue pattern. These
counts describe the response of this particular port interface;
they do not measure proximity to a ten-colour witness.

Run `python -S replay.py` for both planar placements, the exact
chromatic rank, the ten real chords, and the two complete port
censuses.
