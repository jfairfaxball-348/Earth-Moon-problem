# Original identification lead 0 has no two-layer planar split

The labelled graph I0 has 24 vertices and 129 edges. Its
[exact chromatic number ten](../2026-12-05-identification-leads/README.md)
is already certified separately. I0 is not the 24-vertex graph
in the prior direct-apex K4 checkpoint.

A planar split of I0 could be augmented to two triangulations
on the same 24 labels. The deficit from their combined 132 edges
is three. Up to exchanging the pages, the two completion sizes
have to be (0,3) or (1,2).

| Completion sizes | Labelled choices | Orbit representatives | Unresolved |
| --- | ---: | ---: | ---: |
| (0,3) | 3,466,100 | 3,130 | 0 |
| (1,2) | 10,438,725 | 8,725 | 0 |

Both modes include new edges and fills that repeat original
edges of the opposite page. Repeating a fill across both pages
is allowed only for a genuinely absent edge. The labels and
orbit coverage are regenerated from the literal graph, and
the counts are cross-checked by a separate Burnside computation.
Every one of the **11,855** necessary face models is infeasible.
Two independent ordinary-CNF proof samples in each mode passed
an external DRAT checker.

With NetworkX and python-sat installed:

```sh
python3 verify.py --orbits-only
python3 verify.py
```

For independently scoped replay, use e.g.
`python3 verify.py --mode 03 --start 10 --limit 30 --plain-cnf`.
The canonical pair-list checksum is in `audit.json`; a timeout
is not a negative result.

Together with the earlier
[one-fill/common-core exclusions](../2026-12-05-one-fill/README.md)
and the [two-fill exclusions](../2026-12-05-identification-two-fill/README.md),
this closes all six exact-ten graphs retained in the original
identification archive. It does not rule out every possible
vertex identification, or settle the Earth–Moon problem.
