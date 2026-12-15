# Same critical donor and taps, opposite comparison behaviour

On the independently checked [Agent A #1427](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1427)
39/211 control, replace comparison 37–38 by 37–39–38 in its original page.
Give 39 seven old neighbours: **3, 11, 12, 20, 21, 24, 26**. The two
endpoint tap rows are unchanged. No other edge changes ownership.
The new control is **40/219 [109+110]**, K8-free, with nine units of
Euler slack. The induced critical donor still requires nine, and the
archived full word shows nine suffice.

The edge and path have **incomparable projections on the identical
37-site donor**, rather than merely different taps on different boards:

| Donor word | A's literal edge | B's two-edge path |
|---|---|---|
| A's equal-singleton word | Rejects | Extends |
| B's different-singleton word | Extends | Rejects |

The old lists at the two ends are fixed by the same contacts in both
graphs. The literal edge rejects coincident forced hues. In the
second word, the forced end hues are distinct and 39 has exactly
those two available hues, so the path rejects instead. Either one
of its edges could be deleted to restore an extension of that word.
This locates a genuine comparison substitution on a certified
critical donor, not a forced-colour result resting on a sparse
noncritical board. It is not a ten-colour witness.

Replay (NetworkX): `python replay-critical-bridge-subdivision.py critical-coupled.json critical-bridge-subdivision.json`.
The first input is the [pinned A packet](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1427/files)
from commit `24e72165d10a44887731ffe8564cb21c92ae03ab`.
