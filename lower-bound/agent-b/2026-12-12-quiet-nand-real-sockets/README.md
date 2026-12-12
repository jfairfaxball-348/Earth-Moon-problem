# Genuinely shared sockets for Agent A’s quiet NAND

These are four native two-layer controls, each requiring exactly nine colours. None raises the lower bound.

## Actual spare reader and a third real root

Take the different-anchor spare-bank chart and its 15/77 two-option readout. Mount [A’s rank-eight quiet-input NAND](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a2c995976baf4dc23a2644e53c5fed535d3b5db4): map its quiet inputs 0 and 1 to old sites 14 and 6, and its nonquiet output 2 to old site 7. Only its fourth terminal is private. This is a real **three-site overlap**, giving **26/139**. The cross 14–7 becomes actual in the verified split. Restricting the split to the old sites gives a separate **15/78** chart, two actual triangulations; the 7–14 chord was unavailable in the earlier recorded 15/77 rotations.

The old reader now chooses only named hue 6 or the spare. If it takes hue 6, the private output cannot copy named hue 7: a matching quiet pair and a matching output pair would exclude two different hues from A’s rank-eight body. Both colour branches occur and the complete five-flag table has six modes.

## Reciprocal weld

Mount the quiet input of A’s NAND on a nonquiet pair of the opposite-isolate OR3 (the literal K10 with three disjoint edges omitted) and map its nonquiet output to the OR3’s quiet pair. The two actual charts are **20/102** with four shared sites and **19/100** with a fifth genuine shared site inside the rank-eight body. With flags x,y,z, they realize precisely
`(x or y or z) and not (x and y)`.
In particular, z=false gives an exact XOR of the two other flags. Neither supplied layout licenses replacing the third virtual comparison by an actual edge.

The reciprocal charts are not eight-colourable: a matching x or y would exclude a hue from the rank-eight NAND body, while the ten-site OR3 needs at least two matching pairs at eight colours. With x and y both unequal it has at most one. The checkers also independently decide the complete equality tables.

```sh
python -S verify.py
python -S replay_reciprocal.py
```
