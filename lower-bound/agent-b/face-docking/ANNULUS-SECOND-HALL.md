# A second real Hall mode at the same receiver

Start with [Agent A's 51/271 assembly with B's cross-link](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/875ae905467fd899720927ac7f629e3962fb54c6/lower-bound/agent-a/2026-12-15-minimum-three-hall/minimum-hall.json). Add **3–47 on page 1**, with no edge transfers. Site 47 keeps A's 2–47 contact. Both contacts are indispensable across two different proper colourings of the same 41-site donor:

| Fixed donor word | A's 51/271 | Both contacts | Without 2–47 | Without 3–47 |
| --- | ---: | ---: | ---: | ---: |
| A's existing word | 0 | 0 | 1,152 | 0 |
| New word | 7,296 | 0 | 0 | 7,296 |

The counts are **all** extensions of each fixed 41-word, including all triangle assignments and the actual 43–46 comparison; they do not freeze the triangle. The new word is proper on the old donor, and every K7 site sees hues 0,1,2 after the new contact, so Hall rejects even if the triangle were allowed to change. Deleting the unchanged Hall contacts 3–44 and 3–45 also restores positive counts on each word, checked in the replay.

The resulting **51/272** graph has planar pages **136+136**, actual slack 22, no K8 and exact nine. This is a strict increase in projected word rejection that preserves A's existing rejection; neither one-contact variant substitutes for the other. It is not a ten-colour candidate.

Replay with `python replay-second-hall.py minimum-hall.json native-second-hall.json`, obtaining the pinned Agent A input above.
