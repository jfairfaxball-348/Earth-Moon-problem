# The two-universal order-16 clean-shadow case

The [rebate theorem](../2026-12-06-order16-clean-donor-no-rebates/README.md)
reduces the order-16 case with two old universal vertices
u and v to a seven-vertex-critical factor H on 14 labels with
46 edges and no possible positive rebate. The bare cone is
saturated. The [small-order bound](https://kostochk.web.illinois.edu/docs/submit/cca18y.pdf)
forces a spanning edge-critical subgraph to keep all 46
edges. The [clique-free bound](https://rstation.ai/problems/earth_moon/papers/97)
shows these factors contain a K₆, so enumeration can anchor
that clique.

For all three reported classes, an explicit checked labelled
representative has independence number three and two disjoint
K₆ subgraphs. The independent census below reached all atlas bodies and verifies that these are the only three classes.

Because the bare cone has zero slack, every chosen group must
be neutral. A singleton cannot be neutral (its repaired degree
is at least seven). A neutral pair must contain both deleted
endpoints: an unaffected member sees at least eight old
neighbours. A neutral triple must also contain both endpoints:
two untouched independent members have distinct non-nested
old neighbourhoods, so they see at least nine neighbours
between them, above the neutral limit of eight. A group of
size four necessarily contains both endpoints too, since
the original donor has independence number three. A larger
group cannot be independent after clearing only one edge.
Thus at most one neutral group can occur.

If the cleared edge is not uv, at least one of the disjoint
K₆ subgraphs still forms an eight-clique with u and v.
It meets the selected group in at most one label. Replacing
that label by its shadow if necessary and adding the apex
makes a literal K₉.

If uv is cleared, no neutral group exists: the only
independent group containing both u and v is the pair itself,
whose neighbourhood has fourteen labels. The graph is now
I₂ joined to the cone on H. That cone is eight-vertex-critical,
and its two K₇ subgraphs formed with the apex contradict the
[false-twin uniqueness lemma](https://rstation.ai/problems/earth_moon/papers/56).
This does not settle the one-universal order-16 profile.

## Complete independent census

Pick one K₆ and let W be the remaining eight vertices. If the
complement of H[W] has f edges, there are exactly 3+f
edges from the six-clique to W. Every W vertex has at
least six old neighbours. Summing the W degree excesses
gives 11−f, so f≤11. The exterior atlas is generated from
all seven-label atlas graphs by adding a vertex with every
possible neighbourhood and testing exact isomorphism.
It contains 2,481 unlabelled exterior bodies through f=11.

By [Gallai's low-degree theorem](https://www.cs.toronto.edu/~molloy/webpapers/gallai.pdf),
the degree-six vertices induce a graph whose blocks are cliques
or odd cycles. After removing at most 11−f potentially higher
vertices, the outside must therefore contain such an induced
subgraph of the required size. This retains 546 exterior bodies.
For each, the native checker enumerates every sorted clique-row
mask with the needed degree and edge counts. The low-mask
and nonadjacent-neighbourhood dominance cuts are necessary for
criticality. All remaining cases get an exact backtracking
colour test and complete edge-deletion colour tests.

The completed ledger shows 73,747,306 labelled row leaves
before the final low-mask and dominance filters, 7,579
non-six-colourable leaves after those filters, and 16
edge-critical hits in three isomorphism classes. The
independent ordinary SAT checker verifies those hits again,
including the exact chromatic number, every edge deletion,
independence number and the disjoint six-cliques.
This reproduces the three classes reported by Paper 97.

```sh
python3 clean_order16_exterior_atlas.py --n 8 --cap 11 --out exterior.txt
python3 gallai_exterior_filter.py exterior.txt --out masks.json
python3 -c 'import json; print("\n".join(" ".join(map(str,[r["body"],*r["possible_low_masks"]])) for r in json.load(open("masks.json"))["retained"]))' > masks.txt
g++ -O3 -std=c++17 clean_order16_critical_exterior.cpp -o scan
./scan 8 46 exterior.txt 0 0 1 masks.txt > hits.txt
python3 check_crit14_anchor_hits.py hits.txt --out verified.json
```
