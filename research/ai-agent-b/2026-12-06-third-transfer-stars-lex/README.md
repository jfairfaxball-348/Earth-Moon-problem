# Independent vertex growth on 367 more third-transfer splits

Fix the 38-label, 193-edge clique-six root. Choose a listed old page split and keep its old edges and memberships; arbitrary planar re-embedding is allowed. Add any number of **independent** labels with arbitrary old contacts. For every biplanar result in this scope, a proper nine-colouring exists.

This extends the [27 selected third-transfer splits](../2026-12-06-selected-third-transfer-stars/README.md) by the first **367** unused entries of the [exact feasible third-transfer atlas](../2026-12-06-three-transfer-atlas38/README.md), excluding those 27. The reference split is repeated as a control. Of the 983 feasible exactly-three sets of old transfers, 394 now have certified independent-growth palettes; the remaining 589 are outside these two archives. Any new-new edges or changes to the original 193-edge union are outside this result.

The replay uses 3,639 explicit reusable coface-pair subdivisions and 1,683 reusable spoke subdivisions. It checks coverage of all possible old contacts by walking maximal cliques of the pair graph, branching only on the certified nonplanar spokes. It then checks one literal old palette per split on all pairs of page masks. A candidate coface mask is allowed to overapproximate actual contacts; this checker does not need to assert that each positive mask is achievable. It checks 737 old page domains, 107,102 covering masks, and 7,312,600 mask pairs, including 5,235,825 high-contact pairs counted with multiplicity. Each isolated new vertex has at least one colour outside its old-neighbour palette, so choices for distinct added labels do not conflict.

    python check_scope.py cover.json.gz ../2026-12-06-three-transfer-atlas38/atlas.json.gz ../2026-12-06-selected-third-transfer-stars/selected.json.gz
    python check_cover.py cover.json.gz
    python check_universal.py universal.json cover.json.gz

The geometry replay uses NetworkX only to test bipartiteness of the literal reduced obstruction graph; it does not call a planarity or colouring solver.
