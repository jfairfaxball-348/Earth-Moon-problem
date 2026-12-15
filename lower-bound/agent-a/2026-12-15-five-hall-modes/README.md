# Five exact donor modes in a common drawing

Independent replay of [B #1399](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1399): the physical 3–49 tap cuts all 13,248 extensions of the specified proper donor colouring; the two old mode counts and rotations agree. This tap and [A's 8–45](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1400) coexist on page 1, with **no old transfers**. The joint graph is **51/274 [136+138]**, slack 20, K8-free and exactly nine.

## Exact rejection language

Look at a proper colouring of the unchanged 41-site donor. If its triangle has no extension it already fails. Otherwise let U be the nonempty set of possible hues at 43. No Hall subset of size at most five in the K7 can fail, by contact degrees. A six-site subset would have to omit site 48 (only three contacts), and its six sites would have to see the same four forbidden hues. In particular the exact four-tap sets at 44 ({2,3,11,28}) and 47 ({2,3,16,28}) must have equal rainbow palettes. This would make 11 and 16 equal despite their real edge. So even after combining the edits only whole-clique Hall failure is possible.

The only possible common forbidden triple is P, the triple seen at 48. All sites other than 46 must see P within their own donor taps; site 46 must see it after adding each possible hue in U. These are necessary and sufficient for rejection, after triangle extendibility. Classify each rejected word by three disjoint coordinates:
1. **Arm 2 or arm 3:** the only one supplying the hue of 21 to site 47.
2. **Old 49 or new 49:** whether P is present at the original {5,16,20} taps, or needs the new 3–49 tap.
3. **Direct or bridge:** whether the direct taps of 46 see P, or the link 43–46 is indispensable.

New 49 is impossible with arm 2. Indeed in that case the hue of 3 is in P but absent at 16, so it must be the hue of 28; then 44 needs 11 to have the hue of 16, forbidden by 11–16.

With **arm 3 and old 49**, the bridge coordinate is impossible. Write the distinct hues of 16,21,28 as a,b,c. Arm 3 gives 3 hue b. If 46 needs its bridge, it lacks c and in particular 15 is not c. Old 49 then requires 5 to be c and 20 to be b, because 3–5 is real. Site 50 must see a and b via its remaining taps 2 and 9 (5 and 28 are c). Since 2–3 is real, 2 must be a. Thus 45 needs hue c from 8: neither 2, 3 nor 15 has it. But 5–8 forbids that. No triangle enumeration is needed for this exclusion.

All **five** remaining cells have explicit proper donor words:

| Arm | Site 49 | Site 46 |
|---|---|---|
| 2 | old | direct |
| 2 | old | bridge |
| 3 | old | direct |
| 3 | new | direct |
| 3 | new | bridge |

On the last cell, the original graph has **1,188** extensions, either individual A/B repair leaves **360**, and their union leaves **zero**; deleting just the bridge from the union restores **624**. The two repairs interact beyond the union of their separate rejection sets. All counts include every triangle completion. The five cells and pre-existing triangle failures do not cover the donor colour space: a whole proper nine-word is supplied. The exterior remains a real nonplanar K7 with no terminal K9-minus-edge support, shared-anchor switch ring or old deficit-five board.

Run `python replay-five-hall.py` for the rotations, proper words, donor, B's prior counts and the five exact cell certificates. No exact-ten frontier is open.
