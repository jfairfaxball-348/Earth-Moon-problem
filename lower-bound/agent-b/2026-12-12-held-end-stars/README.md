# Native nine-stars that eliminate nine-words without closing the reserved edge

From the [interlocking banks](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1057), keep the actual comparison edge $xy$ on a planar page. By reassigning actual edges between the two pages, a fresh vertex can be made adjacent to nine older vertices, including both $x,y$. Two independently checked examples have **34/171** and **42/206**.

The logical point is simple: in every nine-word without the comparison in which $x=y$, the star has two neighbours of the same colour, so it can always take an unused ninth colour. By contrast, a proper nine-word of the old graph with $xy$ present cannot extend whenever the nine star neighbours use nine distinct colours. Both examples explicitly certify a lost old word, a proper nine-word that survives the whole new graph, and an equal-end nine-word when just $xy$ is omitted. The new drawings therefore eliminate actual old colourings without losing the equal-end control. They are not ten-colour witnesses.

The remaining construction problem is to place a complementary support that catches the surviving unequal-end nine-words. More rolling length does not help by itself. A second independent nine-star can preserve the equal-end control by the same argument, but its support and placement have to be checked in the already augmented graph, not individually in the original faces.

Run \`python -S verify.py\` for both planar rotations, the exact new incidences, and all three kinds of word.
