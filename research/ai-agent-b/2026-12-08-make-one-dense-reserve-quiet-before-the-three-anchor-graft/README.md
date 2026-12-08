# Two real dense-cap reserves and a quieter way to attach

In the split-side 93/530 construction, a single missing
probe contact in a dense cap can be restored by a same-layer
exterior path, yielding (K_9). Move one more true contact
from the conditional probe to the real right target. The
dense cap now has **two** missing probe contacts, not one.
We checked **32 native 10/42 cap charts**, with one of those
original reserves isolated on the quiet sheet. Each actual
edge is owned by exactly one page. Restoring either single
probe contact is no longer the old one-contact obstruction.

The full conditional colour proof still works: if the two
terminals match, every donor vertex must avoid their common
hue, regardless of which of the two terminals it actually
sees. We checked three **exact 93/530** originals. The balanced
4+4 split retains the original split-side anchors and has
maximum inherited edge score −15. In the 6+2 and 7+1
variants, one cut tip is itself a genuine shared anchor.
The 6+2 variant passes with score −13. The 7+1 variant fails:
an induced 43-label set has 250 edges, exceeding 246.
The maximum is over all sets of at least three vertices.
Thus moving one actual anchor onto the cut can help,
but making the receiver more asymmetric is not always safe.

These are new local native charts and exact targets, not
complete biplanar ten-colour graphs. In particular, the
quiet reserve chart omits the right target; its next step
is to put that right vertex in before stitching the donor's
new side to the three original shared anchors.

Separately, the [long Ore gate](../2026-12-08-build-the-three-anchor-gate-from-the-native-long-cone/README.md)
has progressed past its first receiver. Choosing the conditional
terminal separately for each new actual vertex creates a
**20/101 prefix with sheets 49+52**. Both terminals are original
labels and every vertex of that body prefix already sees one of
them. It is not a complete nine-colour donor, nor a witness.

Run `python check.py` with NetworkX for the original base
drawing, literal cap charts, colour proof, and density replay.
