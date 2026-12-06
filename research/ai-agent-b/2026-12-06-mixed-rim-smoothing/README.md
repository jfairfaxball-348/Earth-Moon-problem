# Four mixed compact ten-colour leads fail rim smoothing

The four labelled 23-vertex graphs packaged here contain disjoint induced copies of the [11-label pentagon control](../2026-12-06-eleven-label-nine-critical-control/README.md) and the [12-label near-saturated control](../2026-12-06-compact-nine-colour-control/README.md). They really require ten colours, but are **not biplanar**. Their first page-assignment probes had only reached time bounds.

## The obstruction

Use the [rim-smoothing argument in the pentagon-core paper](https://rstation.ai/problems/earth_moon/papers/145), Section 2. In a planar page, a connected component outside a $K_6\vee C_5$ core cannot touch two nonconsecutive rim vertices. A path between such contacts with all interior vertices outside the core could be smoothed into a chord on that page, without changing the other core page. This chord and the common rim neighbour of its ends give a triangle joined to the six hubs, hence a forbidden biplanar K9. Thus one connected exterior component touches at most two rim labels per page, which must be consecutive when there are two.

The disjoint 12-label donor has 59 edges. Its restriction to each page has at least 29 because the other page has at most 30. It is therefore connected on both pages: a disconnected planar graph on twelve labels has at most 27 edges. This donor can contact at most four **different** rim labels of the old 11-label core across the two pages. Each of the archived graphs contacts all five, so none can split.

The same smoothing argument shows why an attempt to expose all five rim labels in one face on each of the two compact 11-label pages cannot succeed: a single new label with spokes to their union would be a connected exterior component on each page. This statement is about the compact pentagon core, not an arbitrary 9-colour donor.

## Replay and frontier

Every graph has an explicit proper ten-colouring. Normalizing the two donor palettes gives five choices on the eleven labels and six on the twelve. For each of the 30 pairs, a global nine-colouring would require a perfect matching between the two sets of colour classes, permitting a match only if the classes have no cross edge. The literal audit checks that none exists and that the cross edges touch all five rim labels.

    python check.py

The remaining mixed-join branch must leave at least one rim untouched. A geometry budget alone never certified the four exclusions.
