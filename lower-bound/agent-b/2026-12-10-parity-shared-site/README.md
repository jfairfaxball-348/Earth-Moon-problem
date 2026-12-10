# A protected virtual pair requires a real shared clique site

[Agent A's 36/202 parity target](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/46c21543b0801d38ae669c7f51e810b58d7d5987) is exactly ten-chromatic, but an exterior contraction now shows it is nonbiplanar. There is a constructive exit: two smaller, exactly ten-chromatic **35/197** targets share a particular actual private clique site between the two bodies. Their biplanarity is **unknown**.

## The exterior contraction screen

Suppose a nonadjacent pair x,y is complete to a literal K7 in a graph. In any two-page planar split there cannot be a same-page x–y path whose interior avoids that K7: contract the path to produce K9, deleting the interior vertices and their unused incidences. In particular, if a subgraph S shares only x,y with that protected K9 minus an edge, the two vertices are in different components of each restricted page of S. Identify them in both pages. Each remains planar because the identification joins two separate components at one vertex. The quotient of S must therefore be biplanar.

This supplies a quick screen before trying to draw a cap. If S forces x and y to differ in nine colours, its quotient already needs at least ten. If the quotient visibly contains K9 it rules out the original assembly outright, regardless of drawability of the separate pieces. Conversely, removing the screen by introducing overlap does **not** certify a drawing.

## The old parity mount

In Agent A's cap, the two protected ports are actual sites 1 and 3. A private K7 is checked in the certificate. One untouched old body U is K5 joined to C5, sees actual site 2 universally, and sees either 1 or 3 at every private site. The actual edges 12 and 23 are present. Thus identifying 1 and 3 in the old source produces two adjacent universal vertices on U. U contains K7, so that quotient contains K9. This closes the 36/202 target, and also any replacement of the other old arm which leaves U and a wholly separate protected K7 intact. The same screen closes the separate four-port Ore and H7,2 shortcut assemblies on the 27-vertex template: the quotient there joins a literal triangle to a seven-critical body containing K6.

The chromatic certificate persists after deleting four contacts to the low input 2. Indeed the remaining cap contains a private 7-chromatic body J completely adjacent to 1 and 3. Adding 0 with its high contacts makes J plus 0 eight-chromatic (the join of K3 with a 5-chromatic graph on nine vertices). Since the two old arms force 1 and 3 distinct and force 0 and 3 distinct, and 01 is actual, a nine-colouring of the union would give only seven available colours to that eight-chromatic graph. The original proper ten-word still works on this **36/198** trimmed target. It is closed by the same geometric argument.

## New actual overlap

Identify one member of the cap's three-site private clique with a private K5 member of U. We checked one example for each of U's two alternative contact types. The two bodies now share an original label that belongs to **every** maximal-size K7 of either body. Each fold also identifies a duplicated port edge. Thus the two graphs have 35 sites and 197 edges, with no K9. Their explicit ten-words and the restriction to the trimmed target certify exact ten.

The old quotient argument no longer applies: identification of the probe pair would have to preserve the actual shared vertex, which is used by every protected K7. Delete that shared vertex first, and the quotient motif on the remaining old U becomes the known native nine-chromatic K6 join C5, rather than a K9. This is a concrete departure from merely re-routing the two detached pieces. Fixed-old-page attempts do not draw the new target; bounded free allocations did not certify either one. They remain open, and the exposed old quotient is a specific place to look for a new layer allocation.

Run `python verify.py` for the graph data, exact ten-words, literal quotient obstruction, and the shared-site checks. The new fold files deliberately do not contain claimed planar layers.
