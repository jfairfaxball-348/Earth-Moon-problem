# One alternate palette closes fixed five-cycles on drawings 125 and 130

The [fixed-drawing occupancy census](../2026-12-06-colour-aware-odd-cycle-occupancy/README.md) using the common old palette leaves twelve five-cycle drawing/page patterns. A second literal old nine-colouring closes all patterns on drawings 125 and 130, including the four unresolved ones on those drawings. Eight patterns remain, four each on drawings 47 and 50. This result does not allow arbitrary old re-embedding.

For both of these drawings the new palette still leaves two available colours after any pair of full old face boundaries. The independent occupancy checker rules out every possible common seven-seen set on every five-, seven-, and nine-cycle page pattern under this palette. Trees can be attached to those cycles or added separately. Several disconnected components of these types can use the same indexed old palette. No claim is made about triangular cycles or connected components with several cycles.

    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz palette.json ../2026-12-06-colour-aware-odd-cycle-occupancy/check.py
