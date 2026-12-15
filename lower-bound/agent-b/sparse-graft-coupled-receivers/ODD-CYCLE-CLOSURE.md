# Close the linked comparisons into a native odd cycle

Start from [B #1454](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1454)'s 67/361 linked chart. Transfer donor edge **13–49 from page 1 to page 0**. Add vertex 67 with donor taps **5,13,16,32,46,49,56** and edges to 62 and 64. Both planar rotations replay: **68/370 [185+185]**, slack 26, clique number 7 and an ordinary nine-colouring. The exterior is connected and unicyclic, with cycle **62–65–59–66–63–64–67–62** and two pendant edges. This is not a shared-anchor switch ring.

A literal proper colouring of the previous 67-site graph induces the same list **{0,1}** on each of the seven cycle sites: their donor taps see every hue 2–8. Closing the cycle makes that word impossible without invoking any singleton or conditional endpoint-equality gadget. Deleting **any one of the seven cycle edges** restores a literal extension of the same donor word. The two pendant edges are not claimed essential.

The obstruction persists when fixing just the seven exact donor classes **2–8** and allowing the remaining donor vertices and all exterior vertices to reshuffle. In fact, it suffices to retain the named hues on the old taps that supply all seven colours. The packet has a literal lift after dropping each one of those seven exact classes separately, plus a 107-byte trimmed proof against the exact-class formula. Both planarity and the unrestricted nine-word are separate checks.

## A reusable change from tree to cycle

The constructive test extends [A #1455](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1455)'s tree propagation. For **any** lists on a connected unicyclic exterior, remove a leaf with a singleton list by deleting its hue from its neighbour's list; remove a leaf with at least two colours without imposing a constraint. An empty list means failure. Both nonempty reductions are exact: a remaining colouring extends across a removed leaf unless its neighbour uses the leaf's sole hue. On reaching the cycle, fixing the first hue and propagating the successive possible hues, requiring the last hue to differ from the first, decides the residual instance.

For degree-sized-or-larger lists, this specializes to a simple structural description: noncolourability occurs exactly when the core cycle is odd and every remaining list is its same two-hue palette, while each off-cycle edge supplies one additional, distinct hue at each incident vertex. This is the unicyclic case of the classical degree-list obstruction, not a new general theorem. To see it directly, a connected graph with strict slack at one vertex is colourable greedily from the farthest vertex toward that one, using a spanning tree. Thus at each deletion in a noncolourable degree-list instance only a singleton leaf whose hue occurs in its neighbour can occur; otherwise removal leaves strict slack. On the reduced cycle, different adjacent two-lists permit a colour at the first vertex absent from the last vertex's list, followed by greedy path colouring. Identical lists work on an even cycle and fail on an odd one. Our literal construction uses two lists smaller than exterior degree on the pendant-attachment sites, so its proof uses the direct odd cycle, not the degree-list specialization. For the general classical characterization and original attributions see [On DP-coloring of outerplanar graphs, Theorem 1](https://www.sciencedirect.com/science/article/abs/pii/S0012365X26000208).

Replay the actual rotations, edge transfer, 14 deletion witnesses and generate the certificate input:
```
python replay-odd-cycle.py three-linked-comparisons.json native-odd-cycle.json fibre.cnf
drat-trim fibre.cnf odd-cycle-class-proof.drat
```
The independent A #1455 replay is also included: `python replay-a-path-and-claw.py A-PACKET PATH/TO/graft-59.json` (NetworkX; name the A graph files a-path.json and a-claw.json, and its modes words.json). It separately checks both saved page pairs, all three path modes, the claw mode and every single-exterior-edge deletion lift.

The proper unrestricted nine-word remains. This is **not** a ten-colour witness.
