# Tiny cross deficits still force an integer bank lift

For a cycle bank ring of odd length r>=5, a cross edge changes
the bank label by +1 or -1 modulo r. Give every directed edge that
signed integer, so reversing it negates the value. The sum on a
facial closed walk is a multiple of r. A nonzero sum costs a walk
of length at least r; its length surplus over four is at least r−4.

Take a connected triangle-free plane cross page with h>=3
vertices and 2h−4−d edges. Count all facial walk lengths, including
repeated sides of bridges. Their total surplus above four is 2d
by Euler. All lengths are at least four, and the signed bank sums
over all oriented faces add to zero, because the two sides of each
edge cancel. Thus a nonzero facial bank sum requires at least two
such faces, and at least 2(r−4) surplus. If d<r−4 this cannot
happen. Since facial walks span the plane cycle space, all cross
cycles then have zero signed sum and the bank coordinate lifts to
integers. In particular the cross page is bipartite. Its only
possible nonquadrilateral faces have even length.

The conclusion applies componentwise to a planar page on n labels
with global d≤2: any component on h>=3 has local defect≤global d.
Indeed if another component is an isolate it uses one vertex and
zero edges, adding two units of global deficit, and a two-vertex
component adds at least three. Any other component on h'>=3 adds
at least four. Components of size one or two lift trivially.

Consequently a 28-label C7 cross skeleton with 102 or more retained
cross edges forces **both** pages to be integer-liftable, for each
page has defect≤2. For a connected page, defect zero is a
quadrangulation, defect one has one hexagonal facial walk, defect two
has two hexagonal walks or one octagonal walk. Some walks may have
repeated vertices if the page has a cut, so a plain all-simple-cycle
SAT model would underestimate the actual domain. This is an
extension of the exact 104-edge voltage condition, not an exclusion
of any of the near-tight domains.

At δ=1 one page may be an extremal quadrangulation plus a pendant
vertex (its adjacent face acquires a two-edge spike). At δ=2
an isolated vertex can appear beside one extremal component.
These exceptional cases must be included before any near-tight
exhaustion claim.

## An explicit eight-chromatic control close to the tight cross case

The [actual quadrangulation construction](../2026-12-06-quad-cross-sharpness/README.md)
also gave a separate 28-label graph with 150 edges, including
101 original cross edges and 40 of the 42 original within-bank
edges. Its two certified planar pages have 76 and 74 edges.
It has chromatic number **exactly eight**. There is a literal
eight-colouring and an independently replayed ordinary CNF
refutation of seven-colourability. This control is just outside
the 102-edge hypothesis above, and is not claimed to satisfy it.

```sh
python3 verify_quad_bank_artifacts.py exact-eight.json
python3 verify_eight_control.py exact-eight.json --out ./proof --drat /path/to/drat-trim
```

Both checks can be reproduced directly from the labels and
face lists. The second uses `python-sat` and an external DRAT
checker. Nothing here implies a ten-colour biplanar witness.
