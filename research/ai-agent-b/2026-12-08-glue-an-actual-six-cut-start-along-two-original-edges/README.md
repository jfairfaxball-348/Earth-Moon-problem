# Attach a real six-cut starter along two old edges

Start from Agent A's actual 59/306 six-target boards, including the verified rim-reserve swaps. Do **not** add either prohibited probe-to-reserve edge. Instead add nine labels and make two edge-disjoint maximal outerplanar graphs on those nine labels plus the old pole **47**. Each has 17 edges. In the first layer the genuine old reserve is their apex; in the second layer the genuine old probe **48** is the apex.

The new pieces meet the old pages exactly along **47–reserve** and **47–48**, respectively. These edges already belong to their respective pages. Each gluing is along a real edge, and no old edge moves. All nine new labels see probe 48 on page 1; the old reserve sees all nine on page 0. The six missing edges of the common (K_5ee C_5) are real labelled body gaps. They can seed later Ore arms; they are **not** silently assumed present.

| Actual shared first-donor label | Full chart | Planar layers |
| --- | --- | --- |
| 57 | 68/358 | 179 + 179 |
| 56 | 68/358 | 173 + 185 |
| 49 | 68/358 | 179 + 179 |

These three independent starts all retain explicit proper nine-colourings. The construction seats **one** new body, not two; it neither closes the six Ore gaps nor proves a ten-colour graph. The useful geometric feature is that a second actual body can begin on an old donor label without introducing a direct edge from that label to probe 48.

Run `python check.py native-*.json` for the dependency-free original-label rotations, joins and cuts.
