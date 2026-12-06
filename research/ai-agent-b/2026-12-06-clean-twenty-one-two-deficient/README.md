# Two deficient vertices cannot support a clean 21-edge tail

Fix a K₇ in an eight-vertex-critical 15-label factor H
and let J be the induced tail on the eight other labels.
This continues the
[20-edge two-deficient argument](../2026-12-06-clean-twenty-edge-two-deficient/README.md).
If J has 21 edges, the four possible two-deficient
profiles are listed below, since the total deficiency
equals e(H)+e(J)−77 and 58≤e(H)≤60.

| Factor edges | Deficiencies | Labelled critical factors | Representatives | Clean covers | Literal K₉ | Proper nine-colouring |
|---:|---|---:|---:|---:|---:|---:|
| 58 | (1,1) | 0 | 0 | 0 | 0 | 0 |
| 59 | (1,2) | 0 | 0 | 0 | 0 | 0 |
| 60 | (1,3) | 646 | 11 | 884 | 743 | 141 |
| 60 | (2,2) | 546 | 9 | 717 | 591 | 126 |

The two deficient labels can be removed and a uniquely
blocking colour pair chosen for each remaining component.
This gives a six-label Gallai forest and a complete
generation of its recovering palettes, as in the
[19-edge replay](../2026-12-06-clean-nineteen-edge-tail/README.md).
The catalogue used here includes all six-label forests
with at least six edges; at 21 edges the residual forest
actually has at least eight. The independent verifier
reconstructs the list assignments and checks each
vertex deletion directly. Exact isomorphism maps and
nine-colourings certify the clean scopes that survive
the literal K₉ filter.

Together with the earlier one-deficient and degree-list
results, this rules out all 58-edge factors at this tail
edge count. Cases with three or more deficient labels
at 59 or 60 factor edges are not claimed here.

Run `python3 verify.py --out replay.json` for the
standard-library replay.
