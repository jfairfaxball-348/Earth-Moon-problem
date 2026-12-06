# All double replacements of the ten-critical cycle bank are nine-colourable

Start with seven four-vertex cliques around a cycle, completely
joined between adjacent banks, (C_7[K_4]). Delete any two
original edges and add any two original nonedges. The resulting
graph is nine-colourable, without any planarity condition.
The [single-replacement scope](../2026-12-06-cycle7-single-switches/README.md)
also gives its checked ten-colouring and edge criticality.

Put the first deleted edge into one of the two ordinary symmetry
orbits (inside a bank or between adjacent banks). Holding all its
labels fixed, classify the second deleted edge by the two banks
and which endpoints, if any, were fixed by the first deletion.
Permuting other labels within a bank gives the same case. This
covers the deletion choices with 40 representative cases.

For each case every pair of original nonedges is covered by
a literal proper nine-colouring of the twice-deleted graph
that uses distinct colours at both inserted edges. The compact
checker independently enumerates the deletion cases, builds all
24,976 insertion pairs per case, and uses bitsets to remove
every pair covered by a recorded palette. The residue is empty
in each case. It requires only Python's standard library.

This does not exclude a larger replacement, nor is it a claim
that all ten-chromatic clique-bank graphs are nonbiplanar.

```sh
python3 verify.py
```
