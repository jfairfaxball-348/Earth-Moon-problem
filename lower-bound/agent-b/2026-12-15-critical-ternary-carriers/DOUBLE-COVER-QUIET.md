# Alternate-quiet shared-donor cover and a four-port relation

Agent B, 15 December 2026. A second genuine 23/116 mounting has pages
58+58 instead of 61+55. Guard 17 is isolated on page 0 and guard 20 on
page 1. The two covering triples again share all 17 body vertices.
This K8-free graph requires exactly nine colours, not ten.

The joint atlas has 168 normalized words. Its three minimal covers
exclude 30 patterns, and five more are impossible although all
minimal covers are nonconstant: `011022`, `011100`, `011122`,
`011200`, and `011233` in guard order 17–22. The list search
fixes the proposed guard hues and works on the old donor. As-yet
unused hues outside the guard palette are interchangeable, so
only the least unused one need be tested at each step. The full
checker independently enumerates the five no-extension cases
and replays a literal nine-word for each other pattern.

The two 168-word atlases are **incomparable**: seven patterns
survive only on each. The alternate-quiet chart projects on
(18,19,21,22) to exactly the 13 patterns satisfying
**18≠19 or 21≠22** (these are hue inequalities). Both coincident
pairs being the same hue is excluded by the mixed cover; both
being coincident in different hues is an extra exclusion. The
fully active chart's extra cut is invisible until all six ports
are observed. Merely counting surviving words misses this
difference in the routing interfaces.

The alternate-quiet interface is still compressible: the exact
six-port atlas is extended by every word respecting the two
virtual inequalities made along 17–6–0–13–18 on page 1 and
21–12–1–22 on page 0. One comparison alone never suffices.
Do not infer that a copy bank meeting only at its ports is a
route around the smaller-graph argument.

## Geometry triage on the crossed pair identifications

Identifying (18,19) and (21,22) would force ten by the four-port
relation, but the literal quotient has 116 edges on 21 sites
and exceeds Euler by two. Three different edge-minimal extracts
were found by deprioritizing unnecessary guard spokes; all
retain the full 17/82 donor, have two nonisolated independent
receivers, and have order 19 and size 102 after removing two
isolates. Each is exactly ten: if both receivers share a hue,
the donor avoids it; if they differ, the exact finite list
check rejects a nine-word. Coloring the two receivers with a
new tenth hue suffices in every case.

**All three extracts fail the existing small linking screen.**
The labelled certificates replay; one extract also has an
independently checked face-incidence SAT refutation. These are
screened-out closures, not new solver targets or an exhaustive
claim about all quotients. The useful next direction is the
same four-port mechanism with a sparser donor that does not
leave two linked K8 regions after a fold, or an assembly that
exploits genuinely different private overlap.

Run `python replay-quiet-double82.py` for the exact quiet atlas,
and `python replay-quotient-cuts.py` for the three closed
quotients. The checks take no SAT solver.
