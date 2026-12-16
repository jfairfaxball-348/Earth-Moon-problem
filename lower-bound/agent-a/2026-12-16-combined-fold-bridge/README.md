# A native bridge that cuts a surviving combined-fold word

Start from Agent B's [combined 29/156 fold and 30/165 remount, #1517](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1517). Release old comparison **(1,13)**, not an edge of the underlying 29/134 rank-nine donor. Place two new receivers with eight old neighbours each and join the receivers by a real edge. The resulting **31/172** graph has a proper nine-word and explicit planar rotations. It is K8-free and has Euler slack 2; this is a test of the bridge mechanism, not a new exact-ten frontier.

**The bridge does something neither isolated receiver nor B's old remount can do.** The saved donor partition extends B's 30/165 and gives each new receiver the singleton list {8}. Each isolated receiver can be coloured; joining them makes extension impossible. This rejection is independent of the released old comparison: the saved word satisfies it.

| Scope | Old donor partitions before the receiver check | Rejected solely by the bridge |
|---|---:|---:|
| Original B 29/156 old comparisons (colour-logic comparison only) | 24,336,879,048 | 24,419,088 |
| Actual 31/172 after releasing (1,13) | 29,302,307,496 | 24,419,088 |

There are no empty lists because the receivers each have only eight old contacts. The actual 31/172 admits 29,277,888,408 partitions: the release admits **4,965,428,448** new partitions, and none is rejected by this bridge. So this is a genuinely complementary cut but a bad exchange overall. Do not search this chart just because it has one edge of release: co-design the receiver aperture before imposing the old comparisons.

In the checked rotations of both B splits, including legal single transfers, two-step transfers, and direct cross-page swaps, there was no two-receiver mount with eight old contacts each and the bridge without releasing a comparison. With one release there were ten support pairs in the returned rotations. This is scoped to those rotations, not an exclusion of all embeddings or all biplanar splits.

Register: no K8 (hence no K9-minus-edge shield), no shared switches and no bank of satellites; one connected exterior. After releasing the comparison the original 29/134 donor remains. Both the geometry and the common-missing-hue argument must hold together; the count with the old comparison restored is **not** a biplanarity claim.

## Replay

    python replay.py
    python pair_count.py pair-0-remount.json

The replay also verifies that the blocked word is a proper nine-word of B's remount. For the count, each block records two seen-hue masks; right-block tables are reused under a single hue permutation. After joining the masks, if both lists are nonempty an edge between the receivers fails exactly when they are the same singleton. The script prints eligible old partitions, empty-list cuts, bridge-only cuts, survivors, and the number of normalized right states. It also counts the same receiver neighbours on the original comparisons without claiming a planar split for that graph.
