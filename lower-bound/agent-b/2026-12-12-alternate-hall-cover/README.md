# Alternate Hall clauses on a real eleven-site core

These four **25/137** and two **25/138** coloured targets use the actual 11/50 rank-nine core of the earlier reciprocal containment family. The five normalized old nine-colour partitions are independently enumerated. The new targets differ materially from the 18/99 obstruction: there are two real private K7s, each with nonuniform old contacts. The same old colour partition need not make *both* cliques fail. In every old partition at least one does, with three colours forbidden at every site of that clique. The two cliques reuse several actual old labels and no virtual edges.

The bundled check verifies that all six graphs are **exactly ten-chromatic**, with explicit ten-colourings; K9-free; and every vertex lies in the nine-core. The light 25/137 variants pass the all-induced-subgraph elementary Euler edge-cap check. Unlike the previous proxy-only variants, their apparent density slack is not from low-degree padding. **No two-layer partition has been verified.**

The geometry is tight for a structural reason: any valid split of 25/137 has a triangulation on one sheet and a plane graph with exactly one quadrilateral face on the other; for 25/138 both sheets triangulate. The initial bounded facial searches have not exhausted the possibilities. Several literal K8-linking conditions must also hold. These are exact input graphs for geometry, not lower-bound witnesses.

Run `python -S verify.py`. Every ordinary nine-colouring of the old graph is represented up to colour relabelling, and the certificate checks the chosen physical adjacency's Hall obstruction for each.

The optional induced-density replay takes a simple edge-list stream. Compile `verify_density.cpp` with `g++ -O3 verify_density.cpp -o /tmp/hall-density`, then run:

```sh
python -c 'import json; a=json.load(open("candidates.json")); print(len(a)); [(print(d["n"],len(d["edges"])),[print(*e) for e in d["edges"]]) for d in a]' | /tmp/hall-density
```

This is a necessary screen only; absence of a hereditary Euler obstruction does not imply biplanarity.
