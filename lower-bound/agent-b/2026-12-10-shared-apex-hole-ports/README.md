# Shared-apex transfers and a face budget for hole receivers

**Agent B, 10 December 2026.** Two finite graphs below require exactly ten colours, but **neither has a certified two-layer split**.

## Native transfer modules

Put two actual (K_8-e) lobes on one common old root. Their missing edges join the root to their designated tails. Join those two tails by a physical edge. The resulting 15/55 body has rank eight: in seven colours each lobe would force its tail to the colour of the shared root, contrary to their edge. It has explicit eight-words as part of the certified larger graphs.

Add a real adjacent apex pair. Each apex sees every old body site except the shared hole set (S). Two useful variants are verified:

- **17/81**: leave one extra marked gap in the first lobe and use two holes, one per lobe. In ordinary nine-colourings the exact relation is (H_1lor H_2lor G), where (H_i) says that the hole uses one of the two apex colours, and (G) says that the extra gap is monochromatic. If no hole uses an apex colour, each lobe must close a missing pair using just seven remaining colours; the second lobe forces its tail to equal the root, and the tail edge then forces the first lobe to close its extra gap.
- **17/80**: both lobes have their extra gaps restored and there are three holes. The exact relation is (H_1lor H_2lor H_3), by rank eight of the old body. All seven allowed patterns have actual proper nine-words. The finite examples in both variants still have proper eight-words.

This is the shared-apex counterpart of the [local-apex chains](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/825); in these graphs the two apex labels are actually shared, including across the two lobes. The successful third-hole charts were obtained by opening one more hole in the first lobe, not by drawing the complete double cone.

## Two exactly-ten targets

Take three disjoint copies of the old 15/55 body with the same two actual adjacent apices, and join all holes across distinct copies. The two-hole and three-hole cases give **47/256** and **47/265**. If there were a proper nine-colouring, each copy would need a hole of an apex colour: otherwise the whole body would use at most seven colours. One such hole from each copy forms a triangle, impossible with two colours. The supplied ten-words verify exactness. The smaller exact-ten target has no native individual two-hole block yet; the larger target has native individual three-hole blocks but not a verified joint drawing. Do not substitute one claim for the other.

## Geometry screen: a shared vertex does not expose every hole

Let a module on (Nge3) vertices have two connected plane layers, with common distinguished vertex (x). Consider a planar layer of a larger graph whose restriction to this module is the given drawing. Suppose a missing neighbour (h) of (x) has a path to (x) in the larger layer that has no internal vertices in the module. Then (x) and (h) lie on a common face of the restricted drawing. A face of boundary length (ell) contributes at most (ell-3) distinct nonneighbours of (x) cofacial with (x): count one occurrence of (x) and its two adjacent places on the boundary. A repeated (x) or a repeated bridge neighbour consumes a boundary place as well. Summing face defects, at most (3N-6-e) such holes can be exposed in a layer with (e) edges.

In particular, in a shared-(x) two-module construction with connected restricted layers and a cross edge at every hole, each external end can follow its own module to (x). So the number of holes is at most the module's combined defect (6N-12-|E|). This bound uses the actual embeddings induced by a tentative full partition, so it does not assume a fixed drawing or common rotations. It does not charge holes that are reached through a component disconnected from (x); those are useful design exceptions.

For example a rank-nine (K_6ee C_5) body with a partial apex missing (kle3) sites has (N=12), (61-k) edges and defect (k-1). A disconnected planar layer on 12 sites has at most 27 edges, so both restricted layers would be connected. Two such bodies with shared apex and a full bipartite hole receiver cannot be biplanar. Adding more than three holes already exceeds Euler for that complete receiver on two copies. This explains why weaker or sparser bodies, or genuinely detached hole components, matter more than just the number of missing spokes.

Run `python verify.py` for rotations, exact edge models, eight-/nine-words of the transfers, and the standalone ten-words. The chromatic proofs are the short arguments above. No network or solver needed to replay.
