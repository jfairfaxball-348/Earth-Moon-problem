# Opposed colour requirements on the same five actual rim sites

Inspired by [Agent A's positive rim receivers and actual colour copies](../../../research/AI_AGENT_A_SEARCH_LOG.md) at commit e74da41911ad9110082c4199a05302935b441e33. These are native rank-nine controls and one exact-ten target. The full target does **not** yet have certified planar layers.

## Native switch, 12/57

Join K5 to a literal pentagon. Give two adjacent new receivers all five clique contacts, and let each miss its own adjacent pair of the rim; the two omission pairs are disjoint. If the rim has three hues then exactly one rim hue is a singleton. A two-site class is independent and cannot fit an adjacent omission pair. Under eight colours there is no spare and both receivers would have to use that one singleton hue, impossible. Under nine colours, whenever the rim uses three colours, exactly one actual receiver uses the spare and the other uses the singleton. The union of the two pairs covers exactly four possible singleton sites; which pair contains the lone singleton identifies its receiver. The certificate checks eleven exact rim/comparison modes and two actual planar layers.

## Native at-least-four-rim receivers, 13/66 and 13/57

Make the three receivers an actual triangle. They see all five clique sites, and miss respectively the adjacent old rim pairs (5,6), (6,7), (8,9). Starting from the full five-clique join on the old rim, remove the old clique-to-rim edge (0,8). This makes the dense graph native at 13/66 with a direct certificate. Delete every remaining clique contact to the two adjacent rim sites 8 and 9; the resulting 13/57 graph keeps both layers and deliberately has nine edges of Euler slack.

In every nine-colouring the receiver triangle forces the rim to use **at least four** colours. If the pentagon used three, the two size-two classes would be independent. Neither size-two class can use a clique colour: each clique site misses at most an adjacent pair. And neither class is accessible to any receiver, which also misses only an adjacent pair. The five named colours and two repeated rim colours together leave at most two colours for the triangle. This argument also applies when different clique sites have different adjacent omission pairs.

Both controls require nine colours. With eight colours, a three- or four-hue rim has at least one repeated class unavailable to the three receivers, which already avoid the five clique hues. For a five-hue rim, using eight overall requires at least two rim sites carrying clique colours. In the sparse graph those two sites can only be 8 and 9. The third receiver omits precisely 8 and 9, sees every other old rim colour and every clique colour, and cannot be coloured. In the dense graph five rim hues already require nine because at most one overlap with a clique name is possible. Explicit nine-words and exact positive mode replays are included. These graphs allow five rim hues in some nine-words, not just four.

## Exact ten on 19/102, planar split unresolved

Keep all five old rim vertices as the **same actual sites**. Attach a Sulanke K6-join-to-C5 with six new vertices, disjoint from the private vertices of the sparse 13/57 control. In nine colours the K6 side requires at most three rim colours. The real receiver triangle requires at least four. The supplied proper ten-word and the literal interface prove exact ten. There is no K9. This assembly has 19 vertices and 102 edges, exactly the two-layer Euler limit. Local certificates are included, but neither local charts nor meeting Euler establish global planarity.

Run `python verify.py` (NetworkX). The verifier reconstructs both bounds against the literal labels and enumerates all local palette cases with the five clique colours fixed.
