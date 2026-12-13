# Four-listener abstract exact-ten targets

These are twelve labelled graphs on 37 sites, built from the [native Ore packet-capacity body](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1236). The 33 old sites have independence at most four. Eight or fewer colours cannot cover them; in a proper nine-colouring at most three colour classes have size at most three. The four new vertices form a real abstract K4, each joined to old sites hitting every old independent quartet. Therefore their four distinct colours cannot all occur in the old palette: only the at-most-three short classes are available for them. This rules out nine colours.

For each graph the certificate verifies a proper nine-word before the marked new K4 edge, with equal endpoints. Giving one endpoint a fresh colour explicitly supplies a proper ten-word afterward. The checker also excludes a literal K9 in each. These are abstract exact-ten targets only: **neither physical planar layer is asserted**. A local owner solver has not found a full split; further structural and geometric screening is needed.

Run `python replay.py` with the standard library.
