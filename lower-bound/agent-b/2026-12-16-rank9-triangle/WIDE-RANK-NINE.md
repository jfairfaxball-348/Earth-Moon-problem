# Wide native receivers: star, edge, triangle, diamond

Keep the original labelled K8-free **29/134** nine-critical donor and add no old–old edges. The following four controls are nested as ordinary graphs. Each one has an explicit same-label planar split, no K8, and a proper nine-word. A few edge owners move between stages; no old graph edge is lost.

| Control | Page sizes | Receiver graph | Exact rejected donor partitions |
|---|---:|---|---:|
| 30/148 | 71+77 | One receiver, 14 old contacts | 297,639,360,000 |
| 31/160 | 76+84 | A real edge between receivers with 14 and 11 old contacts | 352,034,424,000 |
| 32/171 | 83+88 | A triangle, adding a receiver with 9 old contacts | 363,801,175,200 |
| 33/180 | 88+92 | Two triangles sharing an edge, adding a receiver with 7 old contacts | 364,735,332,288 |

The denominator is **589,952,160,000** partitions of the unchanged donor into nine colour classes. Thus these controls reject about 50.45%, 59.67%, 61.67% and 61.82%, respectively. This is an exact comparison of restrictions on a common donor, not a measure of how close a graph is to requiring ten colours.

The edge alone accounts for **49,557,528,000** word partitions where both receiver lists are nonempty but force the same unique hue. Of the **11,766,751,200** extra cuts in the triangle stage, **8,983,620,000** require all three triangle edges: dropping any one restores some extension on that same word. The diamond adds **934,157,088** more cuts. One literal saved donor word leaves lists {8}, {4,8}, {4,7,8}, {4,7}. The first triangle forces its second and third sites to 4 and 7; the final site has to differ from both. Removing either new exterior edge restores an extension.

The individual phases only change the following old edge ownerships in order: (2,8), (5,10), (15,18); then (15,30); then (2,8) back. In particular four complete draws exist, not just isolated requests for edges.

## Replay

    python replay-wide-rank9.py
    c++ -std=c++20 -O3 wide-count.cc -o /tmp/wide-count
    python wide-count-tables.py wide-rank9-33-180.json ../2026-12-15-sparse-dual-receivers/sparse134-donor.json | /tmp/wide-count

The geometry replay checks every rotation and native split, the unchanged two-Hajós-join proof of rank nine, exact edge relations across the four graphs, and the literal strict cuts. It requires NetworkX. For the count, each of the three small donor blocks emits a histogram of the seen-hue masks for the receivers, conditioned on the shared hue and the one cross comparison at each seam. The right-block tables have only two seam cases up to hue relabelling. Join by bitwise union, use Hall's criterion for a triangle, and for the diamond exhaust the distinct pairs of allowed hues across its shared edge. For a fixed pair, the two tips are independent and each simply needs a remaining hue. The tally counts each donor word once, not its extensions. Dividing by two identifies the two unpinned hue names after pinning the first seven-clique; both occur in every legal word.

A sample generated with exact seam weights guided the drawing search, but no number in the table is an estimate. No ten-colour witness is claimed.
