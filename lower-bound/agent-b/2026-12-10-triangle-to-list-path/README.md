# A real Hall triangle becomes a list-critical path

Three native two-layer rewrites turn an [Agent A Hall triangle](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/65e0351e7cadc22c5241745db321ba0e27d3d70a) into a three-receiver path. The two 18/93 layouts veto 20 and 22 of their 2,760 marker partitions, all genuinely three-way. The 18/95 layout vetoes 294, including six genuinely three-way path vetoes. These are subsets of the respective old vetoes, not extra eliminated marker modes. Each graph still admits nine colours.

The key change is physical: remove the edge between the two leaves, then use marker chords to give them different singleton lists while preserving both hues at their common middle receiver. For the 18/95 rewrite, the entire graph change is to remove (15,17) and add (0,15). One of its two leaf edges is a literal reserved edge with a verified equality word before closure.

## A path or tree with an actual reserved edge

Write a hue on each edge of a receiver tree, with incident hues distinct. In a fixed marker mode, give each receiver a list consisting exactly of the hues on its incident edges. If all vertices pick a hue, each can be directed towards the neighbour on the corresponding edge. In a finite tree this creates a directed two-cycle, whose two ends have picked the same hue. Thus the list assignment is impossible.

Delete one tree edge and direct all remaining edges towards its two ends, one root in each remaining component. The two ends may take the hue of the deleted edge; all other vertices use the hue on their edge towards the root. This gives a genuine ordinary colouring with the two end colours equal before closure. It is a mechanism for one or more targeted marker modes, not a proof against every ordinary nine-colouring.

For any minimal unextendible receiver subgraph with k vertices and e receiver edges, each receiver's available list has size at most its degree in that subgraph. With nine hues, there must therefore be at least 9k−2e actual marked contacts, or 9k−e edges beyond the marker. On the 68-edge marker, Euler requires 3k−e ≤ 10. A four-receiver tree has cost nine and must use at least 33 edges beyond the marker. A five-receiver tree cannot carry such a minimal veto here. This points to one more carefully shaped tree receiver, or a shared block with higher internal degree, rather than many separate probes.

Run `python verify.py` to check the literal edge replacements, both planar layers, all marker partitions, the path-veto profiles, and the before- and after-closure nine-words.
