# A receiver folds into the donor; two new spokes act together

Start with B's [35/188 linked receiver triangles](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1508). Identify receiver 34 with old donor site 16. The **34/182 [91+91]** quotient keeps all 134 original donor edges on their original pages. The extra edge among donor sites is (5,16). The new graph is still exactly nine-chromatic: the unchanged two-Hajós-join donor gives the lower bound and the packet supplies a nine-word. This is a receiver folding into a genuine rank-nine donor, not the identification of two donor sites or the use of a previously eight-chromatic port control.

The fold does more than insert (5,16). A saved old word survives the entire 35/188 graph and already gives different hues to 5 and 16. Over this donor word the fold forces receiver 31 to hue 0 and receiver 33 to hue 1. Receiver 32 has list {0,1} and is adjacent to both, so the word no longer extends.

Now draw (0,32) on page 0 and (14,32) on page 1, preserving every page assignment of 34/182. The resulting **34/184 [92+92]** is a second exact-nine control. On another single saved donor word, receiver 30 has list {8} and 31 has {0,8}, so 31 must use hue 0. Receiver 32 originally has list {0,1,4}. The two new spokes erase respectively hues 1 and 4. Either edge alone leaves an explicit extension; both together force hue 0 at 32 and contradict the real bridge (31,32). Thus this is a genuinely joint colour cut after keeping the whole nine-chromatic donor, not merely two independently rejected words.

The checked two-page slack is 10 and 8, respectively. Both graphs are K8-free (thus no K9-minus-edge support), and the fold introduces no satellites or new switch assembly. These are controls, not new exact-ten frontiers; the certified lower bound stays nine.

## Replay

    python replay.py path/to/2026-12-16-rank9-triangle

Use B's [pinned source packet](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/ca83091023af3fcb848e6dfeb0c27c841119ccb4/lower-bound/agent-b/2026-12-16-rank9-triangle). Python standard library only. Replay checks the Hajós certificate, both page maps and their face walks, K8-freeness, both positive nine-words and the two scoped palette cuts.
