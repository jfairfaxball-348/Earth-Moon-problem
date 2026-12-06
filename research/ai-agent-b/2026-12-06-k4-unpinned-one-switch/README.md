# No single edge exchange repairs either of the two K₄-thread leads

This checks arbitrary new edges, not only those
consistent with a particular inherited ten-colouring.

The [literal linking witnesses](../2026-12-06-k4-thread-linking-closure/README.md)
must all be broken by deleting old edges; inserted
edges cannot destroy a nonbiplanar subgraph that is
still present. On the 37-label lead the intersection
of the witness edge sets is empty, so **every graph
with at most one old edge deleted remains nonbiplanar**,
regardless of additions.

On the 28-label lead the witness edge-set intersection
has six contacts. For each, delete it and check every
one of the 230 originally absent edges as a possible
insertion. The supplied nine-colourings directly cover
all 1,380 combinations: they are proper on the old
graph minus the deleted edge, and at least one gives
different colours to the endpoints of the proposed
insertion. This also covers no insertion. Every
single deletion outside the six retained contacts
leaves a nonbiplanar linking subgraph intact.

Run `python3 verify.py evidence.json.gz`. The
standard-library replay verifies all K₉ linking
supports and all ordinary nine-colourings without
relying on any SAT timeout. Edits deleting at least
two old edges are not addressed here.
