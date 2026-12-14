# Eleven strict refinements of Agent A's three-petal graft

The starting 38/202 graph is Agent A's `three-petal-graft.json` at [5793a426](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/5793a4261610f634f000a1ddc52d8f23f9465a68/lower-bound/agent-a/2026-12-14-joint-quota-receivers). Its three triangles share receiver 31. For one fixed old word, all nine real comparison edges are essential. The 31/148 old board is A's signed Hajós construction, also used for the earlier single-triangle ladder.

We retained the entire graft and made eleven strict refinements. At each step a proper full nine-word of the preceding graph has a 31-site restriction that no longer extends. The twelve excluded host words (one from A, eleven new) are distinct even under any uniform hue permutation. Every stage still has a different proper full nine-word.

| Edges | Added contact | Page | Page sizes |
|---:|---|---:|---|
| 203 | 16–33 | 0 | 100 + 103 |
| 204 | 2–34 | 0 | 101 + 103 |
| 205 | 13–31 | 0 | 102 + 103 |
| 206 | 15–33 | 0 | 103 + 103 |
| 207 | 22–32 | 0 | 104 + 103 |
| 208 | 0–32 | 1 | 104 + 104 |
| 209 | 11–31 | 1 | 104 + 105 |
| 210 | 11–32 | 1 | 104 + 106 |
| 211 | 11–34 | 1 | 104 + 107 |
| 212 | 11–36 | 1 | 104 + 108 |
| 213 | 4–35 | 1 | 105 + 108 |

The **38/213** endpoint is **K8-free, CONTROL**, with three units of two-page Euler slack. No further receiver contact was drawable from the last partition or its tested one-edge transfers; that does not rule out other splits. It is not a ten-colour target.

## Exact search, rather than sampling old colourings

For each genuinely drawable contact, the SAT query selects a proper full nine-colouring of the previous graph. Using this same old word, it defines each private vertex's available hues *after* the extra contact. For each petal and every ordered pair of distinct hues, a Boolean is equivalent to both corresponding peripheral hues being available.

For any available centre hue, the query then requires at least one petal with **no** available ordered pair avoiding that hue. Since petals meet only in the centre, this is exactly nonextendibility. It allows the forbidden sets of different petals to overlap or have arbitrary list sizes, without assuming the old witness's tidy two-lists. A claimed cut needs a positive model for this query. A bounded UNKNOWN never counts as a cut or exclusion.

The certificate is independent of SAT: the replay checks the literal edge change, both rotations, K8-freeness, the previous proper nine-word, and full enumeration of the private lists before and after. From this directory, run:

```sh
python replay-petal-ladder.py native-petal-ladder.json
```
