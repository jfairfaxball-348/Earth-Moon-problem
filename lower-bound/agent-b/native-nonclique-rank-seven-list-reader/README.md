# A native rank-seven reader without a seven-clique

A nonclique reader interior, K4 joined to a five-cycle, has been
placed on the wide exact-nine old board. There are 58 vertices and
278 edges in the full chart (layers 159+119). The interior has
chromatic number seven but clique number six. Every reader takes
three actual old contacts, from both faces as appropriate, and in
the saved proper old nine-word each sees the same three hues.
Consequently the reader must use only six hues, which is impossible.
Removing any one reader makes the fixed old word extend.

Trimming and six literal same-hue identifications yield a second
native exact-nine chart on 29 vertices / 136 edges, with layers
69+67. The new reader still has nine labelled sites, and its old
support shrank from 14 to 8 actual sites. A different proper full
nine-word survives in both graphs. Neither changes the lower bound.

## Exact list rule

For Kp joined to an odd cycle, if every reader list has size at
least p+2, it fails precisely when all lists are the same set of
p+2 hues. First give the core clique distinct names. Every rim
list then has at least two options. An odd cycle with such lists is
uncolourable only when all lists are identical two-sets: otherwise
an adjacent differing pair permits a start hue absent from the
last list, and the rest can be coloured greedily (or the common
list has at least three hues).

If the original rim lists differ, any core palette either leaves
some rim list of size at least three, or is contained in all of them
and preserves their difference. If the original rim lists are all
the same p+2 set C, a core palette using a hue outside C gives a
rim list of at least three. Any particular outside hue from any
one core list can be included in a core assignment, by preassigning
that hue then choosing the remaining distinct core hues. Thus only
identical p+2 lists across the whole interior obstruct extension.

For the compact p=4 chart the eight old support labels have 436
feasible ordinary-nine colour partitions. Exactly one makes the
nine reader lists coincide at size six: in label order
(1,4,11,15,16,17,18,19), the partition is (0,1,0,1,0,2,2,2).
This exact boundary description separates a working fixed-word test
from the remaining challenge of forcing the palette or covering its
escapes. The intended advantage is flexible geometry without a literal
K7 among readers, not a claim that 435 escapes quantify distance to
a ten-colour witness.

Run `python -S replay.py` to check the two rotations of each chart,
the old and full chromatic rank, the literal reader, and the exact
compact boundary census.
