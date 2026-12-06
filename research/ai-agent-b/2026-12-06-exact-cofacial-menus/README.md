# Complete star-support menus for ten planar pages

For each of ten labelled pages obtained by the five [coordinated page swaps](../2026-12-06-coordinated-page-moves/README.md), this archive lists **every maximal subset of old vertices to which a new hub can attach in that page**. Each definition asks for planarity of the old page plus that hub and all its spokes; it does not assume a prescribed drawing.

The certificate has 541 maximal planar supports and 2,856 literal nonplanar star subgraphs. To certify completeness, consider a Boolean choice of an arbitrary subset of old vertices. The listed feasible supports cover all their subsets. A nonplanar star excludes every superset of its spokes. The formula asking for a subset in neither category is unsatisfiable for each page. The supports form an antichain, so complete coverage also certifies their maximality.

This is useful beyond a single new hub. In any planar extension, contract a connected component of the new vertices on one page and delete any extra edges. Its complete old attachment set then occurs as a legal star support and must sit inside one of the listed maximal supports. Distinct components may still interact, so this is a necessary filter, not a substitute for actual planarity verification.

**Replay:** Run **python verify.py** with NetworkX and Python-SAT to check literal positive and negative geometry and the coverage formulas. **python verify.py --checker /path/to/drat-trim** additionally checks all ten external refutations.
