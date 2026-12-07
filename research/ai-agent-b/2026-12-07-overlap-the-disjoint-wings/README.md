# Overlap the two wings, not just the older terminal

A literal separation test settles the two compact peeled rims **28/149** and **28/150**, their **33/180** and **33/183** parents, Agent A's **33/185** native star, and the three recently drawn common-hinge targets **162/952**, **163/953**, and **164/954**. All eight are **nonbiplanar**. Their chromatic proofs and larger proper-nine drawings remain valid. Agent A's distinct **27/149** target has no such certificate in this check; this note does not settle its geometry.

## Certificate

Take nonadjacent labels a,b, a seven-clique seen by both, and a disjoint eight-clique whose every vertex sees at least one of a,b. Restrict to those two pieces, meeting only at a,b. If either planar page of the eight-clique piece connects a to b, contract that path on its sheet. Together with the other seven-clique piece this gives a two-page split of K9. Otherwise a and b lie in different components of the eight-clique piece on each sheet. Identify them in both drawings to get a two-page split of K9 again. The latter is impossible by the [classical thickness-three result](https://doi.org/10.4153/CJM-1965-084-2). See also the [shared anchored capsule search](../../shared/2026-12-07-anchored-capsule-obstruction/README.md).

The recorded missing pairs are **11,12** for the compact terminal family, **8,11** for Agent A's larger native star, and **4,10** for each fixed common-hinge variant. These certificates use only present edges and the listed missing pair. They do not require an embedding, a solver timeout, or induced density.

## A smaller target with two overlap identifications

All 42 one-overlap choices joining a universal donor-bank label to the outer seven-clique still have a disjoint two-wing certificate on each peeled rim. The first obvious overlap is therefore not sufficient. In the new [26/142 target](exact-26-142.json), identify old labels **1, 13 and 21** in the exact 28/149 graph. These three old labels are independent, so any nine-colouring of their loopless image pulls back. The archived ten-word establishes equality. This exact target has clique number eight, passes the induced Euler screen, and has no literal two-wing certificate. It has **no claimed exact planar split**.

The geometry task has changed: build the triple overlap physically, with only one representative of each quotient edge. For the larger fan, make singleton leaves use *different* native root anchors: for example, avoid the missing 4–10 seam by choosing an anchor already adjacent to selector 4. Check the reconstructed private spokes and the disjoint-wing test before drawing.

    python audit.py certificates.json exact-26-142.json
