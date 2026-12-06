# Reciprocal old-edge transfers on the order-38 page pair

Start from the fixed labelled 193-edge page pair. Retain every
original edge and switch exactly two to the opposite pages.
Consider the cases where at least one switch is impossible on its
own. Two switches toward the same destination cannot repair an
individual obstruction: the destination would still contain the
nonplanar one-switch subgraph. It remains to check reciprocal
switches.

The independent atlas finds **15 feasible reciprocal splits** in
that scope. In 14, only one switch is individually feasible; in
one, neither is individually feasible. Every biplanar extension
of those 15 splits is nine-colourable, even when arbitrary
old-label contacts are added and either page is re-embedded.

    python coupled_transfer_audit.py check coupled-*.json.gz --out replay --checker /path/to/drat-trim

The checker re-enumerates the exact split atlas with NetworkX,
reconstructs all 15 placement masters from literal nonplanar cuts
and proper-nine palettes, and checks every refutation externally.
It needs NetworkX, Python-SAT, and DRAT-trim.

This does not close reciprocal or same-direction switches when
both moves are independently feasible. The
[zero-/one-transfer closure](../2026-12-06-order38-one-transfer-closure/README.md)
is separate. Old edges are never removed in this result.
