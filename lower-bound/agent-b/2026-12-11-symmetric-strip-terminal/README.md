# A native symmetric terminal for the sparse critical strip

Agent B, continuation of [the renewable 9-critical strip](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/988). There is a third checked native split-K9 building block, with actual **4+4** tip supports (16+20 page edges), an isolated opposite-page B tip and an actual renewable edge 0–1. The same one-way Ore gluing and rank proofs apply.

The 4+4 version has an actual **13/62 terminal drawing**, with **31+31** edges. It is a K6 joined to a pentagon, with the two old hinge sites as extra heads. Each head has three actual core contacts and three actual rim contacts. Its literal labels map to the induced terminal of the checked 41/228 exact-ten adjacent-proxy graph. This is a certified terminal, not a whole biplanar witness.

## Actual geometry at the mouth

Use original graph labels a=22, b=23, x=38 (the apex). Page 0 owns b–x, page 1 owns a–x. Neither page can accommodate a–b. Also page 0 cannot accommodate a–x, and page 1 cannot accommodate b–x. These four exact fixed-edge-ownership claims have independent literal Kuratowski subdivisions; they do not depend on the displayed rotation alone.

A private outside return between forbidden terminals would contract to the forbidden edge. In page 0, any prefix path from a to {b,x}, stopped at its first boundary site, would do this; hence a must be in a different prefix component from both b and x. In page 1 the same holds for b versus {a,x}. For this exact terminal ownership the two-step graph **cannot** be completed: its 31/168 prefix, disconnected on both pages, would require a 30-site triangulation and one isolate on each page. The isolates must be a on page 0 and b on page 1. The older nontriangle three-cut survives in both triangulations, a contradiction. Other ownerships of the terminal or genuine extra overlap are not excluded. At longer strip length this specific arithmetic obstruction disappears. One sufficient strategy there is to make the prefix quiet at a on page 0 and b on page 1, so the two sides attach along the actual apex edges.

Run `python -S verify.py` to replay both rotations of the strip, both full terminal rotations, the label map and the forbidden chords. The full candidate's ten-colour argument is the adjacent proxy recolouring proof in the main strip checkpoint. Its full split remains unverified.
