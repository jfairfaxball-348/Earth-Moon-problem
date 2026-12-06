# All single bridge-or-diagonal swaps of the critical trim

Keep the labels and the edge count of the exact-ten 177-edge trim.
Remove one of its edges and insert one of the 134 previously missing
bridge-or-diagonal arcs singled out by the
[separator proof](../2026-12-06-separating-disk/README.md).
None of the **23,718** resulting labelled swaps can be an Earth–Moon
10-colour witness.

There are 190 disjoint classes under explicit permutations that
preserve both the original graph and the set of 134 target arcs.
For 188 classes we give a proper nine-colouring of a named member,
which transports to the whole class. The last two contain literal
K9 subgraphs, independently of their nine-colourability. The latter
use the [Battle–Harary–Kodama theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7)
that the complete nine-vertex graph is not biplanar.

Run `python3 verify.py` here to replay the whole orbit covering and check
the supplied proper colourings or complete nine-vertex edge sets. No
SAT solver or timeout is used. This does not cover arbitrary swaps
without a targeted insertion, or two-swap descendants.
