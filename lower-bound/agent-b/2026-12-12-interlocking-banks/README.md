# Interlocking palette banks with a real last edge on an arbitrarily long sparse donor

Two actual eight-cliques can be mounted on **different five-vertex cliques of the same rank-nine donor**, with four actual donor vertices and two actual new vertices shared between the two banks. The overlap is a literal K₆. Moving a few page assignments then makes the comparison between the two private new vertices drawable. The resulting charts are exactly nine chromatic, not witnesses at ten.

| Chart | Planar layers | What is fixed |
|---|---:|---|
| 23/112, 23/112 | 57+55, 58+54 | Two different five-site anchors, shared K₆; no final comparison edge |
| 41/196 | 101+95 | The same local architecture on a sparse K₈-free 37/169 donor |
| 23/113, 41/197 | 56+57, 101+96 | Both real banks plus the actual private-rim comparison |
| 33/162, 41/197, 49/232 | 81+81, 97+100, 113+119 | Terminal-capped continuations of the 23/113 drawing, keeping the same physical comparison |

## Geometric construction

Start with the [sparse rolling donor](../2026-12-12-direct-rolling-rank9/) rather than two nearly saturated bodies sharing only a palette quotient. Select distinct actual five-cliques $A,B$ of the donor with four common vertices. Put a real triangle over $A$ and a second real triangle over $B$, reusing two vertices of the first triangle in the second. Both triangles are joined to their own five anchors. The new vertices need not have contacts to the rest of the donor. In particular, a donor vertex outside both anchors has at most five neighbours in either eight-clique. This is a native way to provide many weakly anchored sites, as required by the [single-clique palette screen](../2026-12-12-shared-reserve-reader/PALETTE_SCREEN.md), without abandoning an exact rank-nine body.

The two private old sites are adjacent in the donor. Before the final edge, the four private sites induce a path of length three. The two private fresh ends of the path are the only remaining cross-comparison that does not create a literal K₉ by closing a triangle against the common K₆. This last edge did not fit either archived page in the three initial rotations. Reassigning actual page ownership in the local region works: the full four-site rim becomes a real C₄, while both entire planar layers are still present. The 41-site repair moves only edges of the ten-site patch. The 23-site repair allows changes to edges incident with that patch.

After the comparison is installed, both spare behaviours remain possible. In nine colours each eight-clique misses one hue, and the two missed hues can agree or differ. Deleting the comparison also leaves a proper nine-word with its endpoints equal, always in the different-spares branch: the common K₆ consumes six colours, so the private P₄ with equal ends uses the other three; its two disjoint bank edges then miss different hues. Thus the reserved comparison is properly drawable, but **only one kind of nine-word has been removed**, not every nine-word. The verifier checks both surviving spare modes and an equal-end word when that exact edge is withheld.

## Growing without moving the comparison

Use the 23/113 chart and choose the indicated rolling hinge strictly outside the two banks. Split it into two actual sites, giving each one its old neighbours from just one page. Mount a literal K₉ minus the hinge gap on those two sites, with seven fresh vertices. On each page this is a vertex sum at the unique old active copy, because its opposite alias is isolated on the old side. The comparison itself stays on its original page. Any eight-colouring of the new tile would make the two hinge copies equal; this recovers the previous rank-nine graph. Conversely either of the two nine-words, and the equal-end word with the comparison omitted, extends by colouring the hinge copies alike and its seven new sites distinctly in other colours.

The next hinge belongs to the new tile, and the same local tile can be used again. Repeat $r$ times to get $23+8r$ vertices and $113+35r$ edges, with both banks and the actual comparison fixed. A final replacement by a Sulanke graph minus a hub edge adds ten vertices and 49 edges instead. An eight-word of that cap would also force equal hinge copies, because otherwise the removed hub edge could be restored in the eight-word. For the extending nine-words, merging the two equal caps reduces to K₅ joined to C₅ and fits the given hue at the hinge. This gives $33+8r$ vertices and $162+35r$ edges, with density approaching $35/8$.

All final-capped receipts have no body K₈: the previous body K₈s use the split hinge with edges on both pages, so they cannot survive the split, and the cap has none. Every literal K₈ in the full capped drawings is within the ten-site bank patch, where it is the shared K₆ plus one of the four actual rim edges. This gives a small controlled interface and geometric slack away from it, not a proof of colour amplification.

Run `python -S verify.py` for the rotations, graph reconstruction, both proper nine-colour modes, equal-end words with the reserved edge withheld, and the K₈ inventories of the capped receipts. Rank at least nine follows from the explicitly replayed Sulanke and hinge argument, not from the mere presence of an eight-clique.
