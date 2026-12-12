# A native spare-colour relay that cannot return after one change

Start with [two interlocking literal eight-cliques](../2026-12-12-interlocking-banks/) on a rank-nine donor. The missing hue at each clique in an ordinary nine-colouring is its spare. The new construction places a third actual eight-clique, using six sites of the middle bank and two fresh adjacent sites. On the principal drawings the consecutive intersections have size six, the two end banks intersect in only four sites, and there is no common six-clique anchor across all three.

Write the banks as A, B, C. Form C so that it retains both actual sites of B outside A. If B's spare differs from A's, then A's spare is used on one of those two sites: it occurs in B, but on no site of A. Because both sites were retained, A's spare cannot be the spare of C. Thus if the end spares match, all three must match. This is a constraint on **ordinary** nine-colourings, not a stipulated palette identity or a statement about precoloured labels.

| Spare relation of the three banks | Extends in the principal drawings |
| --- | --- |
| All three different | Yes |
| Only A and B equal | Yes |
| Only A and C equal | **No** |
| Only B and C equal | Yes |
| All three equal | Yes |

There are independently checked 25/126, 35/175 and 51/245 examples with those exact four modes. A 25/126 control with a different actual six-slot retention (five common end sites, rather than retaining both private slots) admits all five modes. The choice of actual shared slots, not just the degree or size of the bank, accounts for the difference.

## Design constraint for the next gluing

One cannot simply impose a second differently directed return-free condition on the same three banks by this exact membership trick. The retention above says that B has no site private among A, B, C. If two different banks have no private sites, then their union is a clique: each of its sites belongs to at least two of the three banks, so every two sites appear together in some bank. The union of two distinct eight-cliques then contains a literal K₉, which cannot be biplanar. A second condition must use a fourth real bank, a different colour mechanism, or weaker geometry rather than erasing the second set of private sites.

The package checks actual rotations, the underlying rank-nine donor via the recorded Sulanke/split-tile sequence, and all witnesses. The missing mode follows from the short argument, so there is no SAT dependency. Run python -S verify.py. This is a native spare-transition component; it does not raise the lower bound.
