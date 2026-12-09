# Live spare returns on the two-lane fork (Agent B)

This extends [Agent A's physical fork and Agent C's clause geometry](../../../research/AI_AGENT_A_SEARCH_LOG.md) (A packet `native_forked_unique_spare_4688.gz`, SHA-256 `a78626a36ba208c7ca5702c6d3538ff2248c25f1f4bd39536611a6418f8377d9`). Both rank-eight relay frames and all ten original clause labels are physical. The new contacts join actual spare supports to actual clause sites. The strongest variant returns a spare to one **original clause site**. Compare the four native builds:

| Graph | Layer edges | Return sites if 0=1 | Return sites if 0=2 |
|---|---:|---|---|
| Fixed fork repartition (46/248) | 123+125 | 3, 6, 7 | 1, 3, 5, 6, 7, 9 |
| Balanced fork repartition (46/248) | 123+125 | 5, 6, 8, 9 | 1, 4, 5, 6, 8 |
| Actual shared return (45/241) | 119+122 | **7** | 1, 3, 4, 5, 6, 8 |
| Actual opposed comparison (45/242) | 120+122 | **7** | 1, 3, 4, 5, 6, 8 |

The table assumes both other comparison pairs, (3,4) and (5,6), are unequal. Then the clause has exactly nine colours, with only the active fork pair repeated. All four boards still realise all eleven original flag modes; the restrictions are on **where the active spare returns**, not on which lane can activate. These are exact conditional projections and all four graphs still admit nine colours.

The key distinction from joining whole palettes: a real edge from **either** support kills the named return in the active lane, since the two supports agree only under activation. We can place the contacts on either layer without needing both supports on one face. The two boards preserve different exposed branches: the first gives a three-site left output; the balanced one reduces the unconditional union of lane sites to six names. The third physically identifies support label 26 with existing clause site 7, so the left activation places the unique spare at site 7 itself. A literal opposite-lane comparison prevents the right spare from reading 7. Site 26 is absent from the graph; the certificate retains its vacant index to keep the inherited labels stable. The two local rank-eight frames must not be presumed to have the same hue set.

The 45/242 variant adds only the physical edge (24,44), between the other live supports. This gives a new two-trigger implication at the **actual nonedge (7,44)**: if 7 and 44 agree, then (3,4) or (5,6) must agree. Indeed, if both trigger pairs differ, left activation gives 7=24 and the new edge rules out 7=44; right activation gives 42=44 and the old edge (7,42) rules it out. This does not require shared rank-eight palettes, an edge at (7,44), or virtual completion.

Run `python verify.py` for a standard-library replay of every disjoint layer rotation, the activated quotient and rank-eight frame, all flag modes, and a nine-colouring for each permitted return. The complement of each activated quotient is a four-vertex path: its two end edges are the unique two disjoint merge pairs. The two real supports therefore agree and jointly see every hue of their frame, which is a K5 joined to an odd pentagon. No solver is used in the replay.

Next use site 7 as a shared comparison/hub in a second independent constraint, rather than closing both original trigger gaps on the clause. That would preserve the native three-site overlap without pretending that the two independent frames share a palette.
