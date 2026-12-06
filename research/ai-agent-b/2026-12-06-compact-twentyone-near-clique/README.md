# Order 21: a compact root and an outside K9 minus at most three edges

Let a biplanar graph contain the [12-label compact control](../2026-12-06-compact-nine-colour-control/README.md) as an induced subgraph. If the nine outside labels induce a graph with at most three missing edges, the whole 21-label graph is nine-colourable. This is a specific order-21 exclusion, not an order bound for all biplanar graphs.

## Conditions in the replay

Assume a non-nine-colourable graph. The [order-twenty theorem](https://rstation.ai/problems/earth_moon/papers/18/v2) gives minimum degree at least nine and a proper nine-colouring after every new-label deletion. The [two-universal-vertex theorem through order 24](https://rstation.ai/problems/earth_moon/papers/151) allows at most one universal vertex. An outside set with $r$ labels and $e$ internal edges can have at most $1+6r-e$ contacts into the old control; the replay imposes this for sets of size at most three and for the whole outside set.

For each of the six old nine-colour palettes, every partition of the outside into independent colour classes must fail Hall. A group can use only colours available at all its members. Each chosen Hall failure requires enough actual contacts to cover its common forbidden colours. The formula also encodes a literal palette extension after each new-label deletion, and forbids K9, the [compact core obstruction](../2026-12-06-compact-saturated-core/README.md) and violations of the [forest-separator constraint](../2026-12-06-cycle-separator-compact-k8/README.md).

There are nine missing-edge shapes: one with zero missing edges, one with one, two with two, and five with three. The complete K9 is immediate. The other scopes use independently checked DRAT refutations. Two induced-core geometric certificates are needed for the single-missing-edge case. Each generalizes to all graphs with the same induced core deficit, too small a total deficit, a boundary contained in the certified boundary, and no additional edges within that boundary. Restricting the boundary graph cannot increase its [corner budget](../2026-12-06-near-saturated-boundary-budget/README.md). The other scopes require no learned geometry cuts.

    python check.py /path/to/drat-trim

Requires python-sat. Use --case to select one missing-edge shape by index.
