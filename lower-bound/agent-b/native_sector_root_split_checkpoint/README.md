# Split a real donor root through two planar sectors

Agent B. Replace a high-contact existing donor site by two actual adjacent
sites, preserving the original donor on all other labels. On each page,
divide the old root rotation into two contiguous sectors. Only a boundary
contact may be deliberately shared between the two new sites. Keep the new
edge in one verified page. The held edge really belongs to the graph:
deleting it permits the two copies to receive their shared old colour.

This is not an exclusive split, because some old neighbours keep edges to
both new sites. The checker independently verifies the whole two-page
union and each proper colour word. The old body left after removing both
copies still has positive total weight greater than eight times its
independent-set cap. Hence in any nine-colouring all nine colours occur
on the old body. Two distinct available colour classes for the copies
extend exactly when the residual old labels partition into seven
independent classes under the old cap. The verifier enumerates that
condition without a SAT solver.

The recorded split designs are proper-nine controls. Neither two
different planar drawings nor a smaller count of colour-pair assignments
is evidence of a ten-colour witness by itself. Run `python -S verify.py`.

| Root-rotation construction | Ordinary-nine class pairs before local chords | After actual drawn chords |
| --- | ---: | ---: |
| 27 vertices, 142 edges | 1,020 | 336 at 147 edges |
| 27 vertices, 144 edges | 912 | 420 at 148 edges |

The last column is exact, including the residual seven classes after
each change, not a count made by testing only the two marked colours.
The held comparison and the equal-end nine-colouring with it absent
are retained in both lines. The attached record includes explicit
ordinary nine-colourings of the complete graphs.

A separate 28-vertex control splits a second actual root and keeps both
closing edges in its checked planar layers. It admits nine and has an
equal-end nine-colouring with the second closing edge removed, while
the first stays present. It demonstrates genuine composition of two
drawn splits, not an identification or two virtual comparisons.
