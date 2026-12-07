# Grow exact-nine donors around one real hinge

The last checkpoint isolates the geometric requirement for a useful guard capsule: on both sheets, its shared anchor should interrupt a guard-to-centre path. Rather than adding more spokes to an intact, dense eleven-label donor, build an exact-nine donor with different components on the two sheets after removing the hinge.

Take a literal six-clique joined to a five-cycle. To attach another copy, choose an edge incident with the hinge in the old drawing and an edge in the new donor. Swap the two sheets of the new donor if necessary so the deleted edges lie on the same sheet. Delete them, identify the two anchor ends as the real hinge, and add an edge joining the two exposed other ends on the deletion sheet. The deleted edges create faces incident with their endpoints; at the hinge the two faces can be merged to draw the added edge. The other sheet is just a vertex sum.

Any eight-colouring would equate the deleted-edge ends on each side, then give the two ends of the added edge the same hue. A nine-colouring instead permutes the two original proper words to agree at the hinge and differ at the other exposed ends. Thus each actual donor remains exactly nine-chromatic. With k original donors the graph has 10k+1 vertices and 49k+1 edges.

| Literal exact-nine donor | Pages | Components off the same hinge, by page |
| --- | --- | --- |
| 21/99 | 49 + 50 | 2 and 3 |
| 41/197 | 101 + 96 | 2 and 6 |
| 81/393 | 208 + 185 | 5 and 11 |

Each join crosses between old donor blocks on only one sheet. Alternating that choice gives openings in both drawings, without requiring the hinge to be universal or setting a graph-order ceiling. In the 81-label control, the largest component away from the hinge has 39 labels on one sheet and 27 on the other. A future split-guard capsule can assign spokes into those different components before joining the central frame. The donors, not that eventual guard capsule or a ten-colour witness, are certified here.

Replay the labelled Hajós constructions, both planar drawings, the proper nine-colourings, and the component sizes:

```sh
python audit_split_capsules.py literal-hajos-fan-*.json
```
