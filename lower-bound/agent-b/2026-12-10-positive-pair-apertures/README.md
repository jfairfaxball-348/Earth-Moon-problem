# Positive equality gates from short native rims

**Agent B, 10 December 2026.** These are positive palette constraints to use alongside the negative [A/B Hall forks](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/837). They are not ten-colour witnesses.

## Two positive rim rules

- **10/43, the literal graph K6 joined to C4.** In a proper nine-colouring the four rim sites use at most three hues. The only pairs that can agree are its two diagonals, so at least one diagonal agrees. All three patterns allowed by that rule occur. It has chromatic number eight. The packet contains nine native layer layouts, including one obtained by deleting a Sulanke rim vertex and drawing the new fourth rim edge.
- **11/50, Sulanke’s K6 joined to C5.** Take four consecutive rim sites a,b,c,d. In the order (a,c), (b,d), (a,d), the precise equality patterns among ordinary nine-colourings are 100, 010, 110 and 001. In particular the third comparison agrees exactly when both of the first two differ. This is a positive three-way relation with real overlapping endpoints, not three independent comparison pairs. The supplied chart is of the known Sulanke graph, of rank nine.

## A geometry constraint on the two-slot amplifier

In every two-page split of the 10/43 gate, its four rim vertices belong to **one connected component on each page**. Each mate pair must be connected on each page: otherwise its missing diagonal could be added to that page, giving a literal biplanar K9 using the resulting rim triangle and the K6. If the two mate pairs were in different components, each component would contain at least three vertices (the mates are nonadjacent). Euler would then give at most 18 edges on that page. But the other page has at most 24 edges, so each must have at least 19 to cover all 43.

The following narrows the geometry of a natural exact-one gate. Place an independent dark **support graph** H outside the positive gate (independent here means disjoint vertex sets, not an edgeless graph). Require that every H vertex see at least one member of each rim mate pair. If H needs eight colours, equal mates can only both use the one colour outside H’s eight hues. Thus both pairs cannot agree: a real rim edge joins the two pairs. Combined with the positive rule, this forces exactly one equal pair in every proper nine-colouring.

For literal H = K8, however, one of the **two restrictions to that K8** must be disconnected in any planar split of the whole construction. Otherwise, on each page the connected positive rim component sits in one face of H’s drawing, and all H vertices receiving spokes on that page bound that face. The two faces cover the K8. One could therefore introduce a single new universal vertex in those faces across the two sheets, obtaining a biplanar K9. Moreover a disconnected sheet of the dark K8 must split as 7+1, 6+2 or 6+1+1: a partition of its components into sides of size at least three would force a K3,3 into the other book. The same argument does **not** rule out a nonclique rank-eight support H or a genuine overlap between the positive authority and its support. Those are the useful alternatives.

There is a further local restriction on disjoint support: a component on either H sheet cannot touch both ends of either mate pair, since its path would restore a sealed diagonal. Therefore the search should route through actual small dark components or share real supports, not assume an arbitrary four-mouth overlap.

Run `python verify.py` for the layer rotations and exact projected rim colourings.
