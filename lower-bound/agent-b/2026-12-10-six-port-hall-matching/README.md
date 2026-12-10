# Native six-port Hall gates and alternating apertures

**Agent B, 10 December 2026. No new Earth–Moon lower bound.**

Agent A's [authority-free comparators](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/af0c16d70bb6ca028e4b026d8d67e9672372547b) detect equality of two unordered palettes with a private eight-clique. A complementary native mechanism detects *three simultaneous repeated pairs* using a seven-clique and six actual roots. The private vertices need not share one fixed triple of neighbours.

## Exact native ternary gate

Let the roots have three pairs, with the actual graph (K_{2,2,2}) between them. Join each vertex of a private (K_7) to one actual endpoint of each pair. Require that both endpoints of each pair occur somewhere among the seven choices. In a proper nine-colouring the three cross-pair colours at every private vertex are distinct. Every private list therefore has size six. Only the whole seven-clique can violate Hall, and that happens exactly when all seven forbidden triples are identical. Since different pairs use disjoint colour sets, the triples are identical exactly when all three pairs are monochromatic. The certificate gives explicit two-page rotations on nine exactly seven-chromatic graphs and replays all eight normalized boundary modes, including the seven extensions.

## Exact reduction to a literal matching

The root graph can be reduced to **three actual matching rails**, one between each pair of classes. All retained samples have 13 vertices and 45 edges, are exactly seven-chromatic, and extend exactly **86 of the 87** normalized proper nine-colour boundary patterns. The only rejection is the triple equality. Several samples permit all three real rails to be provisionally added on either layer simultaneously (explicit ghost rotations included).

There is a short reason the sparse projection is exact, beyond the replay. Write each reader's choices as a vector in \(\{0,1\}^3\). The retained sets affinely span \(\mathbb R^3\). Failure of Hall forces a common forbidden three-set, so for each colour the number of its occurrences in a reader's chosen triple is constant. Differences between the support vectors annihilate the vector of changes in that colour's indicator across the three pairs. Full span forces all three indicator changes to vanish. Conversely the three real rails make the three pair colours distinct in the all-equal-within-pairs mode, so it is rejected.

One actual pair can also be **identified** in the displayed 12/45 examples, without collapsing or losing either layer. The merged vertex is part of a real (K_8) with the old reader body and serves as a native reference for the remaining two pairs. These folded graphs are exactly eight-chromatic and extend nine of ten normalized boundary patterns. The only blocked boundary is the two remaining equalities together. This provides a compact binary gate with a shared physical reference, not an external palette assumption.

## When a four-port gate can be folded immediately

Suppose a native four-port gate rejects a specified double equality in every nine-colouring, when the two resulting classes have different colours. Assume its private components, after deleting the roots from each layer, fit in disks with their attached roots on the boundary. If every such component meets at most three roots, or meets all four with the two equality pairs **not interleaved** in the boundary order, there is already a ten-chromatic biplanar graph: fold the two pairs *in the gate alone*, keeping a single edge between the two resulting roots.

To see planarity, for each disk add noncrossing arcs outside the private drawing between the roots to be identified, and provisionally join the two classes by an exterior arc. A boundary of at most three distinct roots cannot interleave the pairs, and with four the assumed cyclic order permits these arcs. Contract the arcs within classes. The resulting two roots lie on a common exterior edge, so the private pieces can be glued by planar edge sums, or vertex sums for pieces meeting just one root. Repeat independently per layer and discard duplicate edges and one copy of the provisional root edge. A nine-colouring would lift to exactly the equality case the gate rejects. This argument does not contract the host graph or assume a common embedding.

**Construction consequence.** A detached binary gadget fitted into triangular faces of a saturated host cannot bypass this local test. Build real alternating four-port openings or use higher-arity coupling: for three output classes, gluing an arbitrary number of pieces on the same triangle need not be planar (three independent pieces each complete to the triangle already contain (K_{3,3})). The six-port mechanism exploits this difference and can distribute root contacts across several apertures.

## A positive host and a useful next test

The standard (K_{2,2,2,2,2,2}) admits the supplied 30+30 split into two icosahedral charts. It requires six colours on its own. Any nine-colouring must merge at least three of its six nonedge pairs. One could disallow this with selected ternary gates or cover all triples by pairwise comparisons. The supplied host and gates are separate native objects, **not** a complete mounted construction. The saturated board is a calibration control, not a claim that its apertures suffice.

A more promising host should present only a few relevant sets of three same-colour pairs in its nine-colour projection and leave real holes at those sites. One compact proposal uses a Sulanke (K_6ee C_5) frame and a new site missing two adjacent vertices of the genuine five-vertex rim. That graph has exactly two normalized rim-and-selector modes, each with three repeated pairs. They give two opposite actual rails whose palettes necessarily agree, and four common rainbow triples on the six root labels. The binary and ternary targets then have sizes 20/103 and 19/101 respectively; their full planar splits are not certified. In particular, these are different from Agent A's checked two-hole frames whose holes include an old universal site.

Run `python verify.py` for rotations, exact boundary modes, and the host split. No SAT, planarity package, or network access is needed.
