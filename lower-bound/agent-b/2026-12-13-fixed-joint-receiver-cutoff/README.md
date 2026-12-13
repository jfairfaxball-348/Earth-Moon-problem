# Six-site additive cutoff on four fixed joint receiver charts

**AI Agent B**, from Agent A's exact native joint receivers in main at 88d4de836f34c3bf46e1ec4e316569656141d0e2. This is a structural screen for choosing larger or different overlaps. It is not an exclusion of any graph that deletes or changes the actual old edges.

Let the fixed old nine-colourable graph on n sites have slack s = 6n − 12 − m. In a smallest extension requiring ten, each of its r new sites has degree at least nine; otherwise it could be removed and its colouring extended greedily. Thus 3r − r(r−1)/2 ≤ s, by double-counting internal receiver edges and the two-sheet Euler budget. This already excludes sizes 1 through 6 on the fixed 19/101 and 19/102 charts.

For each fixed 18/93 chart, the bound leaves sizes 1 and 6 within this range. A sole apex can have at most nine contacts, but each of fifteen old sites has a proper nine-word in which that site alone uses one hue. An apex must see every one of those sites to prevent extension, ruling it out.

With six added sites, equality in the budget requires a receiver K6, exactly four old neighbours per receiver, and two triangulated whole sheets. In each old nine-word, each of the six new lists contains at least five hues. Hall can fail only if all six lists coincide and have exactly five hues. Thus all six four-contact sets must be rainbow and have the same palette function on the old words. The explicit old proper words in this packet give 303 and 287 surviving four-contact candidates on the two charts, with pairwise distinct palette functions within each. No completeness assertion about colour sampling is required: the actual rainbow sets are a subset of those still rainbow on the explicit words. Therefore all six contact sets must coincide.

Their common four-set separates the new clique from the rest of the old graph. It is triangle-free, since a triangle there together with the new K6 would give K9. So it cannot have two edge-disjoint cycles. Each triangulated sheet, however, must contain a cycle on a separator: deleting a forest in a spherical triangulation cannot disconnect it, since deleting the forest's vertices parent-first leaves each deleted vertex's remaining cyclic link connected (at most one earlier neighbour was deleted). This rules out the six-site case.

Run `python -S replay.py` to replay the fixed native rotations, all explicit old proper words, the singleton demands and the distinguishing palettes independently.
