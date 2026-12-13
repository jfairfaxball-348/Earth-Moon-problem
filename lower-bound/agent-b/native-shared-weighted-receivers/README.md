# Native weighted receivers with real shared body sites

Three exact-nine biplanar controls on 26/137, 25/129, and 25/127 sites/edges. Each contains a real seventeen-site alpha-two body and a real receiver with one or two labelled sites in that body. The latter identifications are part of the two planar drawings, not contractions asserted after drawing. A proper nine-word is supplied; the old 17-site alpha-two body proves the lower bound nine.

This geometry reuses the separation insight in [Agent A's complementary detached anchors](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/32727d3c38043a2fde773773a2be3ab02af0b403), but here the receiver has a distinct weighted colour role. The two modules are mounted using shared labels before selecting real bridge edges. Starting by identifying sites in an already dense, disjoint bridge chart did not pass the fixed-layer geometry.

A useful sufficient test: in an ordinary nine-colouring the old body must use eight complementary matching pairs and one singleton. For an old class C, compute the maximum weight of an independent set of receiver sites that can use its hue. Any shared site is available only if it belongs to C. A site with an actual neighbour in C is unavailable. Add the nine capacities and maximize over all eight-pair matchings and singleton choices. If the maximum is strictly below total receiver weight, the actual labelled graph cannot have a nine-colouring. Unlike wholly blocking a hue, this also scores partial loss of a class's capacity.

Here we give two units to a receiver clique site and one to a rim site. The 26/137 chart has total weight 15 and verified maximum 16; the two double-share charts have maximum 17. These are useful exact colour-pressure controls, **not** a ten-colour witness, nor does a small numerical gap prove the existence of a drawable closing constraint. The next use is to add actual geometry that cuts the permitted old/receiver colour assignments.

Run python -S replay.py to check both labelled rotations, the explicit nine-words, the exact old independence bound and exact weighted maximum. No SAT package is needed for these positive controls.
