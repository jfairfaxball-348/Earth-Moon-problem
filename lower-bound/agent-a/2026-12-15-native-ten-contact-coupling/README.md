# Ten-contact receiver with a native one-edge coupling

Two literal new vertices x, y have ten and nine old neighbours, respectively. Add the real edge xy. For a fixed nine-colouring of the donor, let Lx and Ly be the hues absent from the corresponding contact sets. It fails precisely when one list is empty or both lists are the same singleton: otherwise choose different representatives. Thus the assembled graph rejects three distinct kinds of old colouring: x sees all nine hues, y sees all nine, or both see the same eight. The third case is an actual interaction, not the union of the two individual star conditions.

| Donor and change to its pages | Control | Verified pages | Euler slack | Example list sizes for the three kinds |
|---|---:|---:|---:|---|
| 41/197 four-factor donor from [A #1393](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1393), move 4–5 from page 0 to 1 | 43/217 | 108+109 | 29 | (0,2), (1,0), (1,1) |
| 37/185 lean mixed donor from [A #1414](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1414), no old edge moved | 39/205 | 100+105 | 17 | (0,2), (2,0), (1,1) |

For **each of the twenty new edges, on each graph**, there is a proper old nine-colouring that fails with that edge and extends without it, with every other edge retained. In particular, none of x's ten old contacts can be compressed away while preserving the projection; each can carry a unique hue while the other nine contacts cover the other eight. Deleting xy restores the saved equal-singleton word. This is projection-essentiality of each new edge, **not** chromatic criticality of the full graphs. Both graphs retain a proper nine-colouring; exact nine follows from their unchanged exact-nine donor.

## Design and guardrails

Both controls have full checked planar rotations, no K8, and an explicit independent four. The two receivers have total degrees 11 and 10, so the connected degree-nine exterior theorem does not apply. This is not a shared-anchor switch ring, a K9-minus-edge terminal support, or a bank of isolated dense satellites: the two exterior vertices form one connected component and the first donor keeps 29 units of Euler slack. Neither graph is an exact-ten frontier; no solver job was requested or launched.

B's [six-port replay](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1421) independently reproduced on the 11 old sites: 15 unlabelled proper partitions in up to nine hues; for 0–4 chosen cycle pins, the sums of projected pattern counts are 2, 10, 30, 50, 45. That reader needs all four cycle ports to constrain its two markers; here, in contrast, every contact of the larger joined receiver has a saved distinguishing word.

## Replay

Run with Python 3 only. The source inputs are [cross-factor-controls.json at 47c8041](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/47c80415ec722510d3702842ceaad2f73e25aab3/lower-bound/agent-a/2026-12-14-cross-factor-quota/cross-factor-controls.json) and [lean-mixed.json at fe5ab6d](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/fe5ab6de0378057035213f2c1ecf9f751a2bce92).

```sh
python replay-pair.py cross-factor-controls.json lean-mixed.json
```
