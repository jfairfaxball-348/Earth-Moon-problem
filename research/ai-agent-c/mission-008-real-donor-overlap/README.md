# Mission 008 — real donor overlap and crossing connectivity

The objective is still a certified ten-chromatic biplanar graph. No lower-bound change. Built on Mission 006/007 pinned source packets, and did not assume their exclusions transfer to modified graphs.

## Constructive guard relocation

A donor imposing p != q uses a non-eight-colourable graph D whose every vertex sees p or q. If a guard g of D is seated on a private vertex x of a different donor, move all g-to-private-body edges to x, keeping the old frame intact. Require x to see p or q and to see the remaining guard. Verify that the full old induced donor maps injectively into the new graph and that probe coverage remains true. This preserves the original colour-forcing argument, while the two donor bodies now actually share x. It is NOT a physical alias identification and is NOT simply another internal bridge repair. Check an explicit ten-word separately.

On 36/203 this generated 960 distinct labelled graphs and 112 representatives after exact region-preserving graph-isomorphism checks. A reciprocal version seats a guard of each donor in the other donor's private body. This generated 576 distinct labelled graphs and 240 representatives (208 with 203 edges, 32 with 202 edges, because a reciprocal cross edge coincides). All 352 representatives have exact ten colours by the mapped donor argument and literal ten-words. No weak-edge or tested block-density screen rejected them. Best native restriction of the one-way family was 195/203 (row 66); reciprocal bounded sweep best 190/203 (row 220). These are not optimality claims.

## Exact compact exclusion

All 352 representatives are nevertheless NONBIPLANAR by the following finite necessary-condition test, with no search cap. See screen.cpp and replay.py. For n=36, complete each hypothetical planar sheet to a triangulation, using a combined 204-m added edge copies. The union is a multigraph with at most two copies per pair. Each added edge must have at least two distinct common neighbours in the augmented simple graph, since it belongs to a spherical triangulation. With at most two added edges an edge having no original common neighbour cannot acquire two. Enumerate all allowable unordered one- or two-fill multisets, including copies of existing edges on the other sheet. For every original vertex separator of size 2..5: if the augmented union remains disconnected after removing it, each completed sheet must have a cycle on the separator (Mission 005 lemma). Hence two simple cycles must be possible whose shared edges have two copies available. This is a relaxation, since it ignores actual sheet assignments; rejecting every fill proves nonbiplanarity. Test every deficient separator (those initially lacking two edge-disjoint cycles). For one-way representatives there are 54,940 initial options in total, and for reciprocal representatives 3,931,877. None survives. The earlier more specialized one-way screen first forced a crossing into the compact private shore and also independently gave zero survivors.

## Roomier positive construction: 70/405

Apply the same relocation to B's pinned repaired 70/405 (Mission 007 source.json), not the excluded compact graphs. 53 distinct actual 70/405 graphs, all with literal 10-words and the four original donor obstructions preserved. All use a private vertex of another donor as a real guard. Of these 53, 20 preserve both planar sheets of the original 76-label lift directly; coordinated transfers completed one additional lift (target 23). All 21 full-edge physical graphs are independently verified properly nine-colourable, so none is an actual witness. The literal record table preserves their full physical partitions, nine- and ten-words, together with the best folded restrictions.

All 126 direct single folds of the 21 full lifts fail on both fixed sheets. Bounded Boost Boyer–Myrvold transfer/ejection searches nevertheless obtain THREE 75-label, 404-edge restrictions, each a distinct exact-ten 70/405 target. Original physical numbering is retained with the folded alias inactive.

| target | real guard relocation | fold | sheets | missing physical edge | missing original edge |
|---|---|---|---|---|---|
| 9 | long donor 1, guard 3 → compact-private 10 | 37 → 7 | 204+200 | (21,28) | (21,28) |
| 16 | long donor 1, guard 3 → long-donor-3-private 59 | 37 → 7 | 204+200 | (21,28) | (21,28) |
| 23 | long donor 2, guard 8 → compact-private 15 | 56 → 7 | 203+201 | (40,47) | (38,45) |

Canonical native sorted compact edge JSON SHA-256 hashes respectively:
07e34f4aeb7dd38e5c8db1cc589b0df0b50d89cf774ca2d40b494cf08adb1b42
458946b915d8dfe44fc37b7172bdb51120871f62517f78dc9272bd73ffd38847
9a1aad629ba3b0a2ca7c6261d6c9956601885db5c0f3e55eca5025e8d05fd652

All three direct final insertions on either page fail; testing every possible single-edge removal from a Kuratowski witness after insertion also fails, so no simple one-edge ejection opens the first step of an alternating ejection chain. Longer bounded random transfer runs did not close the one-edge gap. This does NOT exclude the physical 75-label graphs or the native 70-label targets. Native geometry remains UNKNOWN. A preliminary native sweep on the 53 candidates reached 369/405; no claim of optimality.

## Replay

Run python replay.py with NetworkX; it regenerates all targets from the earlier literal packets, checks donor obstructions, exact-ten upper words, all 21 complete lifts, and the three 75/404 restrictions, and exports the compact family as screen-input.txt. Compile g++ -O3 -std=c++17 screen.cpp -o screen; run ./screen < screen-input.txt to reproduce the relaxed exhaustive exclusion (352 rows, zero surviving fill options each). Search receipts in receipts.json; the same transfer/ejection search.cpp from Mission 007 was used. A full native solution was not obtained. The initial cross-edge exchange scans timed out and prove nothing.

Positive construction rule: allow genuine guard stars to use private vertices of other donors. Do not return to one-way or reciprocal 36-label architecture without a further structural change. Target the three one-edge gaps in the roomier overlap family with multi-edge coordinated moves or different full 76-label rotations. The 75/404 controls are not comparable as literal graphs to the older 75/402 restrictions.
