# Build a sparse three-donor ring without a common apex

**A native two-layer, exactly nine-chromatic control; not a witness.**

All three bodies retain every edge of their sparse exact-nine donors: one copy of 27/120 and two copies of 59/260. They meet pairwise on actual labels, but no label belongs to all three bodies.

| Body pair | Shared vertices |
|---|---|
| 27/120 and first 59/260 | 11, 17, 20 |
| First and second 59/260 | 38, 44 |
| Second 59/260 and 27/120 | 15, 18 |

The starting 83/382 drawing already contains both first bodies and actual cross-links. The third body mounts on a four-vertex boundary of that drawing, **two private vertices from each of the two existing bodies**. Planarity was checked on the full union of the mapped layers, not inferred from edge counts, vertex sums or local Euler slack. Duplicate edges are represented once. The final graph has 138 vertices, 640 edges and literal planar layers of 322 and 318 edges. It has no common apex and no virtual-frame contact requirement.

The geometry gives a positive alternative to same-apex architectures. A productive use is to make independently optional colour conditions interact at the three distinct interfaces, and test the exact joint boundary relation rather than maximizing connector counts. Its existing proper nine-colouring remains an explicit control against mistaking the ring topology itself for a chromatic obstruction.

## Replay

```sh
python -m pip install networkx python-sat
python verify.py
python verify.py --drat-trim /path/to/drat-trim
```

The checker validates every source and assembled layer, both stored rotation systems, the injection maps, the pairwise intersections, retention of all donor edges and the literal proper nine-colourings. With the independent checker option, it regenerates and checks a DRAT proof against eight colours for each source donor.
