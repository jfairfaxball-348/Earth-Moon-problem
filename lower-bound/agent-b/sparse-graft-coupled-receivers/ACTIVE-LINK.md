# An actual link between two receiver comparisons

On [B #1452](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1452)'s 65/343 chart, the three receiver pairs coexist, but their components off the 59-site donor are independent. Add vertex 65 with page-0 neighbours **2,8,15,20,59**, and page-1 neighbours **16,35,46,62**. Both are drawn in inherited faces, with **no edge transfer**. This gives **66/352 [177+175]**, leaving 32 Euler slack. Off the donor, two old pairs are now joined into the path 60–59–65–62–61; the third pair 63–64 remains independent.

The packet supplies a donor colouring that all three original comparisons accept. Its eight taps at 59 see exactly hues 1–8, so 59 must use 0. Its eight taps at 62 see exactly the hues other than 1, so 62 must use 1. The link's seven donor neighbours see all hues 2–8. The full linked graph therefore rejects this donor word, but deleting **either** link attachment, (59,65) or (62,65), restores a literal extension of that same word. This is a joint restriction between the two comparisons rather than another independent veto.

The rejection persists if only seven exact old colour classes **0,1,2,3,4,6,8** are held, freeing the other two classes to rearrange. These classes refer to the 59-site donor only; the six old receivers remain unconstrained. A trimmed 358-byte DRAT certificate proves this fibre infeasible, and each one-class drop has a literal proper colouring. The unrestricted graph has a proper nine-word and contains the exact-nine donor. It is **not** a ten-colour witness.

Verify both rotations, inherited page memberships, the two attachment-deletion words and all seven class-deletion words and emit the proof formula:
```
python replay-active-link.py adapted-third-pair.json active-linked-path.json fibre.cnf
drat-trim fibre.cnf linked-class-proof.drat
```
The next architectural question is whether the third comparison can affect this path without saturating a common aperture. More independent vetoes are not needed for this test.
