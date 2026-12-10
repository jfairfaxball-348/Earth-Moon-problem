# Complete immediate routes at three actual sparse reserved edges

On a sparse endpoint receiver or a folded version, hold an actual
reserve edge `uv` and a proper nine-colouring of its deletion with
`u=v` in colour. With the reserve removed, a one-component Kempe
switch can split the endpoints exactly when some two-colour subgraph
using their common hue puts them in different components. A real
edge between the responsible components can close that route without
invalidating the saved word. This is a donor-side geometry operation,
not another tip attached to a fixed marker condition.

| Completed native layout | Real new edges | Missing routes before → after | Distinct two-switch escapes |
| --- | ---: | ---: | ---: |
| 41/205 | 3 | 2 → 0 | 138 |
| 42/216 | 6 | 5 → 0 | 133 |
| 40/201 | 7 | 4 → 0 | 112 |

All three include the literal reserved edge, have checked sphere
rotations on both layers and still admit ordinary nine-colourings.
The verifier enumerates all one-component moves through two switches,
modulo global names.

The short escape decks also guide future geometry. For an escaping
word W, any same-label remesh that preserves the saved equal-end
word and the reserve must add an edge among the pairs monochromatic
in W but not in the saved word. Without such a new edge, W is still
proper regardless of deletions or reassignments. There are respectively
10, 11 and 7 replayed escape words with pairwise disjoint sets of such
blocking edges. This is a **necessary count of new edges in that
specific scope**, not a per-layer deletion bound or a measure of
proximity. It does not constrain other seeds or growth by new vertices.

Run `python3 verify.py` for the actual partitions, donor lower bound,
both ordinary words, route closure, short escapes and disjoint blocker
sets.
