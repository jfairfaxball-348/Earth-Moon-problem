# Cross-wing comparisons couple two fixed palette partitions

Start from the two rank-nine apertures glued at four ports in
[the facial completion packet](FACE-PORT-COMPLETION.md). Their 54/294 union
is a genuine two-donor board, with 25 private labels on each side.
Rephase six old edge owners and add these five comparisons between the
disjoint private sides:

    (14,41), (22,42), (22,44), (22,48), (22,52).

The resulting **54/299 [150+149]** has explicit spherical page rotations.
It is K8-free and exactly nine-chromatic: it retains both literal labelled
donors and has a proper nine-word.

The two saved local words have four distinct common port hues. Holding
those four names fixed leaves 120 ways to align the other five names of the
right word with those of the left. All five new edges have left endpoint
hue 6, while the five right endpoints represent the five distinct freely
permutable hues. Thus the right hue sent to 6 always causes a conflict.
**No palette permutation can join these two local partitions.** Any four
of the five edges leave exactly 24 permutations, and each graph-edge
ablation has a literal nine-word. This is a joint obstruction across two
wings, not a restriction obtained by pinning the remaining right hue names
or deleting either donor.

Three further comparisons, (21,47), (25,51), (27,42), also fit the same
page assignment, giving **54/302 [151+151]**. Both charts still realize
all three literal edge-compatible port patterns (0120, 0122, 0123). The new comparisons reject one whole pair of *private* partitions without ruling out its
shared port pattern. The point is a real coupling across the two wings, not a
new lower bound or an estimate of how many arbitrary nine-colourings remain.

Replay: `python replay-cross-wing.py`.
