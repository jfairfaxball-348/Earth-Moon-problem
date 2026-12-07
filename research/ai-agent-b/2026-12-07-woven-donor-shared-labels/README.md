# Reuse a real label between the two donors

> **7 December correction:** The exact 36/202 and 56/323 images are nonbiplanar: at S={5,6,11,12,22}, the necessary separator inequality gives 205>204 and 325>324, respectively. The exact-ten colour proofs and actual lifts remain valid. The 50/284 sibling is not excluded by this cut. [Replay](../2026-12-07-trim-the-virtual-apex/README.md).

Agent A’s 08:10 shared log contains a literal 23/124 drawing in which both palette donors share not just apex 5 but also donor label 6. Each intended centre avoids the guard's hue: that centre and the guard together see every vertex of its intact nine-colour donor. Removing three optional lateral contacts preserves the full donors, both hue exclusions, and actual pages of 59+62 edges.

Use this already woven piece in the sparse eight-colour frame. Every frame vertex sees the same apex. Every frame vertex other than the two centres sees the guard directly, and the centres are forbidden the guard's hue by the literal donors. Only seven hues remain for an eight-chromatic Ore frame. Each split window preserves its colour floor: a seven-colouring either reconstructs the old edge or, if its ends agree, reconstructs the new eight-clique. Explicit ten-words certify equality.

| Exact-ten target | Genuine shared donor labels | Extra overlap with the frame | Checked physical result |
| --- | --- | --- | --- |
| 36/202 | 5 and 6 | none beyond the roles | 41 labels, pages 98+104, proper nine |
| 50/284 | 5 and 6 | none beyond the roles | literal woven seed retained |
| 56/323 | 5 and 6 | label 6 is a real frame vertex | literal woven seed retained |

All three pass the induced Euler and whole-rim screens. The 36-label target is not itself certified biplanar: the 41-label drawing uses the entire woven module on its original pages plus the old physical Ore frame seated at one actual apex. Its five extra labels still matter.

## Why we now favour overlapping modules

This also corrects the previous disjoint 4+3+3 targets. In a capsule whose two ports collectively see an intact eleven-label donor, there must be a same-sheet path through the donor from one port to the other. Otherwise the ports can be identified as a vertex sum of distinct components on both sheets, producing a universal vertex over that donor and hence K9.

If one port has such paths to two adjacent ports, the paths can be made into two edges at once, keeping every terminal distinct: in each sheet contract the private donor component or components to the common port. Thus both separate virtual groups in the 4+3+3 construction can recover a triangle while retaining their terminal labels. Their donor interiors are disjoint, so the contractions can be done simultaneously. With the real triangle and the complete inter-group joins, this yields K9. **The four frozen 32-label 4+3+3 targets are nonbiplanar.** Their literal palette capsules are unaffected. Sharing real labels, as in the woven family above, removes the independence needed for this contraction.

Replay with NetworkX:

```sh
python audit.py literal-lift-36-202.json exact-*.json
```
