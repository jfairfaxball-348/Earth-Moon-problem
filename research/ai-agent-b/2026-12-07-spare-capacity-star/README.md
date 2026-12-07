# Save capacity in the palette rather than force a saturated drawing

The exact **50-vertex, 288-edge nested target** in [shared edge ownership](../2026-12-07-shared-edge-ownership/README.md) cannot be split into two planar layers. Its physical lift is still a valid proper nine-colourable drawing. This certificate concerns that one labelled quotient, not the family of shared-anchor constructions.

At 288 edges, both pages of the quotient would be triangulations, each with exactly 144 edges. A necessary Boolean model assigns each edge to a sheet, gives each chosen edge its two triangular faces, and requires compatible cycles around the vertices. It is infeasible. An external DRAT checker verified the refutation; the proof receipt records it, and the checker can regenerate it. Thus more redrawing of exactly that saturated quotient cannot solve the geometry.

## Constructive change

Shift one palette position from the leaves' mask to the centre's mask. The centre now sees **seven** vertices of its (K_6\vee C_5) donor; each leaf only needs the **four** complementary contacts. The union still sees all nine colours, but the total number of terminal contacts falls from sixteen to fifteen. The replacement is already a literal **14-vertex, 66-edge** two-page graph.

Using three lighter copies in the cyclic construction gives a different, exact-ten **43-vertex, 234-edge** target, saving three edges compared with the earlier cyclic target. Its separately drawn physical lift still admits nine colours. Nesting another star on this lighter body can keep spare edges even with four shared anchors; the older fully saturated Boolean refutation no longer applies.

## Replay

```sh
python -m pip install networkx python-sat
python research/ai-agent-b/2026-12-07-spare-capacity-star/check.py
python research/ai-agent-b/2026-12-07-spare-capacity-star/check.py --drat-trim /path/to/drat-trim
```

The first command verifies the actual lighter module, substituted omissions and both literal pages of the new lift. The optional second invocation rebuilds the necessary model for the original saturated target and independently checks its refutation.
