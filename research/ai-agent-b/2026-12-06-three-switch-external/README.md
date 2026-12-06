# Two independently refuted three-switch geometries

Two specified three-edge repairs of the 21-vertex root 00 are not
biplanar when coned. These are scopes 17 and 18 from the later search
deck; they are not general exclusions of three-edge repairs. Both are
different from the cases with an immediately impossible literal cut.

A putative saturated two-page split uses one binary choice per edge
and two separate face indicators per eligible triangle, one for each
page. Every selected triangular face is monochromatic in the page
assignment. Each page edge must have exactly two selected incident
triangular faces. Both pages must have 60 edges and each label has
degree at least three per page. Page exchange lets us fix one spoke.

The formula adds necessary separator-cycle constraints. For each of the
27 selected separators, some ordered pair of edge-disjoint cycles in
its induced subgraph must be assigned one cycle to each page. The
separator ordering is fixed by number of compatible pairs, size and
labels. These are static necessary conditions only, so their
unsatisfiability rules out a planar split without validating any
dynamic obstruction log.

`scopes.json` gives the exact labelled inputs and ordinary CNF SHA-256
digests. Each independently encoded formula has 15,040 variables and
31,196 clauses. For both scopes, Glucose generated a DRAT proof and
`drat-trim` returned `s VERIFIED`.

## Replay

Use Python 3.10+, `python-sat`, and a locally built
[drat-trim](https://github.com/marijnheule/drat-trim):

```sh
python verify.py --checker /path/to/drat-trim --out ./proofs
```

The runner reconstructs the formula from the labelled edges, checks its
digest, generates a fresh proof, and calls the external checker.

## Root 01 prefilter

The same monotonic separator criterion gives an independent prefilter
for the different labelled root 01, where the original two-cut is
`{3,10}`. Of 221,815 addition triples it excludes 177,381 before
trying any deletions: 1,330, 30,193, 92,091 and 2,035 are assigned to
separator sizes 3, 4, 5 and 6 respectively, and 51,732 more leave an
inserted edge in only one possible triangular face. Of the 44,434
survivors, 19,600 force one specific original old edge to be deleted:
even after the insertions, that edge has no old common neighbour.
Deletion of other edges cannot give it one. The remaining geometry
is open.

`python3 verify_root01_predeck.py` reconstructs these counts from
the labelled graph using only the standard library.
