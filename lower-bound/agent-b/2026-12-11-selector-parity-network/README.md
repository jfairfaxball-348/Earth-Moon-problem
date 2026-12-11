# Native tightened selectors and an odd matching construction

Two actual earlier effective pockets can draw a genuine extra root chord after reassigning page ownership:

- **15/65**: draws root 14 to old outlet 13. Either of the adjacent remaining outlets 4 and 12 can copy the root, and at least one must in ordinary nine.
- **16/75**: draws root 15 to old outlet 8. Its three other outlets remain a real clique, and each can be the selected copy.

Both are actual two-sheet drawings and require exactly nine colours. The former full effective cap still excludes ordinary nine; putting one of its edges in the graph makes that comparison genuinely unavailable rather than naming a new virtual condition.

## Odd matching networks

Let (H) be a triangle-free graph of odd order whose degrees are available outlet counts. For each vertex (v), put down one selector, identify its root with (v), and identify its actual outlet clique with the neighbours of (v). Keep every remaining vertex private. In any nine-colouring each (v) would share a colour with **exactly one** of its neighbours in (H); at least one by its selector, at most one because those neighbours form a real clique. The equal-colour edges of (H) would be a perfect matching of an odd set. This is impossible.

There are two explicit exact-ten assemblies on 21 logical vertices: a regular four-outlet circulant, and a cycle with further long edges so that twenty vertices have degree three and one has degree four. The latter retains substantially more Euler slack. A ten-word is built by colouring the logical square first, then renaming a proper nine-word of each old body to give its outlet clique the prescribed colours, avoiding its root colour. The boundary and blocks are literal; there is no rank-or-biplanarity inference from an abstract quotient. **No complete split is claimed** for either assembly.

## Geometry condition before attempting placement

Suppose adding a specified set of missing root-to-outlet comparisons to a selector produces a literal K9. In a completely split network, for at least one of those outlet labels (y) the *neighbouring* selector rooted at (y) must have its root disconnected from the reverse outlet in **both** sheets. Otherwise choose one returning path in each related neighbouring selector, in whichever sheet it exists. By triangle-freeness of (H), that neighbour shares only the local root and (y) with the original selector; its path avoids all other local labels. In each sheet the returning paths can be contracted into the root simultaneously, keeping the different outlet endpoints. This restores the specified comparisons and hence gives a biplanar K9. The viable geometric targets are thus genuine double-sheet quiet roles, overlapping internal supports (changing the hypothesis), or a selector with a different cap obstruction. More module copies alone do not remove this condition.

Run `python -S verify.py`. To materialise both exact-ten graphs with their words and all block maps, add `--output-dir DIR`.
