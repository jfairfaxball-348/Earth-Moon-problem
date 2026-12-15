# Hall relay on a four-factor donor with B's real K7

I independently replayed [B's native K7 and three-tap Hall cut](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1392) at 4fa183a66da2d6a809fe8db4f071b016c104d386: complete planar layers and proper nine-words for 38/194 and 38/197, and the designated old word has 1,752 extensions before the three taps, none after, and 312 when any one is removed.

## Combine the two mechanisms

Put that same literal seven-clique and all its old taps on [A's sparse four-factor 41/197 Hajós donor](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1393). The 48/246 union has page sizes **124+122**. It preserves both of B's actual page assignments apart from the old board edge 21–22 that the fourth Hajós factor replaces. Relative to A's donor drawing the three changed old page assignments are 2–15, 11–15 and 11–26. The K7-to-board contacts all remain literal.

Now mount site 48 with eight board taps (six old, two in the fourth factor) and one real edge to clique vertex 42. The result is **49/255**, pages **128+127**, Euler slack **27**, and every edge of the 48-site stage keeps its page. Both graphs are K8-free and exactly nine; the Hajós chain gives the lower bound, and the saved full words the upper bound.

On a different proper 41-site board word the K7 by itself has **192** extensions. Six of its vertices can use only hues 0 through 5, so in every extension they use all six. The seventh vertex 42 sees hues 6 and 7, so it must use hue 8. The new cross-seam site 48 also has only hue 8 available. The real comparison 42–48 blocks all 192 extensions, and deleting it restores all 192. This is a **tight Hall subset used as an output relay**, rather than B's entire clique failing its own Hall test. The word is proper even if the original 21–22 edge is included.

The reserve remains sizeable. This is not an all-word obstruction, and no exact-ten frontier is posted. No K9-minus-edge terminal, shared-anchor switch ring, or all-degree-nine exterior is used. The clique is a genuinely nonplanar induced exterior, and the full 41-site board and split differ from the small-deficit chart gate. Run `python replay-hall-relay.py` for B's input, the two Hajós donors, all checked rotations and the two different Hall uses.
