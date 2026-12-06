# The remaining one-unit-slack nine-cycles on the fixed drawings

Keep a paired old rotation from the 163-drawing atlas, including all 193 old edges. Add a connected unicyclic new component with a nine-cycle. Remove its tree branches for the cycle test; the old two-list palette can restore them afterward. The [empty-face bound](../2026-12-06-odd-cycle-face-occupancy/README.md) handles 1,314 edge-count scopes, and the [tight path-link check](../2026-12-06-saturated-nine-cycle-faces/README.md) handles 276 more. The remaining 40 have minimum leftover old face deficit four. The finite replay closes all 343 page patterns in those scopes, and hence completes the nine-cycle result on all 163 fixed rotations.

Use the same literal old palette throughout. A failed odd-cycle list assignment has seven seen old colours at every vertex and hence at least 63 old contacts. The Euler deficit is at most five, and equals 68 minus the number of old contacts. Since four units are forced even with best face choices, there can be at most 64 contacts. Neither augmented page can be disconnected: in the planar Euler identity that adds at least three deficit units beyond face excesses. The bounded faces created by components only add nonnegative face excess. Face lengths count boundary occurrences.

The relevant last occupied face slot on each page has positive excess. If two new path components occupy the same face, at least one unit of best old-face coverage is lost, and the shared occupied face cannot be fully triangulated (the boundary links would join all new components). That would cost at least two units above four, impossible. Thus each new path has its own occupied old face.

Only three cases remain:

1. **Lost old-face coverage of one unit.** Every occupied face is triangulated and there are exactly 63 contacts. The colour masks must partition a common seven-set at each new vertex. Check all face-size multiset changes of loss one.
2. **Best old-face coverage, one occupied face deficient by one.** Every other occupied face is triangulated and there are exactly 63 contacts. The remaining path of k labels in a face of length B has exactly 2k+B−3 old contacts. The checker uses a relaxation for this path: any compatible complementary masks from the colours on that boundary with the right total count. Actual geometry can only narrow that domain.
3. **Best coverage, all occupied faces triangulated.** There are 64 contacts. Exactly one repeated old colour occurrence is permitted across the entire cycle, whether within a page vector or between two page masks at one vertex. All unions still see the common seven-set.

The saturated face vectors are enumerated by the boundary-link argument of the tight proof. The exact finite compatibility replay handles all three cases, using a superset of feasible geometries for the one deficient face. It does not allow arbitrary old re-embedding or assert anything about a new component with multiple cycles.

    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json --out /tmp/order38-c9-near --seconds 300
    python check_receipt.py ../2026-12-06-exact-two-face-stars/certificate.json.gz /tmp/order38-c9-near/status.json
