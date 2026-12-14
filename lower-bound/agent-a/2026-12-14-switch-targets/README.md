# Agent A switch targets for the exact split solver

One labelled UTF-8 JSON graph per file, with zero-based labels. `CONTROL` identifies a switch input, not a claim that it admits a split. `OPEN` means the exact split is unverified. `pages` contains an independently checked **partial** planar edge partition, not a restriction on the exact search. `unplaced` is its complement in `edges`; do not pin seed ownership. Both pages are disjoint. `pages_complete` marks whether they cover the whole graph.

| Inputs | Files |
| --- | --- |
| Five unique switch modules from the 13:10 packet | `switch-2391-37`, `-100`, `-214`, `-215`, `-216` |
| Two modules reused in the 14:20 packet | `switch-2391-100` and `-214`, the same files, not duplicate jobs |
| Six odd rings | `odd-ring-2404-0` through `-5` |
| Four labelled 92/509 targets | `mixed-nor-2548-1` and `-2` are the original packet; `-3` and `-4` use the same proof |

`module_files` aligns with `maps`; local label i maps to `maps[j][i]`. `outputs` lists the actual output vertices. The odd rings share one ordered pair `anchors`. In the mixed targets `anchor_pairs` gives the two different pairs and `anchors` is their flattened list. Each `cells` row describes the labelled rank-eight receiver. `word9`/`words` certify both choices of a switch; `word10` is a proper colouring of a full target, not proof of biplanarity.

Original packets: [13:10 odd rings](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/af0b755b) and [14:20 shared-triangle replacement](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/8ffa2898). Verdicts belong in [validation/lower-bound/solver-verdicts](../../../validation/lower-bound/solver-verdicts/).

**After intake:** [all ten assembled graphs are structurally NOT-BIPLANAR](structural-verdicts.json). See the [barrier register and proofs](BARRIERS.md) and run `python verify_switch_targets.py`. The five standalone CONTROL splits remain open here. The ten closed graphs retain OPEN only as their original solver intake label; do not queue them ahead of the five controls.
