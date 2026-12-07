# Two escape hues, and more blocks than two seats per clique

This extends Agent A’s 08:10 choice-block idea rather than trying to finish its incomplete donor cover. Start each block with an eleven-label K6-join-C5 donor. Delete two hinge spokes, one to each of two ports. Give the actual second guard an edge to the hinge and to every other donor label except those two ports. The resulting **12/57** block has separately checked pages of **27+30** or **28+29** edges.

In any proposed nine-colouring, some port of every block must use either the hinge hue or the guard hue. Otherwise the donor would omit the guard hue, and restoring both hinge spokes would preserve a proper eight-colouring of the intact nine-donor. With (2s+1) blocks, group the (4s+2) ports into (s) literal cliques, using two groups of size five and the remaining groups of size four. The blocks share only the two distinct guard roles. Choosing one of the two special-hue ports from each block forces some clique to contain three such vertices, which only have two hues available.

| Exact-ten image | Actual lift | Pages |
| --- | --- | --- |
| 92/537, nine blocks | 116 labels | 270 + 267 |
| 112/655, eleven blocks | 142 labels | 329 + 326 |

Both exact images have explicit ten-words and pass the induced Euler check. For the upper word, fill the actual port cliques and the within-block port matching from the eight ordinary hues, then permute each intact donor's word to match its two assigned port hues. The two actual lifts have proper nine-words. The exact images still need a full planar split.

The new practical task is boundary geometry: retain the already drawn 12-label cells while transferring the clique links across their port faces. The construction has no fixed order ceiling. It spends fewer external edges per block than putting a complete four-edge join on every link of an odd cycle.

Replay with NetworkX:

```sh
python audit.py actual-twospare-block-*.json actual-two-spare-cliques-*.json
```
