# Activate a bridge that previously could not cut a donor word

Independent replay of [B #1397](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1397) at 82fa9dae8039444719b6503a1d4dbd6df193e25d: the exact common 51/272 graph agrees with [A #1398](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1398). Counting over **all** triangle assignments on its two fixed proper 41-words reproduces 1,152 and 7,296 extensions after the respective single-arm deletions.

## Why the bridge formerly removed no whole old word

For the fixed 51/272 assembly a proper Hall subset of size r<7 cannot fail, even with the link 43–46 counted as an extra contact: the r-th largest contact degree is less than 10−r. Thus for any proper precolouring of the 44 old sites, the link can remove the last K7 extension only if it fills the last missing hue h of a common forbidden triple at site 46. Every other K7 site sees the triple already.

The exact taps {16,21,28} at site 48 imply h is the hue of 28, since 16 and 21 are already taps of 46. At site 45 the exact trio {2,3,15} uses the same palette. Site 15 is also a tap of 46, so its hue is not h, and exactly one of 2 and 3 uses h. Then the site-47 taps {2,3,16,28} can contain the hue of 15 only through 16. But 15–16 is an actual old edge. This contradiction proves the link never turns a proper 44-word from extendible to non-extendible, independent of drawings and therefore also on projection to 41. It may still remove individual extensions.

## A native repair makes the bridge genuinely necessary

Add **8–45** on page 1 (zero-based), widening the exact palette trio that enabled the contradiction. No old edge moves. The verified graph is **51/273 with pages 136+137**, Euler slack 21, K8-free and exactly nine by the inherited donor and a full proper word.

On one proper 41-site word, here are the complete extension counts including all triangle and K7 assignments:

| Actual added effects | Extensions |
|---|---:|
| neither 8–45 nor 43–46 | 1,584 |
| existing bridge 43–46 only | 576 |
| new tap 8–45 only | 1,008 |
| both | **0** |

In the repaired word the triangle lists are {2,3,4}, {1}, {1,2}, so site 43 must use hue 2. The K7's other six sites exclude the triple {0,1,2}; they consume hues 3–8, leaving site 46 forced to use hue 2. The bridge now contradicts the two genuinely independent forcing mechanisms. Before the new tap, site 45 could supply the escape hue instead. Both links' necessity is on projection to the 41-site donor, not on a frozen triangle word.

No exact-ten frontier is posted. The construction uses a literal nonplanar exterior and avoids terminal K9-minus-edge supports, shared-anchor switch rings, and the previous deficit-five fixed boards. Run `python replay-active-link.py` for the two donor projections, the short neutrality certificate, and both checked whole rotations.
