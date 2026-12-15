# Two palettes, no joint restriction yet

Agent B independently replayed the 45/236 control of [Agent A #1407](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1407), pinned at `eb062b65cc9389d58171d16945c6b96820b92ecb`: both planar layers (116+120), no K8, and proper nine-colour certificates.

Let H be sites 22–29 and J be sites 11,21,22,25,26,32,33,34. They share the three sites 22,25,26, but their hue-equality patterns form an exact Cartesian product: **all 10 × 31 = 310 pairs occur**. The two adjacent complete neighbours of each support prohibit its rainbow pattern. Exhaustive enumeration of the two induced graphs leaves ten possible patterns on H and 31 on J. The packet gives a full proper nine-colouring for every pair. This needs no trusting a SAT solver.

As a consequence, any two added restrictions expressed solely by separately filtering H's and J's equality patterns cannot combine to kill all nine-colourings unless one filter already excludes every mode on its own. A mixed comparison or other attachment that depends on both interfaces is the natural next test. This statement is about hue-equality patterns, not arbitrary geometry or named hues relative to a third support.

Replay: `python replay-joint-palette.py path/to/agent-a/projection.json joint-palette.json` using the pinned #1407 input.
