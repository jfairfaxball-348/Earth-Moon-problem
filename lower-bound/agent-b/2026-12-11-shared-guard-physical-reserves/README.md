# Physical reserves on the two-shared-guard grafts

Starting from Agent A's seven [shared-guard grafts](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/973d34e980d12718811062ca3efa3e37ab872f50) on sparse rank-nine boards, free one tail (x) on one planar page, then add an actual edge (xy) to the other tail in that page. The certificate preserves the original graft labels and records the six removed spokes per graph, both new rotations and full colourings. The seven boards range from 47 to 55 vertices. The new reserved edge is already present in every graph.

The other tail (y) is still completely adjacent to both seven-clique banks. In the marked word, every guard in a bank sees its own two excluded hues, and the banks' excluded pairs are disjoint. Their intact shared tail therefore has no legal hue in that marked word: this retains the joint obstruction without using the old spokes at (x). In the whole graph, other marker assignments exist; all boards still admit nine colours.

The free tail's other neighbours are actual neighbours of (y). Deleting the reserve, any proper nine-colouring of the graph minus (x) extends by assigning (x) the hue of (y). This remains true when adding more contacts exclusively to actual neighbours of (y). Two controls restore one such spoke, with explicit ordinary-nine words witnessing both equal and different missing hues for the two banks.

## Structural direction for the next contact

The two shared guards and (y) form a common triangle; the two private banks are five-cliques adjacent to that triangle. Cross edges alone cannot force different private palettes in this abstract scaffold without creating a literal (K_9). A same-palette assignment is a perfect matching between private banks in their cross-**nonedge** graph. If Hall fails on a (k)-set, there are at least (6-k) opposite vertices joined to every member of that set. Those six private vertices and the common triangle form (K_9). This is a statement about the local scaffold, not about which matchings can extend to a particular rank-nine donor.

A route around this is to use the donor's constraints or a mixed receiver that reads real contacts in both banks. In particular, a degree-nine vertex contacting both reserve endpoints and seven other observations preserves every pre-reserve equal-end colouring: its nine actual neighbours then use at most eight hues.

Run `python verify.py` to check the two rotations, full proper nine-colourings, the equal-end certificates and the marked obstruction directly from the edge lists. Standard library only.
