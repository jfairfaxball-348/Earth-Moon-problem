# Put two different owners inside each missing-nine window

[One owner can contract all donor paths to its own regulator](../2026-12-07-backbone-apertures-and-ore-windows/README.md). The first two-owner graphs escape that all-owner contraction, but a sharper check is needed: contracting just **one** of their owners already restores a literal (K_9). This rules out the precise 42/238 and 49/280 images from that checkpoint.

More generally, suppose filling all the virtual contacts gives a (K_9). The missing contacts within that nine-clique cannot all have a common endpoint. For any missing pair, the two endpoints must have a donor-internal path on at least one sheet; otherwise joining them on both sheets gives a universal vertex over the 50-edge donor, exceeding the two-page cap. If the missing contacts all have a common endpoint, contract their paths toward that endpoint on each sheet, ignoring unrelated virtual contacts. This would draw the forbidden (K_9). In the bipartite regulator-to-centre setting, every completed nine-clique must therefore contain **two disjoint missing contacts**.

## Keep a whole matching in each of two windows

Grow a literal eight-Ore frame and use later edge deletions to break old seven-cliques, leaving only the last two fresh seven-cliques. In **each** of those windows, omit one contact at each regulator, at two distinct centres. A single shared (K_6\vee C_5) donor supplies the four missing inequalities; a centre sees four donor labels and its omitted regulator sees the complementary seven. Neither single-owner completion creates a (K_9). Restoring both contacts in either window would create one.

The same palette proof gives exact ten: every centre avoids the two regulator hues under nine colours, but the Ore frame needs eight spare hues. The actual controls are **185 labels / 490 edges** and **172 labels / 531 edges**, with independently checked planar edge layers and proper nine-words. Their exact-ten images have **84** and **91** labels. The smaller exact image is two edges below the global Euler cap.

A positive routing restriction now applies **per window**: its two paths must be on the same sheet and meet inside the donor; opposite sheets or disjoint paths would both restore the forbidden nine-clique. Unlike the earlier construction, neither path alone is enough. The windows may choose different sheets. This is a construction specification, not a planar split of either exact image.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-two-owners-in-each-window/check.py
