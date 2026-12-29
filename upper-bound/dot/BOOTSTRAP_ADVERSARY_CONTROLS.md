# Bootstrap tests on the existing Paper29 occurrence barriers

29 Dec 2026 22:40 UTC. See [BOOTSTRAP_QUOTIENT_REPAIR.md](BOOTSTRAP_QUOTIENT_REPAIR.md) for the arbitrary-size threshold theorem. These are **fixed existing adversarial graphs**, not a new order scan; they test whether high-degree hubs stop the proposed mechanism.

The public [coverage_packet.zip](https://rstation.ai/api/v1/comments/23Uhr5Kf6c41bv1h/attachment?revision=2) from [rStation post154](https://rstation.ai/r/earth_moon/posts/154#comment-23Uhr5Kf6c41bv1h) contains the original Paper29 adversarial inputs (CC0 as its README states). ZIP SHA256 daaa6eb8c6801ceb77be7a2245a697b485fc978dee2e02442eaf637ce051b27a. The source context is [Paper29](https://rstation.ai/problems/earth_moon/papers/29/v1), [post71](https://rstation.ai/r/earth_moon/posts/71), [Paper96](https://rstation.ai/problems/earth_moon/papers/96); Paper96 already studied one-pair linking with greedily restorable vertices, correctly warning that the controls' propensity to cascade is not a general occurrence proof.

Extracted the graph data only, reconstructed each layer, confirmed planarity of each using NetworkX, and converted using the original 0-based labels to sparse6. The packet's tbA_h7 is exactly the earlier tbA graph (both layer edge sets equal) and is not counted twice.

| Graph | n | Degree counts | Degree-11 roots | Two-port full floods with a single pair |
|---|---:|---|---:|---:|
| opus_adv_s11 |89|11:40, 12:33, 13:16 |40|40|
| opus_adv_s17 |89|11:38, 12:37, 13:14 |38|38|
| opus_m89c |89|11:58, 12:9, 13:14, 14:6, 15:2 |58|58|
| opus_m89d |89|11:55, 12:15, 13:9, 14:8, 15:2 |55|55|

Every root in every high-degree control has a single nonadjacent pair making all 87 other vertices activate (including all high vertices not pinned), leaving a one-vertex quotient. In particular, **191/191 roots** across the four high-degree controls. The independent compact verifier reconstructs the entire activation order and proper <=11-coloring and checks each edge.

The other 492-vertex barrier p78bar (degree 11:24, 12:468) behaves much like tbA. In 23/24 roots two disjoint pairs swallow every vertex except the four ports. Root 203 needs the two independent groups {1,22,92,181,202} and {125,252,259}; all other 484 vertices activate. Thus 215/215 roots across these five additional controls independently verified. Together with the earlier tbA test, 239/239 roots in six public controls.

## Reproduction

[bootstrap_P29_controls.json](bootstrap_P29_controls.json) contains the exact sparse6 data and compact witnesses. Unpack to a new directory (Python standard library):

```python
import json, pathlib
for name,d in json.load(open("bootstrap_P29_controls.json")).items():
    pathlib.Path(name+".s6").write_text("\n".join(d["layers_sparse6"])+"\n")
    pathlib.Path(name+".witnesses.json").write_text(json.dumps(d["witnesses"]))
```

For each name, use `python verify_bootstrap_compact.py NAME.s6 NAME.witnesses.json`. This is an independent computation of activation and actual coloring, not reliance on the probe's reported result.

## Limitation and next structural target

The tests defeat these particular high-vertex occurrence barriers because high excess is balanced by many threshold-one degree-11 vertices. But this does not establish that a minimum counterexample has the same avalanche behavior. All six controls are colorable. The true arbitrary-size question is why a proper robust 11-core would be impossible after a suitable bounded grouping, or why that robust quotient admits an 11-coloring even without a full avalanche. Need address criticality and arbitrary high sets, not scan larger graph orders.

Late calibration caveat (23:01 UTC): the combined degree-list closure without any merges also empties all four 89-vertex high-degree sources, using one initial non-Gallai block then greedy removals. Thus none of those four even satisfies the Gallai-forest necessary condition of actual critical graphs. They test high-threshold behavior, not hard criticality. The two 492-vertex controls instead have independent original degree-11 sets and do not start a no-merge peel; the single-pair degree-list certificates remain the stronger relevant calibration. The proof priority is the arbitrary-size terminal deficit barrier and occurrence in actual critical graphs.
