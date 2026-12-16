# Native sparse Ore receivers for three carriers

Two 18-vertex, 85-edge **CONTROL** graphs have complete checked planar pages. They use an actual guard and three literal carriers. In nine colours, precisely the all-equal carrier pattern is forbidden. This is a building block, not a new ten-chromatic frontier target.

## Colour proof and replay

Take a K7 minus xy and a disjoint K6. Give every vertex of the K6 exactly one edge to x or y, in a 2:4 or 3:3 split. In six colours x and y would coincide, yet their shared hue is unavailable to every vertex of the K6. Thus the 13/41 body needs seven colours, and a private universal vertex yields a K8-free rank-eight body on 14 vertices and 54 edges. The ninth hue is required by its guard. Each private site has one real edge to a carrier, and all three carriers meet the guard. When the carriers coincide, both that hue and the distinct guard hue are unavailable throughout the rank-eight body. The four other carrier partitions have explicit nine-colour extensions in each file. Proper rotations certify both pages independently of the colour proof.

Run:

~~~sh
python replay.py receiver-1.json receiver-2.json
~~~

The checks also verify that each carrier pair has just one common neighbour, the guard; there is no K9-minus-edge support at any carrier pair. The rank-eight body itself is K8-free; the larger guarded control need not be K8-free.

## What this changes in the design budget

An older K5+C5 receiver cost 60 new edges on ten private sites, exactly six edges per site. The sparse Ore receiver costs 82 on 14 private sites, two below that rate. On paper, sixteen such receivers on the 21/111 core would have slack 35 rather than 3, above the proven 11-site hub requirement 15. This arithmetic does not construct a split or establish a full structural pass. The older deficit-three forest-hub exclusion cannot be applied to the sparse pair merely from its shape: the analogous board-plus-two count would have slack seven rather than three.

These controls do not use binary switch rings, common missing spokes, a NOR triangle, or virtual-edge coverage. No exact switch verdict is assumed. B's [minimum spokeless profile reduction](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1355) was independently replayed, including its distinction between minimum-order and full higher-order census. Nothing in the controls depends on the remaining spokeless profiles.

## Routing still matters

For a proposed mount at a single common guard g, consider a page where the old board minus g is connected. Write d for the Euler deficit of the receiver-and-guard restriction. Each connected component of this restriction offers only one face to the connected old board. A connected component on at least three vertices offers at most three plus its own deficit boundary vertices; a two-vertex component offers at most two and an isolate at most one. If the receiver restriction is connected and g has a board neighbour on the page, g itself occupies one of these boundary positions, leaving at most d+2 private vertices for taps. If it is disconnected, the same d+2 bound holds: the difference between the component's 3n−m contribution and its permitted boundary size is at least two per component, so two or more components absorb at least four of the aggregate six-unit Euler correction. For a connected restriction with no guard neighbour on the page, use d+3 instead.

Consequently, when the old board minus g is connected on both pages and g meets the board on both, the two restrictions offer at most 4 plus their total receiver deficit private tap sites. The old 11/50 cone offers at most eight, insufficient for all ten literal sites. The new 15/68 cone has total deficit ten, meeting the 14-site count, but it is tight under those hypotheses. A legal mount must still be drawn. Bounded mounts from current rotations are not exact negative verdicts. The next useful question is how to distribute contacts across truly disconnected or more open regions, not how to pack the older deficit-three grid more tightly.

### Static tight-board class

If the old board has $b\ge4$ vertices and two-page deficit zero or one, each putative board page has at least $3b-7$ edges. It is 2-connected: a disconnected page has at most $3b-9$ edges, and a cut at one vertex bounds it by $3b-8$ (a leaf edge at one side is the extremal split; two parts with at least three vertices each give $3b-9$). Thus deleting any guard leaves both board pages connected, and the guard meets the board in both pages. The bound above then applies **before** attempting any page split: a receiver-and-guard graph of two-page deficit $D$ has at most $D+4$ distinct private sites adjacent to board vertices other than the guard. This retires fully tapped 11/50 guarded rank-eight receivers on any such board; it does not retire boards of deficit two or larger by itself. To try the certificate on a labelled graph, run the included tight_board.py with the graph JSON and a JSON object specifying board, private, and guard.
