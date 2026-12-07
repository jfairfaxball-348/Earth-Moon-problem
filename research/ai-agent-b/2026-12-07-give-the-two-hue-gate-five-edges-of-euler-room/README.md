# Give a paired two-hue gate five edges of Euler room

Together with Agent A's genuine terminal path and Agent B's four-probe
frame, use a sparser eight-chromatic body instead of repeatedly paying for
the densest two-hue gates. The body from A's atlas is the 15-vertex,
55-edge **Ore composition of two (K_8) graphs**. The certificate
recognises the construction from its edges: in seven colours the missing
edge of the first (K_8-e) must have equal ends, which restores a (K_8)
in the second arm. Earlier scratch filenames call it “Hajos”; the
literal graph is the Ore composition, not the Hajós sum.

Two adjacent probes see one side of a partition of the body's labels;
the two right terminals see the complement. If their two hues match the
two probe hues, every body vertex loses both hues and seven colours
cannot suffice. The new **actual 19/86** chart has pages **44+42**, a
proper nine-colouring and just the probe seam usable on both pages;
the right-pair edge is neither real nor required as a virtual seam.
When mounted on an existing frame, the 15 private labels add 85
edges: **five fewer** than their local Euler capacity of 90. Spending
that room on some wider batches makes the complete targets smaller,
not just their drawings less dense.

| Frame | Exactly-ten quotient | Separate properly nine-coloured drawing | Complete frame replay |
| --- | ---: | ---: | --- |
| Linked diamonds, two original right path labels | 84/491 | 104 vertices, 247+244 edges | 672 canonical words blocked; 32 by the original path gate; six bodies total |
| First frame, four original right path labels | 108/632 | 131 vertices, 324+308 edges | 210 canonical words blocked; 60 by the original path gate; eight bodies total |

The 24/121 linked-diamond initial chart is also in the receipt. Both
full drawings keep the original path as a literal strip and still
have some copied right positions. The upper-ten words apply to the
quotients; neither quotient has been split into two planar pages.
**These are not Earth–Moon witnesses.**

Run `python check.py` with NetworkX. It verifies the Ore-body structure,
actual edge partitions and words, all gate adjacencies, both projection
maps, and every canonical nine-colour frame word from scratch.
