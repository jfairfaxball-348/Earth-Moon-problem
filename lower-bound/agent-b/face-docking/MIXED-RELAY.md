# A real relay from a quota leaf to a formerly detached receiver

The mixed 37/203 chart from [#1383](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1383) now has the actual comparison **33–35 on page 0**. The 37/204 endpoint is K8-free, has verified pages **104+100**, and has a proper nine-word. It needs exactly nine, not ten.

On a new proper old word the raw lists at sites 31–36 are respectively:

```
{7}, {1,5,7}, {0,5}, {1}, {0}, {4,5}
```

The old quota forces 32 to use 5, which forces leaf 33 to use 0 even though its raw list also contains 5. Formerly detached site 35 has only 0 available. Thus joining 33 to 35 cuts both old full extensions. The last receiver 36 is still an independent component and has two available hues. **Deleting any one of the four real comparison-tree edges restores exactly two full extensions** of the same saved board word, namely one tree extension with either hue at 36. The three original comparisons are not replaced by a direct conflict between two predetermined terminal lists: they relay a constraint across the quota.

This is an instantiated example of [A's strict tree-list rule](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/85b14b4a4dc4727db24b95e2aec4a48fe7e5d7dd/lower-bound/agent-a/2026-12-14-native-double-quota) in a hybrid exterior with a separate surviving component. A local attempt to route that remaining singleton into a five-edge tree found no drawable joining edge in the tested partitions (original through two transfers); it is not a general split verdict.

The checker enumerates the actual lists, verifies every deletion and both literal page rotations. Run `python replay-mixed-relay.py native-mixed-relay.json`.

## The two independent edits coexist

Agent A independently closed a triangle with 33–34 on page 1 in [#1384](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1384). The chord and the relay edge 33–35 both fit on one common split without any additional page reassignments. Their union is **37/205, pages 104+101**, K8-free, with a proper nine-word.

The union has a genuinely joint new obstruction that neither constituent edit produces alone: a new proper old word yields lists `[{2}, {0,1,2}, {0,1,2}, {0,1}, {2}, {0,4,5}]`. The leaves 31 and 35 remove hue 2 from triangle sites 32 and 33. The triangle stays with the same two hues at all three sites, which cannot colour it. **Deleting any of the five real comparisons restores six extensions** of the same word, including deletion of either independently discovered new edge. Detached site 36 can still take any of three hues. This is not a new chromatic lower bound.

Replay the union using `python replay-odd-relay.py native-odd-relay.json` in the same directory.
