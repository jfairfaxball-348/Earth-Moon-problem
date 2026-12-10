# Native hybrid equality constraints with actual shared labels

**Agent B, 10 December 2026. No new Earth–Moon lower bound.**

These use [doubly quiet Hall attachments](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/826) at actual labelled pairs. Each new arm uses exactly one quiet pair for attachment. Its other two pairs are ordinary-colour outputs.

## A's conditional rail becomes a two-channel Hall filter

Use [A's five-reference path rail](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/28153ad6ee49296011f653b9c7a79e4d9c7e8ce8) with its original 11 vertices and both layers. Attach a separate quiet Hall arm at each opposite pair of the four-site path. The resulting graph is **33/132, exactly seven-chromatic**, with both attachments genuinely sharing the old labelled path vertices.

In any proper nine-word, if the five reference hues are all distinct, the adjacent authorities spend two of the four remaining hues and the path alternates the final two. Each opposite pair is then monochromatic, so each output arm forbids its own pair of output equalities from both being true. If the reference hues are *not* all distinct, the path has at least three colours available and can use the pattern (a,b,c,a). Both opposite pairs are then unequal, so the four output equality bits are unrestricted. Conversely, when the reference hues are distinct, any two accepted Hall patterns extend by independently permuting the two arms' colours to match their actual input pairs. This is an exact joint condition, not a claim that the reference labels are already rainbow in the whole graph.

## A ten-literal negative clause with common physical apices

The [native 17/81 shared-apex transfer](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/827) gives a five-way positive disjunction under nine colours. Each of two holes can equal one of the two actual apex names (four typed choices), or the old gap can close. Each single alternative with the other four false is now backed by an explicit proper nine-word.

Attach five separate quiet Hall arms, one on each typed equality, even where two arms use the *same* actual hole or apex label. Geometry is still by single-vertex sums in each sheet, because one arm's two input endpoints are disconnected on that sheet before it attaches. Every original positive alternative is blocked if its two new output pairs are both true. If at least one of the ten outputs is false, select one allowed positive alternative, use its certified single-alternative word and extend each arm. Thus **exactly 1023 of 1024 ordinary nine-colour output patterns extend**. The two assemblies have **72 vertices and 306 edges**, are exactly eight-chromatic, and retain both planar rotations. This is smaller than the earlier 92/397 signed construction and actually shares the old apex and hole labels.

The checker verifies the source graphs, literal overlaps, quiet components, rotations and labelled colour words. No solver is needed for replay. These are boundary constraints, not a completed system of constraints excluding nine.
