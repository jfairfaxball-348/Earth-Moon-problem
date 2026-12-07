# Route the guarded Ore wings through a shared body

## Why the disjoint guarded spine must transfer the cone

Let two wings meet only in the spine (g, a, b). The right wing contains K₉ missing just ab, with a and b the missing-edge endpoints. Suppose its two restrictions in a biplanar drawing are connected. On the left, the two terminal components after deleting g must be distinct on each sheet. A path between them would otherwise add ab to the right sheet by contraction, making K₉ biplanar.

Fix a sheet and a terminal t. In the left terminal component with g restored, the edge gt can be added if not present: take a g-to-t path through that right sheet and contract its interior. Its interior is outside the chosen left component, even if it uses the other terminal. Do this **independently** for the two terminal components. They can now be glued at g with their temporary guard edges on the outside face. The two terminals are cofacial across those components; draw ab there and contract it. Attach the other components at g as before. This produces the left sheet with a and b identified. The argument works for both sheets, and one deletes the duplicated temporary guard edge from one sheet.

In the guarded Ore family the new vertex from merging a and b has a spoke to every left donor vertex. Thus the **ordinary cone over the left donor would be biplanar**. No singleton or saturation assumption about the left sheets is required. The 16-label right wing here has 82 edges, so each planar sheet would have at least 40, whereas a disconnected one can have at most 39. Connectivity is automatic. In particular:

- **34/185, 41/226 and 48/267 are closed.** Each left donor contains a K₈, so its ordinary cone contains a K₉.
- The earlier verdicts closing 29/160 and 55/314 stand. The physical proper-nine lifts of all these targets are unchanged.

This strengthens the [previous sheet-budget result](../2026-12-07-budget-guarded-ore-wings/README.md). It rules out pursuing a sparser **disjoint** left wing with this same right wing, not just certain dense left donors.

## Construct away from the transfer

Make a real left donor vertex and a real right Ore body vertex the same label. Keep the two chromatic arguments: they embed individually and still impose opposite relations on the terminal pair. But the new common label may lie inside the terminal component: the exterior path used above is no longer guaranteed to be exterior. A draw-first alternative is a right equality wing in which the guard can be disconnected from a terminal on one sheet. Neither change implies planarity by itself.
