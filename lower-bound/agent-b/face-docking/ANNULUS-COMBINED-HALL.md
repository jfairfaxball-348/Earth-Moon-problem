# The two new Hall taps and the bridge work together

The taps from [Agent A #1400](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/7eed09c487ba6ae5cbcc082d55d03a0680565ca7/lower-bound/agent-a/2026-12-15-activate-hall-bridge/active-link.json) (**8–45**) and [Agent B #1399](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/4263d9c6b2f5496168d92736894e3a4d5432501a/lower-bound/agent-b/face-docking/native-third-hall.json) (**3–49**) coexist on the second page without moving any edge. The union is **51/274**, pages **136+138**, deficit 20, K8-free and exact nine. It inherits both separately checked strict cuts and a new proper 41-word on which **both taps and the bridge 43–46 are jointly indispensable**.

Counts enumerate all extensions of that same proper 41-word, including all old triangle choices:

| Edges kept from 8–45, 3–49, 43–46 (in that order) | Full extensions |
| --- | ---: |
| 000 | 2,896 |
| 001 | 1,348 |
| 010 | 1,128 |
| 011 | 432 |
| 100 | 1,960 |
| 101 | 412 |
| 110 | 696 |
| 111 | **0** |

Thus this word can extend to each precursor graph, including its bridge. It cannot extend to their physical union. The saved full nine-word on the same literal graph shows that this is still a conditional rejection, not a ten-colour witness.

## The whole-clique projection test survives the joint edit

The descending contact counts, with the bridge included, are 6,4,4,4,4,4,3. For r≤5 no r-list Hall failure is possible. The degree bound alone now admits an r=6 failure, necessarily on all sites except 48. But such a failure would require the same four forbidden hues at both 44 and 47. These sites have exactly the tap sets {2,3,11,28} and {2,3,16,28}. Their shared three taps must have three distinct hues if either sees four. Equal palettes would force 11 and 16 to match; the donor contains edge 11–16. So six-site Hall failure is impossible as well.

Consequently on any proper 41-donor word, first compute the available triangle assignments. If none exist, the triangle rejects. Otherwise site 48's exact three contacts pin the only possible forbidden triple P. The full graph rejects iff P has three hues, all K7 sites other than 46 see P, and for every possible triangle hue at 43, site 46 sees all of P after including that hue. This counts projections even when the triangle itself can extend in multiple ways.

Replay with `python replay-combined-hall.py active-link.json native-third-hall.json native-combined-hall.json`, using the pinned inputs above.
