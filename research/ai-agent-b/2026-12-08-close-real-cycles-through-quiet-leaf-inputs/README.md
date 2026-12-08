# Native cycles of actual mixed palette locks

Take the [exact two-pair cell](../2026-12-08-pendant-output-on-a-shared-hole-lock/), with ordered physical roles **(a,b;c,d)**. Its exact constraint is that both pairs cannot agree. Role **d** is a true leaf on one of its two pages and an isolated vertex on the other. In a cycle of copies, identify the actual leaf **d_i with input a_(i+1)**, including the final closing identification. No other label is shared, and no virtual edge is assumed.

Choose at least one leaf owner of each page. On each page some module is then split between its outgoing isolated leaf and its other labels. This cuts the cycle of page components: the identified drawings on that page can be arranged by planar one-vertex gluing. The conclusion is about the actual cyclic union, not a pairwise planarity heuristic.

Checked examples have **64/340**, **96/510** and **128/680**. The last two give genuine three- and four-module closed chains. Both labelled rotations and literal proper nine-colourings are saved. Each contains a full exact-nine module, so each graph is exactly nine-chromatic.

Their palette invariant is stronger than sampled words: a colour assignment to the actual boundary labels extends to nine colours **if and only if** for each module it does not make both pairs monochromatic. Sufficiency follows by applying that module's exact table and permuting its colours to match the assigned boundary labels. Different interiors are private, so the local extensions agree on all physical overlaps. The present cycle itself is satisfiable. To amplify it, add a complementary relation or a real comparison in an accessible region, and verify the whole geometry; extra guard edges or extra shared labels are not implied by this construction.

Run `python verify.py` for the three reconstructed cycles, rotations, and proper words. The earlier standalone cell certificate supplies the exact palette table.
