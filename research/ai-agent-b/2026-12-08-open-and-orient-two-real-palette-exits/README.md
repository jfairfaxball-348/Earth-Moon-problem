# Orient a four-root lock toward either end of an actual edge

Start from [the verified 34/178 overlap lock](../2026-12-08-force-palette-by-two-actually-overlapping-donors/), with two rank-nine donors sharing 28 actual vertices and adjacent private residues 11 and 29. Deliberately stop covering two other shared vertices, **20 and 24**, which already form a real edge. This deletes only four root contacts, preserving both donors, and gives a native **34/174 (90+84)** graph.

At the six displayed labels **(30,31,32,33;20,24)** the exact palette table has one obstruction beyond the exit edge: the four roots cannot agree in a hue different from **both** exit hues. More explicitly, the exit edge alone leaves **151** patterns; the body rules out **one** of those, and every other pattern has a checked proper nine-colouring. Under root unanimity, a shared hue absent from both exits must occur on the two private residues, which are adjacent. Both real exit choices individually occur. Exact ordinary chromatic number remains nine.

The new exits permit genuinely different geometric mounts without changing the donor bodies:

| Literal guard contact | Planar layer sizes | Exact allowed boundary patterns | If the roots are unanimous |
| --- | ---: | ---: | --- |
| 20–31 on page 0 | 91+84 | 113 | Their hue is 24's hue |
| 24–30 on page 1 | 90+85 | 113 | Their hue is 20's hue |
| Both contacts on those different pages | 91+85 | 86 | Impossible |

All three guarded relations follow by filtering the **same** exact 150-pattern table by the shown literal edges. The combined guard was checked as an actual two-layer partition, not inferred from two separate attempts. The unguarded board also has four checked single-edge apertures on page 1 and one on page 0 (including 20–31 on either page).

This provides two reversible orientations of a conditional palette transfer in a genuinely overlapping body. It is not unconditional equality and not a ten-colour witness. Connect it by actual body or exit overlaps to mixed relations, not by a tree of unconstrained pair interfaces.

Run `python verify.py` from this folder. It uses the earlier public overlap certificate and the standard library only. It verifies all rotations and every claimed palette state.
