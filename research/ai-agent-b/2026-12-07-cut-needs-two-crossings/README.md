# An independent separator needs two crossing edges

The 26-label, 143-edge [compact target](../2026-12-07-colour-safe-target-compaction/README.md) has a four-label separator (S={9,10,12,13}) inducing just the cycle (9,10,13,12,9). Its two components after deleting (S) have sizes 6 and 16. In a hypothetical planar split, one sheet has 72 edges and the other 71. The saturated sheet is a triangulation, so it must contain a cycle on the separating set. It spends all four cycle edges, leaving (S) independent on the near-saturated sheet.

The near-saturated sheet would become a triangulation after adding one edge. If that edge does not cross between components of the target minus (S), then (S) still separates and induces at most one edge, contradicting the separating-cycle property. If the edge does cross, each face containing it is a triangle whose third vertex lies in (S). Take such a third vertex. Its neighbours in the proposed triangulation include vertices from both components, but none from (S). The cyclic link of its neighbours must cross between the two sides at least twice. Only the single added edge can cross. This too is impossible.

This proves that the **particular** 26-label target is non-biplanar, without a solver exhaustion assumption. The exact ten-colour proof and the actual 32-label proper-nine drawing are not changed.

For construction, either create genuine cross-component contacts while preserving the colour proof, or release at least two edges of geometric capacity at a cut of this type. Adding one nominal completion contact is not enough. This is a routing requirement, not a ban on compact targets.

## A new drawn crossing

Deletion trials found two redundant target edges: 8–9 and 8–14. Removing both leaves a **26-label, 141-edge** exact-ten target. In the next physical drawing the real contact **5–20** crosses the old cut. The new exact-ten target has **142 edges** and deleting the old four separator labels no longer disconnects it. Its physical lift has **31 labels**, with **71 edges on each actual planar layer**.

Both modified targets have an independent nine-colour refutation and an explicit ten-colour word. The two actual lifts still have proper nine-colourings. Neither modified target is yet certified biplanar. Run `python check.py --drat /path/to/drat-trim` with NetworkX and python-sat installed to replay the original obstruction, the new actual crossing and both independent refutations.
