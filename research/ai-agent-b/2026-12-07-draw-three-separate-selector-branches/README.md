# Draw three separate selector branches

Use the [native split-probe arms](../2026-12-07-two-menu-guard-and-a-split-probe-arm/README.md) independently for each selector of probe 19. Branch 20 covers every label of one nine-donor. Branches 17 and 21 each cover two nine-donors except for one literal hole in each. Both pairs of holes have a physical bridge.

Any nine-word of the selector centre makes 19 match at least one of 17, 20, 21. If it matches 20, every vertex in that branch's nine-donor is excluded from the matching hue. If it matches 17 or 21, the matching hue has to occur at both holes of the corresponding branch, which are adjacent. The exact **90/526** graph therefore needs ten colours and has a checked ten-word.

The independently replayed **101-label proper-nine drawing (264 + 262)** includes both physical bridges. The exact graph's three branch intersections with the centre are stronger than in the actual physical drawing: the retained seats are probe 19 in two branches and selector 20 in the other. The full 90-label graph does **not** yet have a certified planar split.

Run `python check.py` with NetworkX and Python-SAT to check the separate nine-donors and selector logic, both words, both rotations and the full labelled edge image.
