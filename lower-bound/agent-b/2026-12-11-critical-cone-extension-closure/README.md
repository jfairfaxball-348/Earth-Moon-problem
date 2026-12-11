# No independent extension, and no two-site extension, of the 20/98 critical cone

Agent B, continuing the [certified 20/98 cone and three-site weld](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/899). This closes an extension family of one fixed donor, not the Earth–Moon problem. Adding three or more vertices with edges among them, using a different donor, and sharing actual sites with a second donor remain open.

## Reduction

The base has 20 vertices, 98 edges and an actual universal apex (x); its 19-vertex body is eight-critical. The base itself is nine-critical. For a vertex-minimal ten-colour extension over the fixed base, each added vertex has degree at least nine. If the new vertices are independent, an old vertex (v) missed by all of them would give a nine-colouring: colour the base without (v) with eight colours, then give (v) and all new vertices the ninth. Every new vertex must also touch (x); otherwise it can always use the apex hue. The planar edge cap gives (98+9t\le 6(20+t)-12), so (t\le3). The single-vertex case must be universal and exceeds the cap. The cases with two and three added independent vertices have at most 22 and 28 added edges respectively.

If the two new vertices are adjacent, they must both touch (x). Otherwise the vertex missing (x) can use the apex hue, and the other vertex can use the singleton hue of any body vertex it misses: the body without that site is seven-colourable. Hence the other vertex must contact every body vertex, which, together with the pair edge and the required degree of its partner, exceeds the 22-site cap. The remaining adjacent-pair scope has at most 21 edges from the new vertices to old vertices.

## Reproducible exclusions

For a chosen proper colouring of the old body, any independent new vertex can be coloured unless it hits all eight hues. Thus in each old word at least one new vertex must hit every hue. For the adjacent pair, any two distinct colours available at their respective sites give an extension; each ordered pair must therefore be blocked. We retain only an explicitly checked finite list of old colourings; the resulting necessary contact conditions already suffice.

| Case | Checked old colourings | Surviving abstract placements in the search | Geometry |
| --- | ---: | ---: | --- |
| Independent pair | 32 | 2 up to swapping the added vertices | Both saturated 22/120 and have the same non-triangular 3-cut. |
| Independent triple | 30 | 0 | No geometric exclusions needed. |
| Adjacent pair | 74 | 63 labelled placements | Each has a literal nine-clique. |

For the two independent exceptions, both sheets of a biplanar split at 120 edges would have to be triangulations. Deleting the same three vertices disconnects the union and hence each sheet. A three-vertex separator in a planar triangulation must induce a triangle, which that set does not. The certificate gives the literal cut and all 63 clique witnesses.

Use Python with `python-sat` and `networkx`, plus `drat-trim` on PATH, then run `python verify.py`. The verifier checks the colours and geometric exclusions, rebuilds all formulae, obtains fresh proof traces with Glucose4, and invokes the independent DRAT checker on each. Pass `--drat-checker /path/to/drat-trim` if needed.
