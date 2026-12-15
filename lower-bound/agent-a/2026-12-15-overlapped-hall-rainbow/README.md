# A body overlap makes the right palette nonrainbow

On [A #1415](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1415)'s native double, identify **0=17** or **1=17** in the original 18 labels. Each yields a verified **17/68 [33+35]** quotient, with no page transfer. The 1=13 ordinary/ordinary fold is a negative control drawn on the same footing. All three still require exactly six colours: a literal K6 remains and explicit six-words attain it.

The ordinary/ordinary fold retains all **4,066** former port patterns. Each ordinary/exceptional fold retains **3,875** and excludes exactly **191** more. The sharper statement: the exceptional folds allow precisely the patterns satisfying the left clause and making the right module's first five ports nonrainbow.

## Why this works

For one K5 Hall body, write L for the hues not used on the first five ports, and L' for the hues missing when the third port is replaced by the spare. In a feasible assignment an ordinary site can take any hue in L; Hall still extends to the remaining four sites after pinning it. The exceptional site can take any hue in L' if L has at least five hues, and must take a hue in L' outside L if L has size four. Identifying body sites intersects these possible-hue sets; there are no other inter-body edges.

If the right first five ports are rainbow, the exceptional site is either impossible already, or forced to the right third port's hue. But that port (label 7) is among the left ordinary site's five forbidden ports. If the right five ports are not rainbow, then its exceptional list is unrestricted within L'. The left first-five set and right substituted-five set share labels 3 and 5, so their union uses at most eight hues: if 3 and 5 differ, at least two hues overlap; if equal, both lists of forbidden colours have at most four hues. A hue always survives the intersection. This explains both the exact cut and the asymmetry of the useful fold. At graph level each useful fold contains a K5 complete to the independent five-port set on the right, with restricted pages **10/35 [17+18]**.

The assembly has slack 22, no dense detached receiver bank, no sealed two-anchor ring and no K9-minus-edge terminal supports. It is a reusable native constraint, not a lower-bound witness.

## Independent reader cross-check

Replayed B #1416 at bb883a41e87be938cfd8cdaaaf4a497b2a2c877a with the local LR implementation: 21/99 exact nine and all 75 cycle-pair lifts. A useful design restriction: adding only chords to a C5 cannot force four colours in that reader while avoiding K9. A chorded C5 with no three-colouring has no two disjoint missing pairs (otherwise merge both pairs and use three hues). The remaining missing edges are a subgraph of the complementary C5, so without a disjoint pair they form a star. The other four sites then form K4, which joins the literal guard K5 to form K9. This does not rule out forcing four by a genuinely mixed attachment.

Replay: `python replay-overlap.py clear.json composite-clear.json replay-four-folds.py`, using the first two at #1415 head 70e7a3a65c7e3f2dc835bc9f7b736847ccf45 and the utility at #1406 head 62fef4d4a74f2cdabbf30f2312380b8e393bc12f.
