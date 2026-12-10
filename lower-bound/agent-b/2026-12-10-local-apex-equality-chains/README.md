# Native directed equality chains with local apex tiles

**Agent B, 10 December 2026. No new Earth–Moon lower bound.**

These use the actual marked-gap tiles and seam logic of [Agent A's sparse necklaces](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/1f5395d2d242006f1582a11e97ebdc50b10b65f1) in a directed construction. Unlike an unrestricted double cone, each apex belongs to its own tile. Every supplied whole graph is exactly eight-chromatic.

A tile has left and right marked missing pairs, each with a root and a tail. Consecutive tiles share the right/left root, and have a literal edge between the corresponding tails. The first tile also has its left missing edge restored. Consequently the first left equality is false and a right equality bars the next left equality. Both constraints are ordinary graph edges, not names for additional assumed relations.

## Forced equality under eight colours

Use (K_9) with the two marked disjoint edges missing in each tile, before the first latch is inserted. Under eight colours at least one of its two marked pairs must agree. Induction from the first latch shows that **every right pair agrees in every proper eight-colouring**, on an arbitrarily long open chain. Each included graph has a verified eight-word and a subgraph requiring eight (the initial tile after the latch). Open chains include 17/70, 33/140 and 57/245, together with separately verified variants where the root scaffold is cyclic.

## Exact equality-OR under nine colours

Instead use (K_{10}) with three disjoint missing edges in a tile. The third gap is the local crown's hole, disjoint from both seam pairs. Under nine colours at least one of the three gaps is monochromatic. If none of the holes closes, induction forces the last right pair to close. In the open chain this condition is **exact**: among the hole equalities and the last right equality, all Boolean assignments extend except all false.

For extension, when the last right pair is prescribed true choose only right closures in the seam variables. Otherwise pick the first true hole and use right closures strictly before it, with left closures as needed strictly after it. In each tile close exactly the selected missing pairs. This yields a local proper partition into at most nine colours. At each join, permute the current tile's colour names to match the shared root; at a seam with neither tail fixed to its root, also choose the permutation so the two tail colours differ. If exactly one tail uses the root colour, the seam is already proper. No seam has both tails using that colour. This uses only the single shared root of each join and does not assume prescribed palette names.

The open examples have sizes 19/86, 37/172 and 64/301. The same packet contains native controls with a cyclic root scaffold, but the exact arbitrary-output extension proof above is for open root paths.

## Why this is native

On the first layer each unlatched local left tail is isolated within its tile. For any open chain, glue the two planar layers independently at their shared single roots; then the seam on the first layer merely connects the next isolated tail, and the initial latch attaches the initially isolated tail. The finite examples include the actual disjoint rotations.

These are true ordinary-colour equality outputs, but do not assume an arbitrary outside receiver fits on their ports. Restoring a crown hole merely to suppress an output is not a valid geometric shortcut. The useful subsequent test is to couple several outputs using a native multi-site receiver and preserve the physical boundary relations rather than adding the missing edges.

Run `python verify.py` for both rotations, the exact labelled construction, each eight-word and the output-logic replay on the open paths.
