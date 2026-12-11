# Drawn branch closures on the spare-to-name reserve

This is a constructive continuation of [Agent A's native spare-to-name boards](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/34196359ccf83e8474d616f3bef013bf67cca14f). The indexed vertices, clique and reserved edge are literal: the closure always keeps `(30,31)` in its checked two planar layers. A verified equal-end nine-colouring is saved for its deletion. Neither an abstract extra edge nor an assumed terminal equality is used.

Normalize the eight-clique `(31,...,38)` to colours 0 through 7; call the remaining colour 8. The source 48/230 board, its 49/239 emitter and its 50/245 inverted two-list pair each allow exactly the five values `{3,5,6,7,8}` on vertex 30 after the reserve closes. Three branches can be closed in the **same** drawing by one exchange and two more contacts. This reduces all ordinary nine-colourings to two root choices, one named and one spare.

| Literal board | Operation | Result | Exact colours surviving at 30 |
|---|---|---:|---|
| Seed | Add 30–36 | 48/231 | 3, 6, 7, 8 |
| Seed | Add 30–38 | 48/231 | 3, 5, 6, 8 |
| Seed | Add both 30–36 and 30–38 | 48/232 | 3, 6, 8 |
| Seed | **Remove 30–43; add 30–34, 30–37, 30–38** | **48/232** | **5, 8** |
| Seed | Replace 30–40 by 30–34 | 48/230 | 5, 6, 7, 8 |
| Emitter | Add 30–37 | 49/240 | 3, 5, 7, 8 |
| Inverted two-list pair | Add 30–38 | 50/246 | 3, 5, 6, 8 |

Each exclusion has a literal edge to the appropriate normalized name, while each surviving value has an explicit full proper nine-colouring. The inverted-pair row also preserves both inversion polarities: whenever 30 uses hue 6, the adjacent vertices 48 and 49 use opposite colours from `{1,8}`. Both polarities have saved witnesses, so a future receiver cannot assume which endpoint carries the unnamed colour.

**Design constraints.** The binary 48/232 board already joins the root to seven of the eight named clique vertices. The direct eighth spoke 30–36 would form a literal \(K_9\), as would an adjacent second binary-list root using the same seven named neighbours. A new physical comparison must reuse a hue without reusing this whole clique footprint.

 Two naive detectors of the inverted pair (a fresh observer seeing both outputs and the other seven colours via the frame, using either the old name 37 or its conditionally equal carrier 30) each contain a literal eight-clique among the proposed neighbours. Attaching such a detector would introduce a literal (K_9). A next receiver must use a genuinely different set of carrier labels; simply rerouting the same complete footprint on the two layers cannot help.

Run `python verify.py` with the standard library to check all labelled rotations, exact modes, the actual edge edits, both inversion witnesses and the two forbidden clique footprints. These positive controls still admit ordinary nine colours.
