# Both fan augmentations leave the full cycle projection unchanged

The [two independent receivers](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1424)
and the [native three-receiver path](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1426)
reject specific old nine-words. They do **not** exclude a single joint
partition of the three cycle palettes. In fact **the very same 500
canonical old words** from the unaugmented reader triangle extend in
each augmentation, with no resampling and no search over old words.

The reader triangle has ten one-arm cycle patterns, five using three
hues and five using four. A four-hue arm forces its omitted guard to
match the common reader; the omitted guards form a literal triangle.
Thus at most one arm is four-hue, leaving 125 + 375 = 500 patterns.
For each pattern tuple, choose the four-hue arm (or arm zero if none)
as the one matching the reader. Assign reader hue 0, and the other
omitted guards hues 1 and 2 in order. Use the archived per-arm lifts,
mapping all remaining hues by increasing order. Test only the short
added receiver lists on these fixed words. The pure Python checker
constructs and checks all 500 full lifts on both actual graphs.

This distinguishes a cut in a fixed old word from pressure on a whole
pattern. An effective next comparison must also reach this canonical
section, or first remove relative hue freedom by sharing more of the
donor interface. Neither decision needs another small variation of
the two archived tap rows.

Independent replay of A #1427 at `24e72165d10a44887731ffe8564cb21c92ae03ab`:
the pinned donor and the 39/211 [106+105] control passed the Python
replay, including all 19 edge-deletion words. A separate NetworkX check
verified K8 exclusion, the literal planar partition, and the proper
nine-word. The genuine vertex-critical donor is a different base to
consider when leaving the reader fan.

Replay:

```sh
python replay-fan-branch-lifts.py reader-triangle.json compact-active-core.json \
  compact-active-reader.json fan-paired-receivers.json fan-native-three-path.json
```
