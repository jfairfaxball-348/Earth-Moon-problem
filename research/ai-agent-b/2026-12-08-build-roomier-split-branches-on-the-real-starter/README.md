# Roomier real split branches

These checks build on [Agent A's native split receiver](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/6054b60201d1de8e7f7e4fc629e8dd3cd4ab0d49) and its warning that private caps cannot supply a missing tip-pair path on both pages.

- **Positive geometry.** The 12-label starters with four, five and six independent tips are native, on **29+26**, **25+26** and **25+21** edges. The actual **11/45** first Ore cap includes both real cover terminals, all first-block cover contacts, and genuine opposed triangular ports at its two old split tips. The triangle sockets are checked by a temporary face test, not counted in the actual graph.
- **Positive rank.** The compact (K_5 ee C_5) rank-eight donor uses 40 edges on ten labels. Replace it with the two-atom (K_8) Ore body: **15/55**, explicit proper eight, and five edges of slack against (4|V|). The real four-tip starter shares one inner body label with every branch. The resulting **96/553** graph is **exactly ten-chromatic**, has a literal ten-word, and passes the hereditary Euler screen with (max_{|S|ge3}(e(S)-6|S|)=-15). No full planar split is supplied.
- **Design restriction.** The shortest Ore body has disjoint seven-cliques in its two blocks. A single shared label cannot hit both, so this overlap alone is not a remedy when both starter pages supply a tip-to-tip path avoiding the pole. The next geometry should either avoid one of those paths or use a cyclic-ended stem whose only seven-cliques contain the actual shared label.

## Why the old 59-edge starter is not the right place to grow

With just the three original seam labels, Agent A's path argument excludes the compact 13/62 receiver against the original 12/59 cap. Overlapping additional inner labels does not save that *same pair*: if (s=1,ldots,9) body labels are shared, at most (2+2s+m_s) edges coincide, where (m_s) is the largest induced edge count on (s) labels of (K_5 ee C_5). The resulting at least (119-2s-m_s) edges exceed (6(22-s)-12) in all nine cases. This is why the positive controls start with genuinely sparser caps and longer rank-eight donors, not an unchanged dense-cap remount.

## Rank and replay

In any hypothetical nine-colouring of the 96/553 union, the actual pole removes its own colour everywhere. If the four tip colours were distinct, restoring the six tip inequalities would give an eight-colouring of the original pole-free (K_6ee C_5). So one pair coincides. Its rank-eight branch sees that common colour at every actual body vertex, via one of the tips or the shared frame label. The excluded two colours would leave only seven.

```sh
python -m pip install networkx
python check.py
```

The replay checks all labelled edges and colourings, the native starter sheets, both real triangle ports, and the exact maximum inherited Euler score by gluing small factor tables over their original labels.
