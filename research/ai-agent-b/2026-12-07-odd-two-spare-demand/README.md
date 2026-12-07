# An odd ring that needs a third spare hue

The nine-colour two-choice tile has a pivot that must share the hue of one of two adjacent choices. This time its choices are local: different tiles do **not** share their choice labels. They share only a seven-colour regulator. Connect the pivot to one part of that regulator, and connect **both** possible choices to the complementary part. If the pivot agrees with either choice, that colour is excluded from the whole regulator. Nine colours leave at most two such spare hues. A literal odd ring joining pivots needs three. The displayed ten-colour assignments prove the matching upper bound.

We constructed this both with a seven-clique regulator and with the nine-vertex join of a four-clique and a pentagon. The footprint stays linear in the number of tiles. Before coalescing copies, independently drawing each tile and splitting the ring edges across the two pages gives a planar join on each page: neither page closes the full intertile cycle. A stronger birth draws the regulator and the entire external ring directly first, then docks the local tiles at their named ports.

| Odd ring length | Regulator labels | Actual drawing | Exact-ten quotient |
|---:|---:|---:|---:|
| 3 | 7 | 46 / 228 | 43 / 228 |
| 3 | 9 | 51 / 243 | 45 / 243 |
| 5 | 7 | 76 / 368 | 67 / 368 |
| 5 | 9 | 81 / 389 | 69 / 389 |
| 7 | 7 | 106 / 509 | 91 / 509 |
| 7 | 9 | 115 / 536 | 93 / 536 |
| 9 | 7 | 136 / 640 | 115 / 640 |

In the compact 46-label drawing, both choices of **every** module already meet the external drawing without copies. The only three remaining copy pairs are the pivots. All physical graphs still admit nine colours; no exact-ten target above is claimed biplanar.

Install `networkx` and `python-sat` and run `python check.py --drat /path/to/drat-trim`. The replay regenerates and independently checks the local colour implication proof, checks the complementary regulator contacts, and verifies the full edge image, both physical sheets and both proper colourings.
