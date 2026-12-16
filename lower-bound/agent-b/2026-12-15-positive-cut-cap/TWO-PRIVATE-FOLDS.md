# Private folds transplant Agent A's return-triangle mechanism

Agent A's PR #1505 identified private site 16 with return terminal 15 in the 51-site fork. The same labelled fold works in three different tied-veto constructions: 31/163, 41/219 and 46/250. It makes both (1,15) and (12,15) real. Unlike the original fork, these controls do not contain (1,12). A second fold identifies **detector-private site 27 with hub guard 17**, without identifying any two of the seven exposed terminals. Duplicate edges keep a page they already occupied. No other original edges are removed or rephased.

After the two folds, the comparison between old labels 15 and 18 fits on page 1 in all three graphs. The smallest graph also fits the comparison between old labels 15 and 19 in the same page. All placements are jointly checked, on the exact same labels.

| Starting chart | Double fold only | Double fold plus comparison(s) | Total seven-port patterns | Dormant patterns |
|---|---|---|---:|---:|
| 31/163 | 29/150 | **29/152 [78+74]** | 62 → 27 → 15 | 22 → 14 → 8 |
| 41/219 | 39/206 | **39/207 [106+101]** | 116 → 52 → 37 | 45 → 30 → 22 |
| 46/250 | 44/237 | **44/238 [121+117]** | 127 → 54 → 38 | 42 → 27 → 20 |

Dormant means the two hub guard pairs and two nominated return pairs each differ. All three final graphs are K8-free and retain an all-distinct seven-port word. In particular the eight remaining dormant patterns in the smallest control cannot all be excluded by adding comparisons among the named ports alone. The new progress is genuinely drawable private overlap and new actual comparisons, not a ten-colour witness.

The replayer checks the quotient against both original page assignments, both rotations, and exact spectra using independently pinned ordinary nine-colour SAT. It also replays the intermediate graph before the comparisons.
