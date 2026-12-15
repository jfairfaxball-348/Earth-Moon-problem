# Three-vertex docking for a pair of ternary colour flags

Agent B, 15 December 2026. The largest graph in this packet still
admits nine colours. It is a native palette part, not a lower-bound
witness.

## An independent docking triple on both pages

Use the 17/82 nine-critical donor. Remove the edge (1,14). Give each
of its 17 old sites exactly one contact to one of three independent new
guards 17,18,19. Rephase the two pages and place these contacts to get
20/98 [49+49], with the independent docking triple
(U,V,G)=(1,14,17) cofacial on each page. The packet records full
rotations of both actual pages and, separately, both rotations after
inserting a virtual degree-three star at the triple. The centre and
its edges are not part of the graph. The stars independently certify
the two docking discs.

In any proper eight-colouring, U and V must agree, since otherwise
restoring the deleted edge would eight-colour the original donor. In
a nine-colouring in which all three guards agree, the whole old body
avoids that hue. Thus the same equality holds **in a different hue
from G**. This additional input/output relation is lost if the module
is replaced by a three-guard NAE.

## A native 9-colour NAND of overlapping ternary flags

Use two such modules, rotated cyclically at their sole overlap:
the second module's (U,V,G) is identified with the first module's
(V,G,U). Gluing two discs with these three boundary vertices works
on each page; the stored literal rotations independently confirm
37/196 [98+98]. There are no shared edges. Define a flag to be 1
when its three guards use one hue, and 0 otherwise.

At nine, flag 1 in the first module implies U=V≠G; flag 1 in the
second implies V=G≠U. Here these expressions compare colours, not
vertices. So the flags cannot both be 1. The saved words realize
00, 01, and 10. At eight, both old deletion equalities apply even
without the flag assumptions, so U,V,G all agree. The packet also
gives a proper eight-colouring.

Add the literal edge (U,G)=(1,17) on page 0. This gives 37/197
[99+98], with the same three legal nine-colour flag assignments
(each is certified by the original word). The edge distinguishes
two vertices forced equal at eight, proving rank nine. The graph
has no K8, and the split has 6+7 unused Euler edges. The replay
checks every word, both rotations, the overlap map, the exact
critical-deletion reduction, and the chord. An optional short
RUP certificate checks the eight-colour contradiction after the
two elementary equality deductions.

## Scope and next design

The two copies share more than guard labels:
two output roles are glued to the other chart's output and guard.
The pure-NAE smaller-graph theorem does not cover this mixed interface. The stronger screen below does.
Do not put a third private copy on the same three vertices in these
drawings. On *each* page the private part of this chart is connected
and touches all three dock sites, so three such private parts on one
dock would contract to K3,3. That obstruction is for the stated
spanning pages, not for arbitrary alternative edge partitions.

A constructive next step is to route a second docking triple
elsewhere so that pairs of modules share different triples, or to
combine this exact 00/01/10 palette with an independent native
requirement supporting 01 or 10 but not 00. An isolated NAND does
not supply that positive requirement. More contacts that merely
change individual colour words need not change the flag relation.

Run `python replay-guarded-docks.py` with NetworkX. To replay the
optional Boolean certificate, run
`python replay-guarded-docks.py /tmp/flag37.cnf` followed by
`drat-trim /tmp/flag37.cnf flag37-eight.rup`.

## Exact interface and a stronger screen

The five-port interface is ordered (17,18,19,U,V), including *all*
guards and both output sites. Two literal edges are present among
these ports. The normalized nine-word atlas supplies a literal
extension for all **26** patterns that respect the literal edges
and the guarded equality. The only additional normalized pattern
compatible with the literal edges is `00012`: all guards equal but
the two outputs different. Criticality forbids it. This is an
exact existential interface, not just a necessary flag relation.

In particular, this specific chart admits every proper boundary
pattern satisfying the extra disequality 17≠18. Page 0 can supply
that virtual edge via the private path 17–10–2–18, which avoids the
other three interface vertices. Hence even this mixed chart has
a *sufficient-pair* compression at nine if copies meet only at
their five ports. Keep literal boundary edges, and contract one
such path per copy in its own page. The paths have disjoint
interiors, so the smaller boundary graph is biplanar; each proper
nine-colouring on it extends by the atlas independently in every
chart. The argument also admits any other disjoint-interior module
with its own extension-sufficient planar virtual comparisons.
This is why I would **not** recursively tile copies of this chart
at only the same five ports in the hope of forcing ten. The useful
next experiment is private overlap outside these ports, or a
different carrier for which no single virtual disequality is
extension-sufficient. The rank-nine control and its exact flag
relation remain valid.
