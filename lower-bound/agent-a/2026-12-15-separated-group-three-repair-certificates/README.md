# Three 123-edge outlet-separated group drawings

Follow-up to [A #1482](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1482), on the same 24/126 induced rung of the same 47/261 target. No new graph and no full split.

A bounded native search tried all 192 surviving cross-pinsets from [A #1480](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1480), enforcing each pinset while rebuilding ownership. It found three 123-edge partial drawings with the necessary outlet separation, rather than 122 in the previously published cut-aware drawings. Each draws all six comparisons within the group. The three missing edges of each chart are inside modules; the charts are distinct, and their cuts are pinned separately.

| Cut mask | Pages | Edges omitted | Checked cuts in repair certificate |
|---:|---:|---|---:|
| 16385034 | 60+63 | (4,9), (12,16), (20,23) | 211 |
| 16517125 | 60+63 | (0,18), (5,9), (12,16) | 384 |
| 16648200 | 59+64 | (2,4), (3,19), (10,14) | 551 |

## Exact radius-five result

For each listed chart, there is no completion that keeps its cut pins and reassigns at most five of the 123 already drawn edges. Each omitted edge may be assigned freely. For each of the eight choices, the replay checks a monochromatic nonplanar cut. Every completion must move an eligible, not-yet-moved edge from that cut; branch on all such edges until the budget is exhausted. The stored cuts are individually checked by suppressing degree-two vertices to K5 or K3,3, or by the 66-edge Euler ceiling on 24 vertices. This is a direct certificate checker without a SAT or planarity dependency. The cut indices refer to the sorted rung edge list; only the proof text is compressed.

Run python replay-radius.py path/to/PR-1476/group-rung.json to check the literal drawings and the three radius-five exclusions. Seven- and nine-transfer exploration was capped. None of this excludes any whole pinset, or the rung, or the 47-vertex graph. Prefer unfixed piece layouts and the larger-radius geometry checks to retrying the same small-radius search.
