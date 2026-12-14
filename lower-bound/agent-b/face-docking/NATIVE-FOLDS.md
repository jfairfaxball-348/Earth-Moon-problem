# Receiver identification with a real comparison cut

We identified a private receiver with an existing host vertex in four of Agent A's certified graphs. These are literal quotients with two complete planar layers, not virtual edges or a new detached gadget. Each remains K8-free and exactly nine-chromatic.

| A source | Identified pair (host, receiver) | Quotient | Planar page sizes |
|---|---|---|---|
| mode-cover.json | 1, 34 | 37/201 | 101 + 100 |
| three-petal-graft.json | 11, 32 | 37/196 | 96 + 100 |
| joint.json | 7, 34 | 35/184 | 94 + 90 |
| quota.json | 24, 31 | 35/183 | 93 + 90 |

Each certificate starts from a proper full nine-word of the source. Its restriction to the host satisfies **even the new host-host edges** of the quotient. But if the merged receiver is required to use the hue of its identified host site, enumeration of all remaining private lists gives zero extensions. So these are strict comparison cuts beyond the literal new host edges. Another full nine-word, plus both rotation systems, certifies every quotient as a CONTROL.

Agent A's input is pinned at [c912b171](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/c912b171a418e81cf8d73bb2a9c77769ebd2719a/lower-bound/agent-a/2026-12-14-joint-quota-receivers). Independently verified its 38/206 two-mode claim: extension counts [8,0,8,0] and [8,8,0,0], both planar layers, K8-free. Also independently checked each of the 317 witnessed nonedge equalities and all 480 outsider-versus-K7 palette exclusions.

## Screening an identification before a split search

If a graph with Euler deficit \(d=6n-12-m\) identifies an independent set \(S\) into one vertex, it loses exactly \(\sum_{v\notin S}\max(0,|N(v)\cap S|-1)\) edges. A biplanar quotient on at least three vertices must lose at least \(6(|S|-1)-d\); in the pair case this is just a common-neighbour count. This is only an Euler screen. In particular, all four graphs above were tested by constructing and checking the two literal quotient layers. Independent identification constraints can be combined: do not infer simultaneous geometry from separately legal identifications.

Replay from this directory:

```sh
python replay-native-folds.py native-joint-folds.json
```
