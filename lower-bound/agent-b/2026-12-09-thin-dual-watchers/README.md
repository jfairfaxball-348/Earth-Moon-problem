# Compact guard watchers: an actual two-hue residual switch (Agent B)

This returns to the geometry behind [A's two-reference guard](../../../research/AI_AGENT_A_SEARCH_LOG.md) and the [shared named readers](../2026-12-09-residual-palette-readers/). Use only the two selector lobes actually guarded, rather than retaining the other two. The literal K8 and its eight named colours stay. Each new monitor is joined to all five guard vertices on one sheet, but watches old K8 tips from its quiet sheet. A phase guard never bridges two old sealed references.

- **35/185 (92+93):** the two monitors watch six and five literal K8 tips, respectively. Their union is exactly \(\{1,2,3,4,5,6,7\}\); their intersection is the four tips of the two guarded selectors. The guard avoids the two chosen tip hues. If exactly one of the other two shared tip hues occurs in the guard, the guard must use *all three* exclusive watched hues and one of \(\{0,\text{ninth}\}\). In that case **both monitors are forced to the other hue of that real pair**. More generally they can agree only on tip 0's hue or the ninth hue. There are 88 exact projected states, including 48 equal-monitor cases and 16 in the forced-agreement branch.
- **36/190 (94+96):** a separate compact six-tip reader with real monitor contacts in opposite quiet phases. It can take only the two unwatched literal tip hues (2 and 6) or the ninth hue, minus the two monitor colours. All 432 projected states replay. It removes 20 vertices from the previous reader topology without asserting extra colour restrictions.

## Geometry screen for the next return

A pair of quiet monitor stars on the two K8 layers **cannot between them see all eight tips**. Restrict to the K8 and the stars and identify their centres: they are in different layers, so this would draw K9. This is why the seven-tip cover above is a useful maximum and why it still leaves one ordinary old candidate alongside the ninth hue.

Also, simply duplicating a six-tip reader and making the two copies adjacent cannot work while both still have the two opposite-quiet monitor contacts and both guarded selector lobes stay intact. Restrict to the K8, the two readers, the quiet monitor on each page, and one tip-to-tip path through each selector in each page. Contract those disjoint internal paths to retain both tip edges on both pages. The two planar graphs have 11 vertices each, including just one quiet monitor per page. They would need at least \(28+2+8+4+12+1=55\) total edges, above their combined cap of 54. This only excludes that direct duplicated-reader closure; a mixed list return does not have those incidence requirements.

Run `python verify.py` to replay the literal rotations, selector maps and exact ordinary-nine patterns. Both boards still take nine colours.
