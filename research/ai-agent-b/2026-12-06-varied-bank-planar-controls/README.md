# Weighted-bank planar controls on 27, 29 and 33 vertices

The random constructor starts with actual quadrangulations,
uses legal hexagon flips, and fills quadrilateral faces with
legal diagonals. The following are labelled positive controls
for the geometry, not evidence of ten-colourability.

| Order | Banks | Original cross edges | Retained cross edges in the cross control | Dense fill edges |
| ---: | --- | ---: | ---: | ---: |
| 27 | 3,4,4,4,4,4,4 | 104 | 100 (sharp) | 146 |
| 29 | 4,5,3,4,4,4,5 | 119 | 108 (sharp) | 159 |
| 33 | 3,4,4,3,5,3,4,4,3 | 119 | 118 | 176 |

The 27- and 29-label cross controls attain the triangle-free
cap 4n−8, and show that the corresponding cross-removal
of density threshold need not leave another geometric gap.
The 33-label cross control misses one original cross edge.
Its separately drawn dense fill keeps 117 original cross
edges and 45 of 46 within-bank edges.

The 33-vertex dense fill has **exact chromatic number eight**:
a proper eight-colouring and a separately replayed refutation
of seven-colourability are included as independently checkable
data. The two other dense fills have proper eight-colourings;
no exact lower bound is claimed for them.

All page drawings are reconstructed from actual oriented
face lists and assignments of inserted edges to distinct face
slots. Re-run using:

```sh
python3 verify.py cross-*.json fill-*.json
python3 verify_exact_palette.py fill-344353443.json --k 8 --out ./proof --drat /path/to/drat-trim
```

The second check uses python-sat and an external DRAT checker.
These independent checks concern the displayed labelled graphs,
not exhaustive coverage of their neighbourhoods.
