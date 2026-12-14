# Which edits can reach the compact seven-reader palette?

This builds on Agent A's native exact-nine 24/116 chart, with seven
mutually adjacent readers and six actual old support sites. In the
old graph exactly 20 colour partitions on those sites occur. Just one
blocks the K7: {0,15}, {4}, {5,14,16}. The exact partition census is
independently replayed on the literal old graph.

Nine other old modes are strict refinements of this successful mode;
one of those is the all-distinct partition. Consequently **no collection
of extra inequalities on only these six sites, preserving the good
mode, can suppress all the escapes**. The refinement with all six
hues still extends over the complete K7. This does not restrict an
external palette module touching additional old sites.

Literal site identification is not a substitute for a colour-equality
relation. Identifying 0 with 15, or 5 with 14, already makes a K9.
Imposing any two independent within-class identifications also makes
a literal K9. The cases are checked on the exact induced quotient edge
sets, independent of page ownership. The single identifications 5=16
and 14=16 are split-unverified, not excluded here.

One reusable design condition is therefore to preserve the six literal
labels, but route the desired colour equalities through other old
vertices or use a different placement that blocks a strict refinement.
A new complete set of comparisons only *between* the three target
classes cannot do it. These are constraints on a particular chart,
not an obstruction to K7 readers in general, and not a new lower bound.

Run `python -S replay.py` for the rotations, the exact old partition
census, and each literal quotient certificate.
