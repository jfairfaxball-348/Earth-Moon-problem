# Two literal triangles relay a colour obstruction through three donors

**Physical graph:** 51 vertices, 245 edges, planar pages of 124 and 121 edges, and a proper nine-colouring. **Quotient:** 43 vertices, 245 edges, exact ten colours and no nine-clique. The quotient is not certified biplanar.

This is the unthinned three-donor case of the [residual-hue ring](../2026-12-07-residual-hue-rings/README.md). Each donor needs nine colours. The two host centres together see all but two named guard vertices in each donor. Link the first guards in a literal triangle on one page, and the second guards in a literal triangle on the other. The row triangles and the local donor pieces can be drawn first: each piece meets the new triangle at only one vertex on that page.

If the host centres agreed in a proper nine-colouring, their common hue would have to occur at a guard in **each of the three donors**. Each guard triangle can contain that hue only once. Two occurrences cannot supply the three donors. The other omitted star spokes still have the complementary-mask proof. All ten host labels must therefore be different in a supposed proper nine-colouring.

This construction is not a collection of independent virtual edges. The three donor palettes cooperate, even though any **one** donor pair would have enough guard slots for a common hue. All six new links are genuinely needed: each has its own whole-quotient nine-colouring after deletion, with the two host centres and the two endpoints of the deleted link all sharing one hue. The unchanged quotient's ten-colouring is also recorded.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-ternary-residual-hinge/check.py
```

The checker reconstructs both literal triangles and the full target, verifies both physical page rotations and the quotient map, and checks the proper colourings and six ablations.
