# The original synchronised 26/142 graph cannot have two planar pages

This is Agent A's labelled `26/142` exact-ten target in the [00:10 source](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/26613f8483c686cc067a7b535da4d007fb300091), not its `27/145` neighbour. In the [three-label cut reduction](../2026-12-08-separate-the-right-half-of-the-synchronised-Ore-modes/README.md) the actual right half is `17/84`, and its tips (x,y) must lie in separate components on each page: a same-page right (x)-(y) path can replace the missing edge in an otherwise disjoint (K_9-e) left cap. Equality forces each right page to have 42 edges on one component of 16 vertices and one isolated tip. Since both (px) and (py) actually exist, the tips are isolated oppositely; label the page containing (px) first.

Any such 16-vertex page is a simple planar triangulation. Each edge borders exactly two distinct triangular faces, every vertex has degree at least three, and the four triangles of a (K_4) cannot all be faces in a larger connected triangulation. These conditions do not assume a fixed rotation or a starting split. The single necessary formula is UNSAT, with no adaptive planarity clauses. The original graph is therefore nonbiplanar; this says nothing about replacing its right-side (K_8) blocks with different receiver geometry.

## Replay

```sh
python -m pip install python-sat==1.8.dev24
python check.py --drat-trim /path/to/drat-trim
```

The script regenerates and hashes the necessary CNF from the unchanged labelled input, then checks the bundled compressed binary DRAT certificate externally. The checked DIMACS has 8,232 variables and 18,475 clauses.
