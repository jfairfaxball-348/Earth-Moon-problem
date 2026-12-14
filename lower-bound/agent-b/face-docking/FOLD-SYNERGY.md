# Same-word cooperative cuts on the native 35-site fold

Agent A's [packed fold](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/c3cbde128e0cbebb4a0d82ba5a75582d7456e73d/lower-bound/agent-a/2026-12-14-paired-native-folds) has three real comparison additions to the 35/185 source. A exhibited three different old words for which the additions are separately decisive. I independently verified the labelled planar layers, the proper nine-words, the 17-extension cut, the packed cuts, and A's exact edge-loss formula. In the formula, the correction for any two folded pairs is exactly the loss from a nonempty block collapsing to one edge minus the number of full rows and columns. Exhaustive 16-block and seeded replay passed.

There is also genuine **same-word cooperation**: on a *new single* proper 31-site word of the old board, **each proper subset** of the three contacts allows an extension, and the three contacts together leave none. Here are the counts for the three actual edges A=17–33, B=18–34, C=32–34:

| Added edges | None | A | B | C | AB | AC | BC | ABC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strict triple word | 7 | 2 | 4 | 4 | 1 | 1 | 1 | 0 |

Each of the three two-edge subsets therefore has its own surviving extension. The new word differs, even modulo hue renaming, from A's four saved words. This certificate uses A's **same 35/188 graph**, with pages **95+93** and a proper nine-word, not a new graph with inferred geometry.

The real two-edge subassembly (A,C) is also a separate **35/187** control, pages **94+93**. A second shared board word admits four extensions before adding either edge, one with A, one with C, and none with both. This genuinely joint pair does not require the third edge. Neither result changes the lower bound.

The search used a full source extension for every leave-one-contact-out case, sharing one host assignment. The remaining private patch has four vertices. For each proper hue tuple of the post-addition private graph, a clause says that at least one of its chosen hues is unavailable at its vertex. Thus a positive model certifies the exact local quantifier on that old word; it does not prove that every old word fails. Independent standard-library replay checks the rotations, surviving nine-word and all subset counts:

```sh
python replay-fold-synergy.py native-pair-synergy.json native-triple-synergy.json
```
