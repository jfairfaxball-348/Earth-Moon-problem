# Two overlap roles for the guarded Ore wings

A single shared body label cannot unblock the 41/226 guarded target's left donor. If a left K₈ misses that label, keep just that K₈, its complementary terminal contacts, and the full right wing. The two pieces again meet only in the old spine. The [cone transfer](../2026-12-07-overlap-the-guarded-ore-bodies/README.md) would give the forbidden ordinary cone over K₈. The four left K₈s of this donor have no common left-private label. There are **36** two-label sets that meet all four and no singleton that does.

Take one such pair and identify its two roles with **distinct** real right-body roles. Each original edge survives in the image, so a nine-colouring would pull back to the original exact-ten graph. Removing duplicate edge images preserves that reasoning. The two new **39/222** images below have explicit ten-words, no K₉, and pass the induced Euler bound. They also admit independently checked proper-nine physical lifts:

| Identifications in the old numbering | Actual lift | True shared body representative in the lift |
| --- | --- | --- |
| 12 = 29 and 23 = 40 | 45 labels, 111 + 111 | Physical label 15 touches both exclusive bodies at the second junction |
| 16 = 29 and 23 = 40 | 45 labels, 112 + 110 | Physical label 15 touches both exclusive bodies at the second junction |

In both cases the second junction is a real common label with incidences on both sides, not just a projected identification. The first junction still has separate representatives. Other copied roles are kept explicitly. **No exact 39-label split is claimed.**

The five-role interface induces an eight-edge wheel in both targets. The two exact pages, if planar, would have to be triangulations. Each must contain a cycle of this interface, as a forest cannot separate two regions of a plane triangulation. The labelled wheel allows **16 ordered allocations of its eight edges** with a cycle on each sheet, so this condition is not an exclusion. It is a concrete alternative to starting the next drawing from arbitrary page assignments. The right deck retains a K₉ minus the terminal edge after deleting both new shared roles. Thus the smaller cone obstruction still transfers if both guard-to-terminal paths survive that deletion on both sheets. Use a chart that makes at least one of those paths unavailable.

For the smaller 33/183 single-overlap route, there is an additional design requirement on the right deck. If deleting the shared body label leaves the right guard connected to both terminals on both sheets, the earlier transfer still applies. The surviving right K₉ minus the terminal edge also forbids a left terminal path that avoids the guard, even if that path uses the new shared label. The terminals themselves stay connected in the restriction after deleting that label, since a right K₉ minus the terminal edge survives; otherwise it could be completed on that sheet. In any planar split of the 16/82 right deck, each connected sheet has at least 40 edges. An articulation separating two nontrivial components would cap it at 39. Therefore a single-body overlap that truly removes the exterior path must make the guard an actual leaf at the shared label on one sheet: a 15-label triangulation plus that leaf, with a full 16-label triangulation opposite. This is a geometry target, not a claim that such a deck has been found.

Replay both physical drawings, exact images, and interface allocations with `python check.py` (NetworkX and Python-SAT).
