# Keep the counting proof while rearranging the contacts

The [smaller-palette construction](../2026-12-07-smaller-palette-spares/README.md) depends on **covering each marked pair** with each donor vertex, not on any fixed individual contact. Delete a contact when the rest still covers every marked pair, or choose a new cover in the actual receiving faces. The exact ten-colour lower bound then survives without relying on a fixed dense edge image.

The ordinary-centre allowance also works for **any** host independence bound (r), not only (r=2). In a nine-colouring let (j) hues appear on the donor. Any two host labels sharing one of those hues must be an *unmarked* nonedge. If a fixed set of (t) centres meets every unmarked nonedge, a whole host colour class using a donor hue has at most one label outside the centres. Across all donor hues these classes cover at most (j+t) host labels. Every other hue covers at most (r) labels. So at most (j+t+r(9-j)\leq k+t+r(9-k)) host labels can be coloured. A host with one more label requires at least ten colours.

The six-colour donor replay draws a **26-label graph with 113 edges** on pages **60 + 53**, with the full image of a **21-label exact-ten target** and a proper nine-colouring on the physical labels. One redundant donor contact was removed without weakening the cover. The target keeps all 21 vertices in its nine-core (every vertex has degree at least nine), unlike two of the smaller controls whose low-degree vertices can hide the same smaller colour obstruction. No target is claimed biplanar.

Run `python check.py` with NetworkX installed to replay the palette proof, the labelled planar layers, and both proper colourings.


**Geometric follow-up:** [The labelled separator check](../2026-12-07-spare-covers-cut-guidance/README.md) rules out this specific fully identified 21-label target: its 113 edges require one triangulated sheet, but its separating labels induce a forest. This does not affect the actual two-page lift or the general colour-counting rule. A new contact cover should route across that separator rather than retry this exact geometry.
