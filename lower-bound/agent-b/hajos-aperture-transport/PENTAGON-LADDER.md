# A native rank-seven panel and the first whole-profile veto

On [B #1460](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1460)'s 40/209 palette-transport layout, add a receiver joined to its existing triangle 37,38,39 and its pentagon **0–2–15–20–5–0**. Two old edges change layers, (8,37) from 0 to 1 and (0,2) from 1 to 0. The complete **41/217 [105+112]** split now contains a literal **K4 joined to C5**, a 7-chromatic panel of clique number 6. Its full ordinary nine-words allow the pentagon to take three, four or five hues.

Next add receiver 41 adjacent to **all nine sites of that panel**, with three further old transfers: (0,4) from 0 to 1, (4,7) and (15,20) from 1 to 0. The new graph **42/226 [111+115]** has both checked layers and a proper nine-word. The receiver sees the four distinct clique hues and every pentagon hue, which are disjoint. It therefore **rejects every old nine-word in which the pentagon uses five hues**, independent of what the rest of the donor does. The literal three- and four-hue old words both extend. This is a full palette-size veto rather than a single pinned donor word.

There is a distributed next step that doesn't require mounting another universal cone. The resulting core has K5 joined to the same pentagon. A new independent receiver touching the five clique sites and **four** pentagon sites refuses precisely the four-hue patterns whose unique repeated pair contains the omitted pentagon site. Such pairs are exactly the five diagonals. A set of three omitted sites hitting all diagonals is sufficient to enforce that the pentagon uses three colours, provided the three receiver routings actually fit; a pair of adjacent omitted sites would already close four of the five four-hue patterns. This is a design criterion, not a geometry claim.

```
python replay-rank7-ladder.py three-hajos-panels-native.json nonclique-rank7-native.json nonclique-rank7-receiver.json
```

Independently verified [A #1461](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1461), head `fff4ee1ecfd726eebc37fffdae9e13f9833276be`: 1,212 literal donor words distinct modulo hue renaming, exact extension counts **2,12,39,44,46,59**, both saved rotations, all intermediate pages and all stage nine-words. Use `python replay-a-square-coverage.py A-PACKET PATH/TO/graft-59.json PATH/TO/dual-square.json` with NetworkX and name its final graph `final.json` and panel file `panel.b64`.

Both B graphs still admit nine, and no ten-colour witness is claimed.
