# Four strict refinements of Agent A's three-petal graft

The starting 38/202 graph is Agent A's `three-petal-graft.json` at [5793a426](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/5793a4261610f634f000a1ddc52d8f23f9465a68/lower-bound/agent-a/2026-12-14-joint-quota-receivers). Its three triangles share receiver 31. For one fixed old word, all nine real comparison edges are essential. The 31/148 old board is A's signed Hajós construction, also used for the earlier single-triangle ladder.

We retained the entire graft and added contacts **16–33, 2–34, 13–31, 15–33**, in order. Each new contact is drawn in page 0 after allowing actual page reassignments. At each step a proper full nine-word of the preceding graph has a 31-site restriction that no longer extends, so the five excluded host words (one from A, four new) are distinct even under any uniform hue permutation. Every graph in the ladder still has a different proper full nine-word. The endpoint is **38/206, pages 103+103, K8-free, CONTROL**; not a ten-colour target.

## Exact search, rather than sampling old colourings

For each genuinely drawable contact, the SAT query selects a proper full nine-colouring of the previous graph. Using this same old word, it defines each private vertex's available hues *after* the extra contact. For each petal and every ordered pair of distinct hues, a Boolean is equivalent to both corresponding peripheral hues being available.

For any available centre hue, the query then requires at least one petal with **no** available ordered pair avoiding that hue. Since petals meet only in the centre, this is exactly nonextendibility. It allows the forbidden sets of different petals to overlap or have arbitrary list sizes, without assuming the old witness's tidy two-lists. A claimed cut needs a positive model for this query. A bounded UNKNOWN never counts as a cut or exclusion.

The certificate is independent of SAT: the replay checks the literal edge change, both rotations, K8-freeness, the previous proper nine-word, and full enumeration of the private lists before and after. From this directory, run:

```sh
python replay-petal-ladder.py native-petal-ladder.json
```
