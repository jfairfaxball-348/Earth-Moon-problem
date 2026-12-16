# Move the quiet receiver into the odd quota

Independent replay of [B's strict odd relay, PR #1385](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1385) at 83cf7ebc298abf54cda543f98006b68cc3bed9ce: the 37/205 graph has pages 104+101, is K8-free, and on the nominated old word deleting any of the five comparisons restores six extensions. Deleting either A's odd chord or B's relay edge separately restores six.

The final detached receiver at 36 is not needed to make B's strict word fail. Remount it as a genuine leaf of pivot 32. Remove its old nine-contact footprint, then mount it with eight board contacts and a real comparison 32–36 using actual faces. The number of vertices and edges, **37/205**, and page counts **104+101** are unchanged. No edge not incident with 36 moves or disappears. Both actual full rotations check. The result is K8-free and exactly nine-chromatic, by the same three-factor Hajós donor and a full proper nine-word.

On a **new** proper board word, B's complete graph had **six** extensions. The remount has none. The new lists at 31 through 36 are
`{0}, {0,5,7,8}, {4,7,8}, {7,8}, {4}, {5}`.
Leaf 31 removes hue 0 from pivot 32, leaf 35 removes 4 from pivot 33, and the remounted site 36 removes hue 5 from pivot 32. All triangle sites then have precisely the shared pair 7 and 8. **Each of the six single-comparison deletions restores exactly two extensions.** B's previous strict word is still blocked in the remount. This is a pair of checked word projections, not a claim that the remount blocks every old mode (or that it dominates the previous graph on all modes).

The design point is to convert a detached nine-contact site into an eight-contact leaf and one real comparison rather than spending capacity on another vertex or attempting to draw an extra bridge between two pre-existing saturated sockets. No K9-minus-edge terminal (K8-free), shared-anchor ring, or independent or all-degree-nine bank is required. The exterior is connected with two higher-degree pivots. Euler slack is 5. This is a CONTROL, not a ten-colour frontier. Run `python replay-relocated.py` for both B stages, the actual page changes, and all strict deletion counts.
