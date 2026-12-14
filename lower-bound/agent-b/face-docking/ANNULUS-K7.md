# Direct exterior K7 on the sparse annulus donor

Instead of trying to join the two enclosed centres of the earlier 38/199 control, redraw the entire seven-vertex exterior as a literal K7. On page 0, use an outerplanar triangulation of a seven-vertex polygon. On page 1, the complementary edges are planar with a five-vertex outer perimeter and two internal sites. Join the seven- and five-site perimeters by annuli to the six- and seven-site faces of the same 31/148 Hajós donor. The exterior has 21 edges. Both pages are explicitly planar, and the combined graph is K8-free.

* **38/194 (99+95):** 25 old-to-new contacts. On a saved word both old hues 0 and 1 are seen by every exterior site, so the clique is a seven-hue palette on this word.
* **38/197 (99+98):** transfer board edge 2–15 to page 1. Draw taps 17–32 on page 0 and 0–37, 3–34 on page 1. On a different proper old word, every K7 site sees all three old hues 0, 1, 2; a seven-clique cannot fit in the six remaining. Before the taps that same word has 1,752 extensions; removing any one tap restores 312. The simultaneous embedding leaves 19 edges of Euler slack. The full graph still admits nine, as the saved word and exact-nine donor prove.

Both boards are identical as abstract graphs. All rotations and counts replay with `python replay-annulus-k7.py native-annulus-k7-two.json native-k7-third.json native-annulus-wheel.json`. The three-tap obstruction is conditional; it is not a ten-colour witness.
