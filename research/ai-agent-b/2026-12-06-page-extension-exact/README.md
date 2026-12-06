# Four checked literal page-extension closures

Fix the two labelled planar pages in each archived root.
Keep every original edge. Permit arbitrary new simple edges,
with no prescribed cyclic embedding, and at most the specified
number of original edges to be reassigned to the other page.
Every resulting two-planar-page graph is nine-colourable in
the four following scopes:

| Case | Vertices | Maximum original edge transfers | Geometry cuts | Literal palettes |
|---:|---:|---:|---:|---:|
| 0 | 21 | 2 | 1,470 | 27 |
| 1 | 33 | 2 | 1,607 | 9 |
| 2 | 21 | 2 | 18,738 | 143 |
| 3 | 38 | 0 | 21,600 | 602 |

The two order-21 cases use different labelled roots. The
order-38 cases with transfers are not closed by this checkpoint.
There is no claim about adding vertices, removing original union
edges, or moving more original edges than specified.

For each optional edge, the master chooses at most one page.
The original edges stay present on exactly one page. Necessary
Euler and transfer budgets apply. A recorded geometric cut is
valid because its actual labelled subgraph is nonplanar on the
relevant page. With no transfers, an optional placement already
nonplanar on its own is excluded by an independent literal test.
Each archived proper-nine palette of the original union then
prohibits every extension it would still colour: at least one
newly added edge must be monochromatic in that palette to
escape it. Unsatisfiability of this over-approximation proves
the stated closure.

The four masters were regenerated using NetworkX literal
planarity checks and externally verified Glucose4 DRAT refutations.
The verifier reconstructs the allowed placements, validates every
geometric cut, and checks all literal palettes before solving.
It does not trust the native search verdict. With NetworkX 3.7,
python-sat 1.8.dev24 and drat-trim available:
```
python replay.py 0 --out replay-0 --checker /path/to/drat-trim
```
Repeat for 1, 2, and 3. The case archive contains the exact
labelled roots, cuts, palettes and successful checker receipts.
