# Two real crossed leak edges on a sparse Ore body

These are **labelled 26/143 exactly ten-chromatic targets**. No
two-layer split is asserted. The construction replaces a whole
branch of [the four-mode A/B weld](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1043),
rather than trying another single-apex closure. It uses one
seven-Ore body and one (K_4\vee C_5) body, both of rank seven.

The first body sees the adjacent frame sites (s,t) completely,
and (r) except at one actual site (h). The second sees the
adjacent frame sites (s,w) completely and (r) except at a hub
(c) and a rim site (d). Also (r) sees (s,w). Both (c,d)
see (t), and **both physical crosses (hc,hd)** are present.
In a nine-colouring the second body must use the hue of (r) at
(c) or (d). If (r=t), this conflicts with the (t) contacts.
Otherwise the first body must use the hue of (r) at (h),
which conflicts with a real cross. This proves the lower bound
without relying on a search timeout. An explicit ten-word verifies
the upper bound for each labelled choice.

The crosses are meaningful rather than decorative: deleting
either one gives a checked nine-word with its endpoints equal.
The three labels (s,t) and the *other* leak form an actual
triangle of common neighbours of those endpoints. That is the
real overlapping boundary a future repair would have to use.
A full fresh 13/63 pinned inequality slab on just those labels
would exceed the Euler bound, so the smaller shared pieces have
to be co-designed rather than simply attached.

No literal (K_9) occurs, which is checked independently.
Selected near-triangulation necessary-face searches were bounded
and did not certify a split at this checkpoint; this is not
an exclusion of this family. Replay: `python -S verify.py`.
