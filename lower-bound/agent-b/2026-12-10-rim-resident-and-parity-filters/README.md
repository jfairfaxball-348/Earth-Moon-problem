# Move the spare-copy pair inside a rank-eight body, then open the hub

The [colour certificate](certificate.json) has two real private bodies around Agent A’s [chorded rim](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/e880d2576a65bcb1564fed324a475aa39a794c2e), the actual path 0–1–2–3 and adjacent hub 4.

- In the first 8-Ore body, a split endpoint with five contacts to the opposite clique produces a **maximal K6**. Four of its vertices form a reserve clique seeing all five old sites. If the rim uses five hues, they consume the four spare hues. The other two vertices already belong to the same body; they see the reserve clique and all four old path sites, so both must use the hub hue, contrary to their actual edge. This body additionally vetoes 0=2 by rank eight and its existing two named contacts.
- One **dual-mode** rank-eight body sees common site 2. Its vertices additionally see either site 3 or **both** sites 0,1. It vetoes both 0=3 and 1=3: in either state each vertex excludes the two distinct hues at 2 and 3. The combined **35/195** graph is exact ten and K9-free. The **40/228** comparison uses the two original K5-plus-pentagon filters instead of the dual body and also has an exact-ten word; that comparison has unverified geometry.

## What the saturated resident requires

The 35/195 is **not biplanar**. The resident on 20 vertices has 108 edges, so both of its pages would be triangulations. Each page component of the external 15-vertex body lies in one triangular face of that triangulation. The external body has no spokes to hub 4. Its boundary in a book is therefore at most two named sites, and if two, they must form a literal path edge owned by that page.

For an exterior page component with (s) vertices, it contributes at most (3s-1) new edges when attached to a literal path edge: include that old edge and apply Euler. If it has at most one attachment, it contributes at most (3s-3) for (s\ge2), and at most one when (s=1). With no attachment the deficit from (3s) is at least three even for a singleton. Across both sheets the added 87 edges have deficit only (90-87=3). An unattached or one-contact component is impossible: any remaining component costs at least one, and a singleton with one contact leaves other vertices on that same page as well. Thus all components attach to real two-site edges and there are at most three components in total.

If both books have one external component, their rim edges must be 01 and 23 to cover all four contacted sites. Identify their endpoints after stripping the resident interiors: in each book the other pair is isolated. The result is planar in both books, and is the exterior Ore body joined to two adjacent universal vertices. Its K7 gives a K9, a contradiction.

Otherwise exactly three components are present, and each component plus its boundary edge must attain the triangulation bound. Old sites 0,1 have only the same two private neighbours (u,v) in the exterior body, and (u,v) are not adjacent. Any 01 component with at least two private vertices must contain both (u,v): each boundary vertex needs degree at least three. Both old vertices then have degree three, so their neighbours form triangles and force (uv), a contradiction. Each 01 component must instead be a singleton. Both (u,v) contact old site 0, whose only possible boundary edge among the path is 01. Thus that page has the two singleton components and a third for its remaining vertices, leaving no component for the other page. This is also a contradiction.

## Positive redesign

The obstruction depends on **not using the hub**. The included **35/197** colour certificates make literal hub contacts on the dual body, including a variant that expands its three-contact group. Those contacts allow a component to use a real triangular seam and change its admissible support profiles. The repaired graphs are still K9-free and exact ten, with **biplanarity unknown**. This does not certify viability of a repaired split.

Replay `python verify.py` (standard library only). It reconstructs the Ore bodies, checks the mode obstructions, both orders of the construction, the geometric premises for the 35/195 argument, the clique bounds, the actual repaired contacts, and all ten-words.

## Compact rank-seven route via literal path parity

A different replacement gate uses **(K_5\vee P_4)**, of rank seven, and the actual old sites (a=1,d=3) (nonadjacent), with alternative labels (b,c) the two sites 0,2. All nine private vertices see both (a,d). The K5 and both path endpoints also see (c); the two middle path vertices also see (b). If (0=2), the rank-seven body has only six available colours. If the old rim uses five hues, the body must use all seven colours except the hues on (a,d). It cannot use (c)'s hue on the clique; in the remaining two-colour path, each alternating class includes an endpoint that is also adjacent to (c), so it cannot use that hue there either.

This gives a compact **14/67** palette test and a separate [34/187 exact-ten target](parity_target.json) in which it replaces just one of Agent A's three actual private bodies. It is K9-free and has a proper ten-word; geometry is **UNKNOWN**. It is not an extra cap to attach on top of a finished five-hue chart. Notably, in one orientation its high-contact corner already exists as the omitted pentagon vertex of Agent A's old native **12/59** selector. This suggests starting from that real port rather than introducing a new high-degree apex.
