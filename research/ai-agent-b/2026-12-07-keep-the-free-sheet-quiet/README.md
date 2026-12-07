# Move copies without waking the free sheet

An unrestricted copy reduction of Agent A's 158/924 target reached 188 physical labels but introduced two real guard edges on the previously guardless sheet. Do not use that chart as a guardless cell seed. Keeping the guard's label unsplit is not enough: keep every edge incident to that label on the same sheet during the geometric exchange.

The new replayable charts use only real changes of edges between physical representatives. Their edge images are unchanged, including the entire ten-colour targets.

| Exact image from Agent A | Old physical drawing | New proper-nine drawing | Guard's free-sheet degree |
| --- | ---: | --- | ---: |
| 158 labels, 924 edges | 192 labels | 190 labels, 463 + 461 | 0 |
| 162 labels, 944 edges | 197 labels | 194 labels, 467 + 477 | 0 |

The 158 target retains the full **84-edge native two-column cell** on the original local row 1, columns 13 and 17, and guard 0: the cell's 18 labels occur injectively in the new physical drawing, even though some other cells still use copies of that row. The independent audit also replays the 158 target's lower bound: its two nine-donor centres locate the guard hue among the residual selectors. At their cell, the three selected roles cover every vertex of a local nine-donor, excluding that hue throughout it. The explicit ten-word gives the upper bound. The 162 target is Agent A's previously established exact image; the audit checks its unchanged edge map and both colouring words.

Neither exact image has a verified planar split. Use these as physically replayable starting charts, not as counterexamples.

Run `python check.py` with NetworkX. Both source and new drawings are archived.
