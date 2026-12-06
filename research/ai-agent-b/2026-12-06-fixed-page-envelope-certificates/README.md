# Fixed-page augmentation envelopes: all 28 families closed

For each of the 28 labelled base page pairs in the [switch-pack roster](../2026-12-06-kempe-switch-packs/README.md), **every simultaneous planar augmentation retaining the original page assignments has a proper colouring with at most nine colours**. An augmentation may add any absent edge on either page, provided the two resulting pages are planar and disjoint. This result does not allow moving or deleting original edges, using new vertices, or replacing the given page pair.

The distinction between separate insertability and simultaneous planarity is decisive. The union of all individually eligible edges contains a displayed ten-clique in 25 of the cases and a displayed fourteen-clique in the three larger cases (02, 23 and 26). The archive certifies these cliques in the relaxed unions. None of those unions is a witness.

## Why the finite certificate suffices

For a named base $P_1,P_2$, create one Boolean variable for every individually planar placement $(e,p)$: $e$ is an absent edge and $P_p+e$ is planar. These variables cover every augmentation of the fixed base pages, by planarity of subgraphs. NetworkX independently reconstructs all possible placements, without fixing a particular embedding.

Every hypothetical non-nine-colourable legal augmentation obeys three clause types:

1. An added edge is placed on at most one page.
2. For each recorded proper nine-colouring of the base union, at least one included placement joins equal-coloured endpoints. Otherwise this colouring extends to the augmentation.
3. A recorded geometry obstruction cannot appear on its page. It is either a literal nonplanar subgraph, or a pair of optional edges independently shown to make its base page nonplanar. At least one of the required placements must therefore be absent.

Together these clauses are unsatisfiable in each case. In particular, any genuinely planar augmentation is covered by at least one recorded proper nine-colouring. The retained proof uses 573 palette clauses, 2,057 literal nonplanar-subgraph clauses, and 2,810 two-edge conflicts. It needs no clique lower-bound theorem or contracted-clique exclusions. There are 99–219 eligible placements per base; all eligible edges have a unique allowed page here. Neither a timeout nor a provisional colour or geometry result enters the archive.

## Replay

- **certificates.json.gz** contains the fixed page pairs, all individually allowed placements, relevant colourings, geometry obstructions, the relaxed cliques and DRAT proofs.
- **summary.json** lists the 28 graph identifiers, optional placement counts and retained certificate sizes.
- **verify.py** reconstructs placements and clauses with ordinary NetworkX, checks the geometry and colour data, and solves each placement formula with CaDiCaL. **python verify.py --checker /path/to/drat-trim** additionally verifies every stored DRAT proof with an external checker. The replay does not depend on the search solver or its native planarity code.
