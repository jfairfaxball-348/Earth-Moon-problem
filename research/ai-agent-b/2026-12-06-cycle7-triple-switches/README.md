# Every three-edge replacement of C₇[K₄] is nine-colourable

Start with seven four-vertex cliques on a cycle and completely join
adjacent cliques. This 28-vertex bank graph needs ten colours and has
154 edges ([base certificate](../2026-12-06-cycle7-single-switches/README.md)).
Delete any three original edges and add any three **original nonedges**.
The result is nine-colourable, with no planarity assumption. The
[single](../2026-12-06-cycle7-single-switches/README.md) and
[double](../2026-12-06-cycle7-double-switches/README.md) scopes were
handled separately.

First put an arbitrary deleted edge in one of the two orbits
(within a bank or between adjacent banks). Fix its labels and
classify the second edge by its banks and its already fixed labels.
Then fix the labels of both edges and do the same for the third.
This covers all triples by permutations of free labels in each
bank, giving 645 different labelled triples. Using all dihedral
motions and permutations within banks further reduces them to
107 orbits. The replay computes these orbits independently by
enumerating actual relabellings of the active labels.

For each deletion representative the evidence supplies literal
nine-colour partitions of the remaining old graph. For each
inserted edge the checker builds a bitset of all insertion triples
containing it. For each proper old palette it retains precisely
those insertion triples which would create a monochromatic edge.
A triple surviving every palette would remain in the intersection.
All 107 intersections are empty: 3,876 palettes cover all
1,848,224 insertion triples in each representative scope. No
colour solver or planarity heuristic is used by the replay.

As a separate check, an old nine-set has at least four missing
edges, verified by the 3,535 possible bank occupancies. So no
triple insertion could create a literal K₉ even before deleting
edges. This bound is not needed for palette coverage. Nothing
here excludes four or more replacements, or another choice of
banks or inter-bank edges.

```sh
python3 verify.py palettes.json.gz --complete
```
