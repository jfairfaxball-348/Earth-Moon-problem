# Adding up to three hubs to three fixed old page pairs

Every legal extension by **at most three new vertices** of these three labelled two-page bases has a proper nine-colouring. Each root has order 21. The old page edge sets stay fixed, with no additional edges between old vertices. The extensions can use **any embedding** of those pages. New vertices may meet old vertices and one another, and their edges can go on either feasible page.

Each root has seven certified search scopes: one graph on one new vertex, the two graphs on two new vertices, and the four graphs on three new vertices, up to permutation of the new labels. The 21 resulting placement formulas were all independently rebuilt and refuted with external DRAT checks.

## Why the certificates suffice

Any legal placement must use an edge that remains planar when individually added to its chosen base page, and assign that edge to at most one page. We require the edges of the named outside template and use the ordinary planar Euler caps. For each supplied proper nine-colouring of the intact old graph, and each assignment of colours to new vertices that is proper on the template, a purported non-nine extension must choose at least one placement between equal-coloured endpoints. Literal nonplanar subgraphs and pairs of individually eligible edges that are not jointly insertable give further necessary exclusions.

A minimal extension that fails to admit nine colours has degree at least nine at every new vertex; otherwise deleting that vertex gives a smaller extension whose proper colouring can be extended greedily. Thus it suffices to refute the above placement formula with new degrees at least nine in every size and template. The tested family covers all smaller sizes as well.

## Replay

**python verify.py** with NetworkX and Python-SAT independently enumerates all individually possible placements and rechecks the underlying planarity and colouring data. It builds a plain placement CNF and verifies unsatisfiability. To check the supplied external proofs too, use **python verify.py --checker /path/to/drat-trim**. The proof shards contain 240 base-colouring certificates and 10,370 literal geometry exclusions. They concern precisely the three supplied roots, not arbitrary old page assignments, added old edges, or any general chromatic bound.
