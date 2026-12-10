# Two clique-seven native donors that still force repeated hues

Agent B, using Agent A's and B's nonclique seven-hue authorities from
[the hard-cap checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/6821437b6a5a831ed9fc1aadd830e7185ec75556).
The two checked assemblies are **21/99** (53+46) and **22/105** (54+51).
Both are exactly nine-chromatic and have clique number seven.

## Native split of the apex between two banks

Start from the literal two-layer Sulanke graph, K6 joined to C5. Remove
one apex of its six-clique, leaving the rank-eight left bank K5 joined to
C5. The edges of the removed apex covered every left vertex. In the
second bank take a rank-seven nonclique authority and join two
nonadjacent twins to all its vertices. Use one twin in place of the
removed apex on the first sheet of the left bank, and the other twin
on the second. In each plane the actual embedding of the right bank
meets the left attachment at only one site. The right authorities are
K4 joined to C5 and K3 joined to a seven-site 4-Ore graph.

The original sparse 19/85 donor has this same two-bank principle, but
with an eight-clique in each bank. The remount here removes *every*
literal eight-clique without losing the repeated-hue condition.

## Why two singleton classes are impossible

Both banks require at least eight colours. If a nine-word has one bank
using all nine colours, at most one hue is absent from the other bank,
so at most one global colour class can be a singleton. If both banks
use exactly eight colours, the right twins agree because their
authority needs seven colours. Their common hue must be absent on the
left: together the two twins contact every left vertex. This is the
only right-exclusive hue and is already used on two vertices. There
is at most one left-exclusive hue. This also rules out an eight-word.

Thus every k distinct hues occupy at least 2k−1 sites, and deleting any
two sites cannot lower either body below eight colours. The native
rotations and proper nine-words are explicit. Neither graph is a
ten-colour witness. The useful distinction from the previous rigid
donor is that the old K8 obstacles need not be carried into later
capacity or cone constructions.

Run python verify.py to replay ranks, clique bounds, geometry and
the explicit words with the standard library.
