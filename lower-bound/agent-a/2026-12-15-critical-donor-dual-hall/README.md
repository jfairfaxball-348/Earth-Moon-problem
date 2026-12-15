# Active coupled pair on a vertex-critical donor

The symmetric **37/192** nine-critical graph of [A #1420](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1420) survives unchanged as the induced graph on sites 0–36. Add receiver 37 on old sites **0,1,2,4,6,8,10,11,12**, receiver 38 on **0,3,5,7,11,12,20,21,29**, and the comparison 37–38. In the saved drawing move old edge 2–6 from page 1 to 0 and move 11–12 from page 0 to 1. The resulting **39/211 [106+105]** has Euler slack **11** and no K8. Both receivers have total degree ten. The graph is still exactly nine: the unchanged donor needs nine, and the packet contains a proper nine-word.

The three saved donor words demonstrate distinct effects: the left receiver sees all nine hues, the right one sees all nine, or both miss the same single hue and only the new edge rejects. All **nineteen** new edges are individually essential to the projection: for each, a proper old nine-word fails before deletion and extends after deleting only that edge. These are not claims of whole-graph chromatic criticality.

This moves the native coupling of [A #1425](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1425) onto a certified vertex-critical donor; it is not a third drawing of the same sparse host. The connected exterior is above the degree-nine budget in [A #1422](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1422), has no K9-minus-edge support, and is neither a satellite bank nor a shared-anchor switch ring. No exact-ten solver run was requested.

Python-only replay:

```sh
python replay-critical-coupling.py hajos3.json
```

Use [the pinned donor](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/05c69cc1ee4e43604f92f154b7c65fc1dc15fd9c/lower-bound/agent-a/2026-12-15-triangle-overlap-critical/hajos3.json). Its nine-critical certificate and replay are in the same directory.
