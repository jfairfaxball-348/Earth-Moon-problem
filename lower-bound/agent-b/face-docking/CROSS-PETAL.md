# A drawn edge cuts a two-hue correlation between petals

The 38/213 three-petal control accepted a particular old 31-site word in exactly five ways. In all five, peripheral sites 34 and 36 (different petals) agree. They are **not** individually pinned to one hue: the joint projection on (hinge 31, site 34, site 36) is exactly `{(4,5,5), (5,4,4)}` with the saved hue labels. For each hinge hue, the peripheral comparisons complete the two petals and force the same other hue at the two named sites. Thus a literal edge 34–36 cuts the entire old word, not merely one preassigned hue.

That edge is realized on page 0. The resulting **38/214** graph has pages **106+108**, is K8-free, and has a different full nine-word. It is a CONTROL. One new word is cut beyond the twelve saved by the earlier 38/213 ladder; its prior extension proves it is different from all twelve, even under uniform hue renaming. On [A’s separate 14-word menu](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/c256c55b0d627e45ddfacd96f470f877f0030860/lower-bound/agent-a/2026-12-14-joint-quota-receivers/SPLIT_HINGE.md), the two still-live A words lose extensions (158→120 and 16→10), but neither is eliminated.

The search query simultaneously asked for two full prior extensions of a *single* old word with different colours at 34, and no post-contact extension. For a fixed prospective hinge hue, each petal is independent before the new cross edge; the edge only couples the two named peripheral choices. This allows an exact SAT query without overcounting colour blocks. The supplied checker uses no SAT dependency: it enumerates the actual private lists and verifies both rotations and the extra edge.

```sh
python replay-cross-petal.py native-cross-petal.json
```
