# A local obstruction to forcing equal terminal colours

Remove labels 7 and 8 from the known order-38 root. Retain the side with 17 other labels, together with both terminals; this induced old piece has **19 vertices and 95 edges**. Keep all its edges. Add new labels, and require a planar split in which the virtual terminal edge 7–8 could be added to **both** pages. The virtual edge is not part of the graph being coloured.

**There is always a proper nine-colouring with the terminals different** if there are at most four new labels, or if the graph induced by the new labels is 2-degenerate (with no size limit). Thus none of these exposed gadgets can enforce equal terminal colours.

- **One new label.** The two virtual edges consume two places in the two planar edge budgets. With 20 total vertices, the new label has at most 11 contacts. Ten literal old palettes cover every 11-subset: some palette with different terminal colours leaves at least one colour absent on that subset. Smaller subsets inherit the cover.
- **Two new labels.** If either has degree at most eight, colour it last. Otherwise the new labels must be adjacent: after adding both virtual copies the total edge budget leaves at most 17 incidences with new labels if they are independent. With the new edge there can be at most 16 old contacts, so each endpoint has exactly eight. Twenty-five literal old palettes certify that each eight-subset has a repeated colour in some terminal-different palette. Choose that palette for one endpoint's support; its list has at least two colours, and the other's list is nonempty since it has only eight contacts. The adjacent labels can be coloured distinctly.
- **More labels.** For r new labels, the two planar budgets allow at most 5+6r edges incident with them after accounting for the old piece and the two virtual copies. If the induced new graph has t edges, the degree sum on new labels is at most 5+6r+t. For r=3,4 this is less than 9r even at t=binom(r,2). For a 2-degenerate new graph it is less than 9r for every r≥3, since t≤2r−3. Peel a label of degree at most eight, repeat, and restore the removed labels after colouring the smaller graph. Exposure is preserved under deletion.

The verifier checks the induced old piece, every literal terminal-different palette and both finite support claims. It does not search poses or rely on a solver's return code.

    python check.py evidence.json ../2026-12-06-all-drawing-single-stars38/full.json.gz
