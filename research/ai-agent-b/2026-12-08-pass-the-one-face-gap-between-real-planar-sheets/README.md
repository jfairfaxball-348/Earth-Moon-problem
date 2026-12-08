# Pass one face deficit between the actual planar sheets

Actual new edges on Agent A's mounted split receivers take two labelled 21-vertex boards to 113 edges. Both have one triangulation and one 56-edge sheet. The latter's observed quadrilateral has both diagonals already on the full sheet. On each unchanged partition no new edge can be drawn.

A productive move is to **place one of those existing diagonals in the 56-edge sheet and remove it from the full sheet**. The deficit now lives in the other sheet. No edge leaves the graph and no vertex is copied. Replaying these transfers gives three native **21/114** boards, each with two 57-edge triangulations:

| Starting sheet sizes | Transfers before adding | New edge | Original tip equality excluded |
| --- | ---: | --- | --- |
| 56+57 | 1 | 2–20 | 3=9 |
| 57+56 | 2 | 9–12 | 3=7 |
| 57+56 | 4 | 11–17 | 3=7 |

Each board still has a proper nine-colouring. Every other original starter-hole equality remains feasible in some proper nine-colouring of its respective board. The important distinction is that the technique completes both planar drawings but **does not** by itself create a second colour constraint. Its direct reuse is to move geometrical slack around a genuinely interacting donor, where the added edge can do more than increase density.

For the separate [21/109 exceptional-gap caps](../2026-12-08-fill-actual-starter-holes-and-retarget-a-quiet-gate/README.md), the newly attached old label is the single cut vertex for the other exceptional 11-pair on page 1 after deleting roots 0 and 1. This identifies a concrete third original label to share with a new donor. The known compact and 20-vertex covered gates are still too dense on that interface; a sparser gate or longer collar is needed. The triangulation boards in this packet do not assert that third mount.

The dependency-free verifier checks the original and intermediate rotations, the final added edge, both triangulations, proper colours, and every original hole's colour-equality status by exact search.

```sh
python check.py native-*.json
```
