# A single dormant nine-word survives every fixed-page edge addition

For each of the 31/163, 41/219 and 46/250 cross-agent quiet-veto controls, a single literal dormant nine-colouring works **simultaneously for every additional edge that fits on either saved page**. The full union of individually drawable pairs has 26, 43 and 43 extra pairs respectively. The union itself need not be biplanar and is not claimed drawable.

The check is short: replay the saved word on the existing union. For every old pair of sites of the same hue, append its edge to page 0, then to page 1, and independently check that each result is nonplanar. These are exactly the comparisons that could destroy this word. Any larger planar augmentation that keeps the old page edges must also admit each of its new edges individually on the same page by heredity. Hence it cannot destroy the saved word, regardless of how many additions it manages to draw. The word is dormant in the precise sense that both guard pairs and both nominated return pairs have different hues.

This is a certificate for the exact labelled page assignments, not for every biplanar partition of the underlying graph. It does not apply after reassigning or deleting an old edge, identifying sites, or adding vertices.

## One existing edge may even be removed or reassigned

The same fixed-chart obstruction holds after **deleting any one existing page edge**, and then adding any collection of edges on those two retained pages. It includes a single reassignment as a special case: delete the edge from its old page, and treat putting it on the other page as one of the allowed augmentations.

There is a literal dormant word for each deletion. For 129 of 163, 172 of 219 and 204 of 250 deletions the same undeleted word still suffices. For the remaining 34, 47 and 46 deletions the packet supplies a replacement word. Each replacement has the same useful property: all its monochromatic pairs are blocked individually on both remaining pages. No assumption is made that the whole union of potentially drawable edges is itself planar. This certificate only excludes a single old edit; two or more old moves and new vertices are outside scope.
