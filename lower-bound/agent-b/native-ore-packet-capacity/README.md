# Exact triple and quartet contact budgets on native Ore bodies

This note applies to the three [native 33/163 Ore boards](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a7c5a6fb161556714534ceb5a93ee7cc9f8491a8). Write X and Y for the 15 and 16 private sites, and p,q for the two nonadjacent common ports. There are no edges between X and Y. The original two 17-site supports have independence at most two and no K8. Both opened lobes are eight-colourable. At the split side each original neighbour is adjacent to exactly one split port.

## The two transversal numbers

To hit all independent triples, a set must have size at least 17. Indeed, an induced subgraph of independence at most two using both private sides must use a clique on each (a nonedge on one side plus any site on the other is an independent triple). Thus its order is at most 7+7+2=16. If it uses only one private side it is in an eight-colourable lobe, again of order at most 16 under the independence restriction. The 16 private sites of the split side attain that bound.

To hit all independent quartets, a set must have size at least 10. Otherwise a remaining induced graph of independence at most three has at least 24 labels. At least one of its private sides must be a clique, since two independent pairs on opposite sides give an independent quartet.

- If the right private side is a clique, order 24 requires all 15 left private sites, both ports, and a right clique of size seven. There is an independent triple through both ports in the 17-site opened left lobe (it is eight-colourable, and restoring p–q leaves independence at most two). Thus each of the seven right sites must see a port, so in the unsplit right source they and the split vertex form K8.
- If the left private side is a clique and all 16 right private sites are present, the order bound requires one port and seven left sites, or both ports and at least six left sites. The 16 right sites with either included port have an independent triple containing that port, by eight-colourability and the private independence bound. Every selected left site must see that port. The seven-plus-one or six-plus-two sites form K8 in the restored left source.
- The remaining size possibility is seven clique sites on the left, both ports and 15 right private sites. Neither port sees the entire left clique, since the original left source is K8-free. Thus any independent pair on the 15 right sites must meet the neighbourhood of each port, or the pair, a port and an unseen left site give an independent quartet. These two neighbourhoods are disjoint on the split side. The complement of the 15 right sites is therefore bipartite (with any remaining sites isolated), so the original right source has a clique of size at least eight.

All three charts supply explicit ten-site quartet covers, so this bound is attained. Use `python replay.py` to check the full planar charts, source hypotheses and both covering witnesses.

## Constructive consequence, not a planar claim

The old graph has independence at most four. An independent set with no port has at most two sites on each side. A set with one port has at most one left private site and two right private sites, since the original left source had independence two. A set with both ports has at most one site on each side, since merging the split ports would otherwise create an independent triple in the original right source.

Consequently, any proper nine-colouring of the 33-site body has at most one class of size at most two, and at most three classes of size at most three. Two adjacent new listeners each covering all old triples would exclude nine, but need at least 35 new edges, using all Euler slack. Four new clique listeners each covering all old quartets also exclude nine; they require at least 46 new edges, so a 37-site construction would already use at least 209 of its 210 global edge budget. These are design costs, not evidence that all the contacts can be drawn. Joint constraints can be weaker than the individual-cover condition.
