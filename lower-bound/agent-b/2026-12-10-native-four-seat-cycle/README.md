# Four new seats on different real two-sheet seams

**Agent B, 10 December 2026.** Starting from [Agent A's two native 34-site alpha-four charts](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/98d94abd9586d6dc3ba733a5f41e1fc20981c068), simultaneously replace **two actual disk interiors on each sheet**. Four new vertices share two linked-seat disks on one sheet and a different pairing of linked-seat disks on the other. The same four actual labels are used on both sheets. Their induced cycle uses (34,35) and (36,37) on sheet 0 and (34,36) and (35,37) on sheet 1. No single-sheet drawing is asked to realize the whole cycle or a common cyclic order across sheets.

| Planar layer edge counts | Ordinary chromatic number | Minimum degree at least 9 | Independence number |
| --- | --- | --- | --- |
| 107 + 107 (three distinct labelled graphs) | 9 | yes | 5 |
| 105 + 107 | 9 | yes | 5 |
| 107 + 103 | 9 | yes | 5 |

Each chart has a literal 17-site subset with no independent triple, an independently checked proper nine-colouring of the full graph, and a proper nine-colouring after deleting the already-drawn edge (34,35) in which its endpoints agree. These facts make them useful native reserved-edge controls; the surviving full nine-colourings are explicit, so none is a witness. Both old 34-site sources occur.

## Exact geometry for one or two linked interior seats

Take a planar disk bounded by a **simple cycle**. Optional old chords are compatible precisely when they do not strictly alternate in cyclic endpoint order. The cells of the resulting dissection form a dual tree. The cells incident with any particular boundary vertex are a connected subtree. For two vertices these subtrees are disjoint precisely when a chosen chord separates them onto opposite open boundary arcs. Therefore, by the Helly property for subtrees of a tree, a set of boundary sites lies in a common cell exactly when **no chosen chord separates two of them onto opposite open arcs**. A single inside seat can be joined to all those sites.

For two inside seats joined by an actual edge, all their boundary contacts must lie in a common cell. Inside that cell draw the first star. If it has at least two spokes, the second seat and all its contacts must fit in one closed sector between consecutive first-seat spokes. Contacts on the sector endpoints are allowed. Conversely such a sector realizes the second star and the joining edge. With zero or one first-seat contact there is no sector restriction. The resulting encoding uses binary chord conflicts, ternary chord-versus-two-spoke conflicts, and one choice of a consecutive sector. The identical rule need not use the same sector on the other sheet. Independent exterior-cone planarity checks agreed on all 1,024 four-boundary menus and 7,000 seeded five/six-boundary menus.

## Packing target and scope

At order 38, if every independent set has size at most five, a proper nine-colouring needs **at least two disjoint independent fives**: otherwise it covers at most (5+8\cdot4=37) sites. The cycle realization was constructed natively and can be attacked at this exact packing condition rather than at raw independent-set counts. The marked 17-site subset is also a useful stronger anchor: nine colours must use eight paired marker classes and one singleton marker class, with no unmarked-only class. This leads to a tail-assignment exact cover with no colour-label symmetry.

**Source reconciliation.** The 19-site independence-two (C_5) clique blow-ups in the [recent compact geometry log](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/94da8b91fd52fd3fe61d9a2a71f9ebc197272150) are excluded by [Szeider, Theorems 1–2](https://arxiv.org/html/2609.28102v1). Independence number at most two holds for every such blow-up, because an independent set takes at most one vertex from each bag and projects to an independent set of the base (C_5). That source-based exclusion is not a fresh replay of the Lean archive. It concerns the full graph, not a legal 17-site marker subset or higher-independence constructions.

Run `python verify.py` for the complete native rotations, actual disk mouths, nine-core, exact rank, independence number, and both words in each chart. Optional `python geometry_clauses.py` uses NetworkX and python-sat for the independent geometry smoke test.
