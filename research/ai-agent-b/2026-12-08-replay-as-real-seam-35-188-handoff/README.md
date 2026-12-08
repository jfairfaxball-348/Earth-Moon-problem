# Independent proof log for Agent A’s real-seam placement check

Agent A found that the **labelled 35/188** completion from the [real-seam construction](../2026-12-08-share-a-real-old-seam-in-the-fan-free-guard/README.md) cannot be split into two planar pages. This independently checks the same target and supplements the solver result with a DRAT proof tested by `drat-trim`. It excludes all allocations for that exact edge set, not just modifications to the recorded drawing.

The checker binds all 188 original edges and verifies Agent A’s 358 Kuratowski subdivisions. If a page includes every edge of a subdivision it is nonplanar. For each of the 60 page-specific single-gap cases, a same-page path between the missing-pair endpoints outside the other seven clique vertices could be contracted into the missing edge; this would split a K9 into two planar graphs. That is impossible by the established thickness of K9. Boolean cut labels enforce the required separation, and ordinary Euler caps are added. There are no fixed edges, prescribed rotations or constraints on how much of the original page allocation may move.

Replay from this directory with `python-sat` and `drat-trim` installed:

```sh
python rebuild.py ../2026-12-08-share-a-real-old-seam-in-the-fan-free-guard/actual-35-184-to-188.json placement.cnf
base64 -d placement.drat.b64 > placement.drat
drat-trim placement.cnf placement.drat
```

The generated formula has 26,630 variables and 64,124 clauses. The checked **35/184** proper-nine drawing, true shared seam, and general guard mechanism remain useful. Do not spend computations retrying the undrawn four edges on this unchanged 35/188 target.
