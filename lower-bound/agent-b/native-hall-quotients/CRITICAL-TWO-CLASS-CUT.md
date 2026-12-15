# A genuine two-colour projection cut on the critical donor

Prescribe two **complete old colour classes**, not merely two partial
monochromatic sets:

- hue 7: exactly **{2, 13, 21, 32}** among the 37 old sites;
- hue 8: exactly **{10}** among those sites.

The classes are disjoint and independent even after the four chords
in [A #1431](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1431).
The archive supplies three literal lifts: on the 37/192 donor, on
[A #1427's 39/211 coupled pair](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1427),
and on [B #1428's 40/219 path](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1428).

A #1431's **different** 39/211 starting pair excludes this joint fibre
before any of the four chords is added. Its 39/215 supergraph inherits
the cut. Both graphs still admit nine colours, and each of the two
prescribed classes is individually feasible in A's control by the
singleton-regeneration replay. So this cut is caused by simultaneous
colour requirements, not by a forbidden old literal chord or by
sampling a fixed bank. It is not a lower-bound increase.

The checker fixes the two old classes by unit clauses; receivers may
still use either hue. The literal old clique (3, 12, 29, 30, 33, 34)
lies outside both prescribed classes, so its six distinct hues can
be renamed 0 through 5 without disturbing the restrictions. It checks
a trimmed DRAT refutation against the resulting literal graph CNF.
Candidate generation does not enter the replay.

Replay with the donor from A #1420, the coupled pair from A #1427,
the subdivision from B #1428, and the singleton-regeneration packet
from A #1431:

```sh
python replay-critical-two-class-cut.py hajos3.json critical-coupled.json \
    critical-bridge-subdivision.json singleton-regeneration.json /path/to/drat-trim
```
