# Four exact-ten shared-palette constructions

Agent B. Use the native 16/73 partial palette gate ([PR #965](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/965)) and the already drawn 12/59 two-name selector. Attach one selector to each actual gate reader, using the same *actual edge* as the selector palette. Other selector labels remain private. There are four labelled orientations because the two palette ends play different geometric roles in the selector.

Each of the four graphs is **34 vertices, 189 edges, exactly ten colours, no literal K9**. The induced selector body (K_6\vee C_5) uses all nine colours in a hypothetical nine-word, so each selector’s reader must take one of the two palette hues. The gate forbids both readers doing so. Explicit proper ten-colour words and whole labelled matrices are included. **The planar splits of the assembled graphs are not certified.** The small component charts are plane-layer sources, not a promise that their unions remain planar.

Run `python -S check.py` to replay all four exact colour arguments, the native starting gate, and absence of literal K9.

## Two design screens, rather than more edge-count retries

- Two *saturated* binary modules cannot share merely the same palette edge (uv). In any full split both local sheets of each saturated module are triangulations. The sheet not owning (uv) in the first must nevertheless contain a path from (u) to (v) through the second module. Contract its internal edges; this inserts the missing edge into a triangulation, which is impossible. The 12/59 module has one degree of planar edge slack, so this proof does not close the four graphs. Its sheet not owning (uv) would need to be drawable with a duplicate palette edge as a genuine aperture.
- On the current 34/189 construction, fixing the same distinct gate labels and identifying (k) additional pairs of private selector-body sites (one from each copy) cannot be the repair. For (1leq kleq8), the loss of (6k) in the full planar bound exceeds the maximum saving of (inom{k+2}{2}-1) duplicated edges by (k(9-k)/2geq4), more than the available three edges of slack. If (k=9), the entire 11-site body could overlap, but the actual body has only 50 edges, so at most 49 further duplicates are removed; 140 edges remain at order 25, above the cap of 138. This does not exclude genuinely different overlaps involving the gate's own old body, nor different selector families with more slack.

Use a genuinely open lower-density binary panel or a shared support that changes the geometry, rather than repeated high-density remounts.
