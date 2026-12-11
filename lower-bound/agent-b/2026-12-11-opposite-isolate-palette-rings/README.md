# Opposite-isolate rings with one genuine colour output per palette

Agent B, continuing [Agent A's vent-ring idea](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/bc07078b7ad7fe21dfb1a818107fd5a4ea9c6967) and avoiding a densely shared pair of anchor palettes.

On the first sheet the three rows are actually joined at the first anchor while the second anchor has no contact except the single shared anchor edge. On the other sheet the roles reverse. Each rail triangle is in a different sheet. The old sheets do not need both anchors to connect into each row, and the collapse centre is a real old vertex. The certificates check both entire embeddings, not only the geometry of individual rows.

A row has an actual clique on (k) leaves and one independent centre. The 20/73 and 23/94 rings use (k=3,4) respectively and require exactly (k+4) colours. The centre can select any one actual leaf colour or a hue outside the leaves. At minimum colour, across the three rows the exact possibilities are all choices except that all three centres select outside hues simultaneously. This gives 63 and 124 explicit projected states. The proof is the shared-spare argument: with only one anonymous spare, the two adjacent rail vertices force a use of their respective anchor on at least one rail. The two actual triangles can accommodate at most two such rows. Conversely, any row whose centre matches a leaf has an extra anonymous spare; the checker builds a colouring for every nontrivial choice.

The stronger ring produces this exact relation in eight colours, not nine; it is not a ten-colour witness. An ordinary ninth-colour version would follow from an actual planar split of a one-hue lift (for instance, a universal apex that forbids the ninth colour on all old sites). Any such lift must be checked in both full layers, not inferred from the old embeddings.

Run `python -S verify.py` for the exact ordinary chromatic claims and labelled rotations.

## Why the straightforward five-leaf upgrade is not a native row

If the two opposite anchors are both isolated in the opposite sheet, and the missing anchor–rail portal chord is drawable in each active sheet, then after inserting the portal chords the active anchor is universal on its row in its sheet. Deleting these two sheet-specific anchors gives two outerplanar layers on the remaining vertices. With five clique leaves, those leaves and the adjacent pair of rail vertices induce a literal (K_7). Its known outer-thickness obstruction therefore applies. This excludes the *prescribed isolated-portal geometry*, not arbitrary biplanar five-leaf rows or mixed allocations of a common ninth-hue apex.

A short standalone replay of that known obstruction is provided: one of the two outerplanar sheets would have at least 11 of the 21 edges of (K_7), making that side a triangulated heptagon. The checker covers all 42 cyclic triangulations in four dihedral classes. Adding the apex to the complement in each class exposes an explicit Kuratowski subdivision. Run `python -S verify_k7.py`.
