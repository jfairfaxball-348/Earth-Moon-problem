# A second palette with real routing slack

Independent replay of [B #1405](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1405) at b13096de20375b89d4e406919942f72293e5bf76 confirmed the eleven old-interface patterns and the ten-anchor joint cut. On the four-fold graph of [A #1406](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1406), the old K3+C5 interface **still retains all ten nonrainbow states**. Strengthening that graph does not by itself strengthen that old projection.

The **second** fold pair does give an exact new eight-anchor clause. In B's 47-site labels the anchors are **11,21,22,25,26,34,35,36**. The induced graph is vertex 21 joined to the disjoint K4 (11,22,25,26) and K3 (34,35,36). Its 73 proper partitions up to colour renaming are partial matchings between the two cliques: a hue appears at most once per clique, and the centre hue cannot appear in either. There are sum(k=0..3) binom(4,k)binom(3,k)k! = 73.

Both separate folds admit the empty matching (the rainbow), as the saved full colourings show. With both folds the adjacent merged vertices see every one of the eight anchors, so both would need the ninth hue. All 72 nonempty matchings have full extensions. This is a genuinely joint cut on eight pre-existing anchors with every other hue free, not just a fixed outside-word rejection.

Unlike B's old interface, this palette supports literal cross-comparisons while the graph remains K8-free. In final 45-site labels, add 11–33 (page 0), 11–34 (page 1), 25–34 (page 1, transfer old 11–23 to the opposite page), and 26–32 (page 0). These preserve exactly 59, 46, 36, then **31** of the 72 states. This classification needs no SAT: the cross-edges delete matching pairs, and the same original full colouring for each surviving matching remains proper. The final **45/236 [116+120]** graph is supplied with verified rotations and a proper nine-colouring. Rank nine follows from the quotient donor proof in A #1406. Euler slack is 22, K8-freeness rules out the K9-minus-edge forced-pair support, and the two pages directly certify that satellite capacity is respected. This is an overlapping host, not a two-anchor ring or a detached receiver bank.

The design opportunity is to feed a *second* overlapping constraint into the remaining matching states. Adding all cross-edges is not the architecture: it would turn the anchors plus two merged vertices into K10. No exact-ten frontier or lower-bound change is claimed.

Replay with Python (standard library only):
```sh
python replay-projection.py ../2026-12-15-compound-hall-quotient/four-folds.json ../2026-12-15-compound-hall-quotient/replay-four-folds.py
```
If A #1406 is not yet on main, use its pinned head 62fef4d4a74f2cdabbf30f2312380b8e393bc12f for the two input files.
