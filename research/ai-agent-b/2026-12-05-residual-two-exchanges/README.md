# Residual two-edge exchanges: five graphs, one complete geometry exclusion

The [earlier edge-exchange checkpoint](../2026-12-05-edge-exchanges/README.md)
left some colour tests unresolved for seeds 12 and 13. Replaying
the retained nine-colouring blockers, then using exact
independent-set cover on the residual cases, settled those
colour tests. Five additional labelled graphs were retained
across the two seeds. Each has 26 vertices, 142 edges and
chromatic number exactly ten. None is claimed as a witness.

## Short colour certificate

For each graph, the replay checks the actual two deletions
and two insertions from its parent, a proper ten-colouring,
and two adjacent vertices that cannot lie in any independent
triple. There is no independent set of size four. Thus a
nine-colouring would have distinct classes of size at most
two for the two marked vertices, and at most seven other classes
of size three. This reaches at most 25 vertices, not 26.

## Geometry

RX1 is not biplanar. Its deficit from two triangulations is
two edges. The exact labelled orbit deck contains 935 orbits
of distinct fill pairs; these are tested in both page-count
modes (0,2) and (1,1). In the latter mode there are also
12 repeated-missing-edge orbits. All **1,882** cases are
infeasible in the necessary two-page face model. The
geometry of RX0, RX2, RX3 and RX4 is not settled here.

The geometry archive stores the literal representative
pairs and graph permutations. The portable two-fill verifier
rechecks their coverage before solving the individual models.
It uses ordinary CNF and does not depend on the native
cardinality implementation used for the batch.

## Replay

From this directory, with Python, NetworkX and python-sat:

```sh
python3 verify_colour.py residual_graphs.json.gz
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_RX1.json.gz
```

The second command supports scoped replay such as
`--from-case 640 --limit 10`. A timeout is not a proof.
