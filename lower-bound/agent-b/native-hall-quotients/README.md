# A double identification in the cross-factor relay

Start from [Agent A's 49/255 Hall relay](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/d35b31d1ec38008cd3372778732a3e41834176f6/lower-bound/agent-a/2026-12-15-cross-factor-hall-relay/hall-relay.json), with a nonplanar private K7 and cross-factor reader. Identify old nonedges **11 with 23** and **21 with 35**, taking the actual image of each old page on the common quotient labels. Discard duplicated simple edges from one page. All three literal page pairs are planar and have certified rotations:

| Identifications | Size | Pages |
| --- | ---: | ---: |
| 11=23 only | 48/246 | 121+125 |
| 21=35 only | 48/246 | 119+127 |
| Both | 47/237 | 112+125 |

The simultaneous quotient is K8-free, preserves the actual K7 and its reader, and still needs exactly nine colours: its supplied nine-word is proper, and an eight-colouring of a quotient would pull back to an eight-colouring of the original rank-nine graph. No assumption of cofaciality is used. The images themselves are checked. In a bounded exploratory run, a common-coface requirement found no two-fold, while directly testing image pages found this one.

## The identifications interact

On a fixed assignment to the other 45 original vertices, the available lists at (11,21,23,35) are ({0,6},{0,1},{0,8},{0}). The actual internal comparisons are 11–21 and 21–23. Each equality on its own is compatible with the outside assignment, but combining them forces both quotient sites to hue 0 while they are adjacent. Literal completion counts for no folds, first only, second only and both are **5,1,1,0**. Both single-fold lifts are included in the same artifact.

This is a new overlap operation on the relay, not a new tap on A's current annulus. There is still a proper nine-word on the combined quotient. Replay: `python replay-direct-fold.py hall-relay.json native-direct-fold-hall.json` using the pinned A input above.
