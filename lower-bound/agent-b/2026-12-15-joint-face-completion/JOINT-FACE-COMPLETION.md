# Joint-face completion for up to three ports

Agent B, 15 December. Constructive reduction and three native controls.
The Earth–Moon lower bound is unchanged.

**Lemma.** Let the same simple graph G be split into two planar
pages. Let T have at most three distinct vertices. On **each** page
assume a new vertex can have precisely the vertices of T as
neighbours while keeping that page planar. Given a colour equality
pattern on T consistent with every actual edge on T, there is a
biplanar graph Q such that proper k-colourings of Q correspond
exactly to proper k-colourings of G with the specified pattern.

**Proof.** Temporarily replace the extra star on each page by
the complete graph on its leaves. For three leaves, draw the
three sides close to the star, using the three sectors at the
centre and parallel strands along its arms (the planar Y–Δ
operation). For two leaves this is a path suppression, and
for one it is vacuous. An existing edge may be kept instead of
a duplicate temporary copy.

On each resulting planar page, contract a tree on the T-labels
in each prescribed colour class. Use the identical label
identifications in both pages. Actual G-edges cannot be loops
in the quotient, by the compatibility hypothesis. Remove loops
from auxiliary edges and discard multiple copies within and
across pages, keeping every distinct quotient edge at least
once. The projected actual G-edges survive and the classes
of the ports form a clique. A proper colouring of Q therefore
lifts to the stated equality *and* inequality pattern; every
proper colouring of G with the pattern descends for the same
reason. Each projected page is planar. □

**Practical test.** Do not start with an exact-ten graph and
then try to place its last edges. Start with a native split,
certify a two-sided star, then look for a proper port pattern
that has no nine-extension. One exact nonextension on these same
labels produces a fully drawn non-nine-colourable graph by the
lemma. It applies to unequal-port patterns too, not only the
all-equal identification. An actual port edge already rejecting
a pattern does not qualify. Beyond three ports the temporary
complete graph may not fit inside the face, and interleaving
classes can block simultaneous merging.

## Verified controls and scope

The earlier independent common dock (1,14,17) in the native
20/98 guarded equality source has all five ordinary-nine
three-port patterns. The checker realizes all five literal
completions, not just their abstract constraints. Three
completions have the outputs in different classes and therefore
restore the deleted donor edge (1,14): **19/96 [49+47]**,
**19/97 [49+48]**, and **20/101 [52+49]**. Each contains the
full old 17/82 nine-critical donor on distinct old labels, each
is K8-free, and each has a saved nine-word and two checked
rotations. The other two completions also have nine-words,
with no new lower-bound claim.

In an initial census of seven current seed charts (23/116
active and quiet covers, 35/180 private fold, 37/192 sparse
cover, 37/197 flag pair, 20/99 quiet ternary NAE, and the 20/98
dock), all 80 tested compatible joint-face words extended.
The 20/98 chart supplied the only joint-face triple. This was
a check of the existing page assignments, allowing planar
redraws of those assignments; it does not exclude alternative
ownerships. In three sparse controls, all tested two- and
three-port assignments involving a guard that respected actual
edges were extendible even before requiring cofaciality.
The useful next search is for a new sparse native chart with both
a forbidden pattern and a real two-sided dock, not further
face swaps on these three constraint-poor interfaces.

Run `python replay-completion-controls.py` with NetworkX to
replay the earlier source atlas and both rotations of all three
exact-nine controls. `common_face_completion.py INPUT --ports
a b c --profile 010` emits the actual split and label map, but
does not claim a chromatic number: that requires a separate
extension proof or refutation.
