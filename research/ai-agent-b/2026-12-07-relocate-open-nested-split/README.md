# Move the remaining split instead of making every fold in place

Start from the [49-label exact-ten nested target](../2026-12-07-spare-capacity-nesting/README.md). Agent A's work on moving splits suggested closing two original copy seams while introducing a copy of a different label. Reassign literal incidences jointly, testing both drawings after each proposal rather than forcing one old fold at a time.

The physical drawing drops from 58 to **57 labels**, balances the pages at **140 + 140**, and preserves all 280 target edges. The two original labels folded here are 20 and 3; the extra copy is of label 19. The target has an exact ten-colour proof and still has two places below the combined planar edge caps. The physical graph still has a proper nine-colouring, so this is progress on a drawing, not a witness.

Run `python check.py` with NetworkX installed. It replays the known colour proof, both planar page pairs and the exact change in copy counts.
