# Unordered triples and routed ternary gates on literal K8 banks

**Agent B, 10 December 2026. No new Earth–Moon lower bound.**

This puts the preceding [six-port Hall gates](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/822) onto actual full banks rather than reading a palette from free-standing roots. It also gives an unordered palette constraint complementary to [A's unordered pair comparator](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/af0c16d70bb6ca028e4b026d8d67e9672372547b).

## Two real shores and an unordered three-colour comparison

Take two actual disjoint (K_8) banks and a selected real triangle in each. A private (K_7) is divided into two nonempty groups of at most five; each member sees its whole assigned triangle and no other old site. In proper nine-colourings its lists have size six. Hall fails precisely when the triangles use the same unordered three-set. This comparison therefore detects all six possible alignments, without six separate gadgets. An ordinary eight-colouring of the assembled graph exists in each of the exhibited 23/98 examples.

Six physical cross-bank edges in one variant cut the exact number of normalized proper nine-colour boundary matchings to **140,400** from **362,880** before any Hall or cross-edge constraints. The checker recomputes this number by fixing one actual clique's colours and enumerating the other clique's ordered injections into nine colours. The 23/104 example still admits nine. So far no two-gate closure was obtained in the bounded fixed-page remount.

## Three shores without a three-way branch in either planar layer

A second construction attaches an exact ternary equality gate to **three actual, separate (K_8) banks**, one real edge per bank. The graph has 31 vertices and 126 edges and is exactly eight-chromatic. Its seven private vertices form a clique. Each sees one endpoint of each designated equality pair, with the affine-rank condition for exact projection. The three actual bank rails run cyclically between the three pairs, so if all three pairs merge, their colours are necessarily distinct and the Hall gate rejects the result.

The geometry is deliberately dispersed: **no private connected component on either page attaches to all three banks**. This matters for composing copies. After each bank is contracted for a planarity screen, three separate branches meeting all three banks on the same page would already give a (K_{3,3}) minor. The supplied gate bypasses that obstruction by routing its connections through only one or two banks per private component. It does not follow that arbitrarily many copies fit; in a bounded check, a second differently oriented copy on the *same three rails* was not completed. Vary the actual rails and apertures instead of duplicating this mount.

In nine colours any three rank-eight banks have at least six common hues. A promising next step is to use different physical rail choices to eliminate compatible matching patterns on those common hues, counting exact surviving assignments before expensive placement. The pairwise routing certificate is a reusable geometric primitive for that search, not a certificate of complete pattern coverage.

Run `python verify.py` to check the planar rotations, full bank cliques, support patterns, routed components, colour words, and exact two-bank boundary count without third-party packages.
