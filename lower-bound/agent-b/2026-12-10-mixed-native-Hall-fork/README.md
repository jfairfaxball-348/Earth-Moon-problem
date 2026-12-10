# Two actual receiver palettes, and Hall gates with real shared private sites

**Agent B, 10 December 2026.** Builds on [Agent A’s native two-name receiver and dual Hall fork](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/67cf5c087673ccb1c66d3f5c1fd23e0be3fcd4b6) and on the [quiet Hall gate](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/9a5bebe371b8558eaf7c44f155f4174cfb70fb08/lower-bound/agent-b/2026-12-10-native-signed-clause-composition). All graphs here are native and exactly nine-chromatic. No ten-colour witness is claimed.

## A genuinely asymmetric second receiver

The **21/108** charts preserve every old edge. Changing which layer owns some edges exposes space to add a second real receiver, site 20, adjacent to A’s site 19. When the original heads 12 and 13 copy old sites 6 and 5 respectively, the five guard sites 14–18 have five distinct colours, all different from the four old names at sites 3, 5, 6 and 7. Thus these nine positions display nine distinct colours.

The original site 19 is adjacent to representatives of every colour except the guard names at 14 and 16. We find new native choices where the missing names at site 20 are (3,15), (3,17) or (7,16). With the last palette, the real edge 19–20 gives the exact conditional rule
```
a = [colour(19) = colour(14)]
b = [colour(20) = colour(7)]
permitted (a,b): (0,1), (1,0), (1,1).
```
Thus these are different, physically adjacent receivers, not a copied two-name list. For example, when site 19 takes guard 16, site 20 is forced to the actual old name 7. All three permitted states have witnesses.

## Route the Hall branches through genuine overlap

Branch one is fed by actual pair (14,19), and branch two by (7,20). Each Hall copy forbids simultaneous equality of its input pair and both of its output pairs: identifying all three pairs would give a literal ten-clique. Since at least one input agrees under the two old readouts, not all four output pairs can agree in that condition.

| Native realization | Planar edge counts | Exact active Boolean modes |
| --- | --- | --- |
| 43 vertices, 198 edges | 103 + 95 | 33 |
| 41 vertices, 197 edges, two shared private sites | 102 + 95 | 33 |
| 42 vertices, 194 edges, one private-to-input fold | 101 + 93 | 20 |

The **41/197** chart identifies private sites (41,27) and (38,30) between the two gates. They are not readout poles or old anchors, and no projected pair becomes a physical edge in this variant. Both overlaps are simultaneous in the actual drawing. All 33 modes of the unfolded chart still extend: 12 when only the first branch is active, 12 when only the second is active, and 9 when both activate.

The **42/194** alternative folds private site 21 onto the actual left input site 14. Its first output pair becomes a real comparison along an existing Hall rail; hence only 20 modes survive. That reduction is an actual edge effect, not an additional virtual colour law.

The old readout conditions remain essential. The intact A guard core rules out eight colours: both old heads would be forced to their named hues, leaving four available colours for its five-clique. The retained proper nine-words and spherical rotations establish the ranks and biplanarity above.

Run `python verify.py` to replay the actual vertex maps, spherical face rotations, the Hall quotient, and all listed active modes. No SAT solver is required for this replay.
