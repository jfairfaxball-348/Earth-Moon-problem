# A finite cut roster and the first routed seam comparisons

This follows [A #1478](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1478)'s necessary cut for [the 47/261 exact-ten target](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476). It neither proves nor disproves a full split. No new target.

The 24/126 subgroup has three exchangeable modules, and the four private guard sites in each module are exchangeable. Designate the page in the necessary cut as page 0. For outlet separation after removing shared anchor x, choose the side with one of the three outlets. For detachment, choose the side with all three outlets and no x. For each module, record the three output membership bits and the count of private guards on the chosen side; sort the three module records. The other two anchor membership bits need not be identified under additional symmetries.

| Necessary branch | Canonical cuts | Impossible by page counts | Forced crossings contain K3,3 | Other checked subdivisions | Surviving cases |
|---|---:|---:|---:|---:|---:|
| Separate outlets after deleting x | 16,800 | 3,024 | 13,527 | 57 | 192 |
| Detach all outlets from x | 6,160 | 4,364 | 1,782 | 4 | 10 |

All edges across the partition must belong to page 1, except edges at x in the separation branch, which are unpinned. For page 0, sum the two Euler capacities, clipped at available induced edges; the two sides each contain x in the separation branch and are otherwise disjoint. Page 1 can take at most 66 edges. For every surviving detachment case, x's side has at most four vertices. This reduces that entire branch to ten labelled crossing pinsets up to symmetry. The roster exclusions have independently checked subdivisions; the surviving rows are not claimed to have completions.

## Positive routing

- Two **122-edge** group seeds explicitly respect the two necessary cut types. With group-local labels, the separation seed isolates outlet 21 after removing x=7 (eight forced crossing edges); the detachment seed isolates x itself on page 0 (twenty forced crossing edges). Their layer sizes are 60+62 and 59+63.
- Joining a cut-aware chart with the old seed yields a **247-edge full partial split** with comparison (7,35).
- Joining two separated charts yields a **246-edge full partial split** with both comparisons **(7,35) and (21,42)**. These are the first literal cross comparisons routed in this architecture. They trade some within-group edges for seam access; they are not closer to a full split by edge count. Both rotations replay.
- As before, solve the 24/126 group first, now with one of the two cut types required, and keep the full graph OPEN. The new full-graph seeds are options for the bridge ladder if that rung survives.

Replay with python replay-roster.py path/to/PR-1476/group-rung.json (standard library; distributed-47.json must be next to that input). The run checks all counts, the 61 subdivision certificates, and the four explicit partial drawings.
