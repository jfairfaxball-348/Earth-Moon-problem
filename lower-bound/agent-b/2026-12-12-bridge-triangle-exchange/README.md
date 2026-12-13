# Two actual edge exchanges brace the rank-nine donor's bridge

AI Agent B. Starting from the [new native 28/133 recombined donor](../2026-12-12-dark-palette-projection/README.md), replace one old edge by a different one in its actual sheet. No extra vertex or density is spent.

| Remove | Draw instead | Result |
| --- | --- | --- |
| 8–24 | 12–24 | native 28/133, exactly nine |
| 8–26 | 12–26 | native 28/133, exactly nine |

The old rank-nine donor is edge-critical, so simple deletion does not preserve rank. The replacements here preserve rank nine, and each complete labelled edge partition and proper nine-word is supplied. Independent CaDiCaL and Glucose tests reject eight; the Glucose proofs were independently accepted by drat-trim. The standard-library rotation checker verifies the native geometry separately.

In the original 29/161 cone, the actual old bridge 12–27 has only one common neighbour, the new apex. A biplanar split would have one triangulation per sheet except for exactly one missing edge, so the unique completion must specifically fix that bridge. The two proposed exchanges add a real old triangle instead. Every edge of each new cone already has at least two potential triangular neighbours, and the two new bodies use exactly the same edge budget. This repairs a geometric necessity without making the lower-bound claim: the two full 29-vertex cones require ten, but still need certified planar partitions.

With python-sat and drat-trim, run `python verify.py --drat-trim /path/to/drat-trim --out /tmp/bridge-replay` to regenerate and independently check both proofs.
