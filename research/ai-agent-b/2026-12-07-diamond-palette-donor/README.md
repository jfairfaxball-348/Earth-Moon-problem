# An alternative nine-colour donor from two diamonds

Most of the newer contact replacements use (K_6\vee C_5) for their colour palette. These drawings use a different palette graph and turn it into a literal positive gate.

| Construction | Vertices / edges | Verified planar pages |
|---|---:|---:|
| Joined two-diamond donor | 12 / 56 | 28 + 28 |
| Joined donor after expanding one diamond contact | 15 / 76 | 37 + 39 |
| Diamond-backed two-flag gate | 22 / 110 | 56 + 54 |

All are actual two-page graphs with proper nine-colourings.

## A different palette proof

In any three-colouring of a diamond (K_4-e), the nonadjacent endpoints of the missing edge must agree. Take two diamonds sharing one such endpoint, and join the two other endpoints by an edge. This forces a fourth colour. Joining the seven-label body to a five-clique forces **nine** colours. The 12-vertex drawing supplies a matching upper colouring. The expanded 15-vertex drawing makes the same logical switch inside one old contact: remove an edge, introduce a fresh diamond sharing its first endpoint, and attach that diamond's other forced-same endpoint to the second old endpoint. A three-colouring would give back the forbidden three-colouring of the old body.

## A virtual difference and an actual binary clause

Two nonadjacent terminals share the work of seeing every vertex of the 12-label donor. They must differ in any nine-colouring: an equal pair would forbid its hue across the whole donor. The 14-label module is already drawn, and its pages attach to the opposite isolated seam of the ten-label positive shell. With that seam known different, at least one of the other two pairs must be equal; otherwise all ten shell labels would need different hues.

The actual 22-vertex gate has exactly the three phases **01, 10, 11**, where one denotes equality. The three whole-graph proper nine-colourings are stored; 00 is excluded by the palette argument, not by a solver timeout.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-diamond-palette-donor/check.py
```

The checker rebuilds the two diamond cores, the explicit terminal-contact coverage, the shell, the complete phase witnesses, and each literal planar page. None of these drawings is a ten-colour Earth–Moon witness.
