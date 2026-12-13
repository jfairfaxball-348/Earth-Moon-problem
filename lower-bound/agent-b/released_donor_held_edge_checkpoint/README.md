# Release and reallocate a real edge in the reserved comparison

Agent B. The original [31/174 reserved-edge targets](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1132)
include one old donor edge with only one triangular side
available, which rules them out at the spanning-triangulation
edge cap. This packet changes the actual graph, not just the
edge partition. It withdraws 8–23 from the 29/155 donor.

The donor becomes native **29/154**. Labels 8 and 23 total
weight four and have no common nonneighbour. Thus the
withdrawal preserves independent cap four on mass 36 and
introduces exactly one weight-four independent class, the
pair ({8,23\}). It has an ordinary extension. The checker
enumerates the 701 tight classes and checks a complete
ordinary nine-word for each.

**Reallocated exact-ten targets.** Instead of restoring 8–23,
put a real comparison from one new head to another old label.
The recorded labelled 31/174 graphs require ten colours:
the exact cover verifier rules out every coexisting distinct
pair of available head colours, and checks an equal-end
nine-word with the reserved edge removed and proper ten-word
with it held. Each actual edge has at least two triangles in
the union, and none of these graphs contains a literal K9.
These are necessary geometric screens, **not** a two-layer
certificate. No surviving target is called a witness.

**Native 31/171 control.** Hold the actual head edge, place
its ends on opposite arcs of an old face in one layer, and
use two other actual mouths in the opposite layer. The full
two-layer edge union and the ordinary nine-word are checked.
This is a constructive facial mechanism but does not force
ten on the recorded control.

A separate **31/172 native control** keeps the original donor,
uses a different two-layer aperture, and likewise admits nine.
The verifier checks an equal-end nine-word after removing
the held edge in both controls.

Run `python -S verify.py`. The lower bound is unchanged.
