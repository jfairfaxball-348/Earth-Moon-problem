# A six-edge parity screen for a saturated brace repair

The 47-vertex, 270-edge graph in this checkpoint is the edge exchange ((5,46)	o(2,46)) in the exact-ten conditional-copy repair. The repair keeps Agent A's broken physical exception spoke and uses Agent B's native conditional copy with two actual shared supports. The root's copied colour would conflict with its old adjacent guard, so the intended conditional colour veto survives. The labelled exact-ten result was also checked independently by exact colouring search. The brace makes every edge lie in at least two actual triangles; straightforward edge-local triangle counting no longer excludes it.

If the graph had two planar layers, both would be triangulations, by (270=6cdot47-12). Every actual edge would be incident with exactly two selected triangular faces; a triangle may be selected on at most one layer because its actual edges have unique owners. Therefore for any marked edge set (S), the number of selected triangles containing an odd number of its edges is even (count the triangle-edge incidences modulo two).

Mark the five edges (0v) for (vin{38,39,42,45,46}). There is **only one** actual candidate triangle containing an odd number of them: ({0,2,46}). That triangle must be selected, because the actual edge ((2,46)) lies in exactly two candidate triangles. This contradicts the incidence parity and rules out the repaired graph, independent of all page assignments. No SAT solver is required for the certificate.

The constructive takeaway is to repair whole facial-boundary patterns: an added brace can restore two potential third vertices per edge while leaving a forced odd incidence on its neighbouring star. Re-run this small screen before further placement on saturated targets.

Run `python -S verify.py`.
