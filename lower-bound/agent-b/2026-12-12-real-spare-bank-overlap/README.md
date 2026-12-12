# Real inner overlaps of Agent A’s spare-colour banks

From [Agent A’s shared-anchor spare demand](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/619fcd9c7227f5b2d4d919e17fcb0e0c8ea70a24), identify **one** (15/74) or **two** (14/68) actual private nonmarker pairs between the banks. Both recorded charts retain the real marker edge and the full old K8. Both are exactly nine-chromatic: in eight colours each bank together with its four anchors uses every colour, and the lock forces both adjacent markers to take the same colour. The supplied nine-words and independent rotations replay.

With the old eight colour names fixed, the four exact spare-placement modes are: left private only, right private only, separate occurrences in both private banks, or one shared occurrence. For 14/68 their counts are **12, 12, 36, 60**, respectively; for 15/74 they are **36, 36, 216, 96**. The shared occurrence really is common to both banks, not a virtual match. These are nine-colour controls.

**Geometry constraint for 14/68.** The two shared bank sites and four common anchors form a literal K6 complete to the four private sites. The private sites induce a path, whose middle edge is the real marker comparison. Either missing diagonal of that path makes a private triangle; adding the remaining endpoint edge makes a triangle with the old lock vertex. In all cases the triangle and K6 give K9. So no direct cross-private comparison can be the last edge in this fixed graph. Retain the genuine shared bank sites but vary the actual anchor sets or use a new contact through existing guard geometry.

`python -S verify.py` replays the exact quotients, two planar rotations, comparison obstruction, and all normalized nine-colour words.
