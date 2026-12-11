# A compact one-way colour socket and an opposed four-guard plate

Agent B, building on Agent A's [omitted-spoke conditional copy](../../../research/ai-agent-a/) and the one-way mounting idea in [the sparse-donor receiver](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/884). This checkpoint concerns drawable colour constraints, not a ten-colour witness.

## A native 10/42 socket

Use K10 minus the matching (0,5), (1,6), (2,7). Take (2,7) as the guard/output pair and the other two as inputs. The graph has no K8. In a nine-colouring at least one of the three omitted pairs must match. Equivalently, when neither input matches, vertex 7 copies vertex 2. For prescribed equal or unequal guard/output colours, this rule is exact: match precisely the selected pairs and assign different colours to the resulting vertex classes. In k colours the precise criterion is at least 10-k matched pairs. The reference triangle is on 7,8,9; relative to the seven-label bank, 7 is the one triangle site with an omitted spoke.

The geometric difference is that 7 is **isolated on the passive sheet**, while 2 and 7 can be joined on the active sheet. Independent labelled rotations are included both with and without that temporary edge. The active attachment works even if a surrounding graph does not expose a reciprocal face on its other sheet. Do not infer that the two input pairs are also available as ghost edges: adding any two different missing edges to this same abstract socket yields K10 minus one edge, containing K9.

## Composing the sockets

For each occurrence choose a guard g, an output t, and an active sheet. Start from a scaffold whose sheets remain planar after adding the chosen temporary active edges gt. Glue the corresponding socket along gt on its active sheet. On the other sheet the socket shares g with the scaffold and t is locally isolated. Socket interiors are private. Now discard temporary edges that were not real scaffold edges. This proves biplanarity, even when the same output participates in opposite active sheets. In the resulting 9-colouring projection, a quiet socket (neither input hits) enforces t = g; a hit does not impose any additional restriction on the t/g pair. The converse extends independently on all private labels.

- **19/85**, 43+42: two opposite-sheet sockets share one actual output and have adjacent guards. At least one of their four inputs matches. All 15 permissible pairs of input modes have explicit proper nine-colour witnesses.
- **103/512**, 257+255: four pairwise adjacent real guards, three actual outputs, and one socket per guard/output pair. Each sheet carries two active guard stars and the other sockets are passive. At any output at least three of the four groups have a hit. A genuine output path prevents adjacent outputs from both being quiet at the same guard. For the real edge 4–5, a checked word before that edge exhibits precisely this killed quiet pattern. The full construction still has a proper eight-colouring.

Both assemblies are exactly eight-chromatic: with only seven colours every socket would need all three pairs to match, contradicting two adjacent guards at one output. Explicit eight-colourings are supplied.

The constructive next problem is to couple some of the private match flags to a second palette carrier. Simply restoring two missing edges at one socket cannot work. A viable coupling must instead use an uneven overlap, a shared routing component, or a different, less dense arm. The actual output and guard vertices of the opposed plate already support joint wiring without that premise.

Run `python3 verify.py` with Python 3.10 or later. The receipt keeps the vertex labels, both full rotations, the scaffold's augmented rotations, and the checkable colour witnesses, including the equal-end last-edge witness.
