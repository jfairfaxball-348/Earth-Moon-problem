# A split reciprocal gate with a genuine quiet trigger

Starting from the certified 13/66 two-way match transfer in #1195, split one universal old site by actual page ownership. This gives a **14/66** native three-flag gate with exact ordinary-nine relation

`trigger ⇒ (left = right)`.

Here flags are Boolean colour matches, not colour names. The trigger is genuinely quiet: its two sites are opposite-sheet isolates. All six permitted patterns have explicit proper nine-words. In the true branch, identifying its two copies recovers the literal old reciprocal gate and both implications. In the false branch all four patterns have certificates.

Now split an endpoint of the left comparison by page ownership, and add one actual charge edge from a newly isolated alias to the old opposing endpoint on its inactive page. The result is a **15/67** native three-match veto, with all seven allowed patterns. The first trigger remains opposite-isolated; the second is charged. If both triggers match, the old graph is recovered with one actual comparison edge, so its old flag is false. The reciprocal rule forces the other old flag false as well. The same charge on either reciprocal parent without the prior quiet split yields **14/67** and **15/73** native two-match vetoes. These are graph transformations with stored rotations, not abstract rewritings of the flags. Run `python -S replay.py`.

## A useful design criterion: two genuinely quiet positive flags

Suppose a two-sheet graph has two disjoint quiet pairs `(a0,a1),(b0,b1)`, where index `i` means the site is isolated on sheet `1-i`. Suppose every ordinary nine-colouring matches at least one of the two pairs. Then the **crossed** fold `a0=b1, b0=a1` is native biplanar: within each planar sheet each identification only absorbs an isolated vertex. The two folded vertices must have equal colours in every ordinary nine-colouring. Both original matching statements become the same equality on the two new vertices. In particular:

- If there is a native same-index cross edge, the crossed fold itself is a ten-colour witness.
- Otherwise the crossed fold is an explicit equality transfer. If a hinge for the edge between its two output vertices can simultaneously be held on either actual sheet, inserting that edge gives the witness.

This is a sufficient *design criterion*, not a claim that a doubly quiet positive gate or closing hinge has been found. It separates the geometric work (a crossed fold that preserves both actual sheets) from the chromatic work (an at-least-one match certificate). Align active sheets when applying it, and check the actual four labels. No change to the lower bound.
