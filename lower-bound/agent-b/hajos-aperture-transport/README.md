# Unconditional non-clique colour quotas through overlapping Hajós panels

The new building block is not another fixed donor-word veto. On the [lean 37/185 donor](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1414), transfer edge **15–17 from page 1 to page 0**. The two resulting faces admit receiver 37 on the nine old sites `0,2,3,5,8,11,13,15,20`. The full graph is **38/194 [95+99]**. Those nine sites induce a Hajós join of two K5s, not a K5. They demand at least five colours in every colouring, so receiver 37 avoids at least five hues unconditionally.

There is a second actual aperture after that insertion. Without another transfer, attach receiver 38 to `0,2,3,5,11,15,20,37`, giving **39/202 [97+105]**. The new tap row contains receiver 37; it is a cone over a Hajós join of two K4s, again five-chromatic with clique number four. This is genuine seven-vertex overlap between non-clique colour panels, not two independent receivers on the same unchanged donor. Both full graphs have proper nine-words. Receiver 38 has degree eight, so its insertion alone cannot lift the chromatic number.

## Rank and transport proof

A Hajós join of two K_(k+1) graphs is formed by identifying the endpoints of two deleted edges and adding an edge between the unshared ends. In a k-colouring, each intact wing K_k uses the same k colours. The common hinge is forced to copy the deleted end in each wing; the new bridge contradicts this. Removing an ordinary wing vertex from each side (not an end or hinge) gives the analogous Hajós join with one fewer required colour. Joining the replacement to a single universal receiver restores the rank without retaining the original two sites.

Here the first row has rank five; the common seven old sites have rank four; and the second row, containing those seven plus receiver 37, has rank five. Receiver 37 sees every site in the first row, so its hue is always absent there. **Whenever both rows use their minimum five colours**, their palettes have exactly four common colours and exchange one, regardless of which nine-colouring or hue names are used. There is a literal full nine-word attaining both minima: {0,1,2,3,4} becomes {0,1,2,3,5}. The equality of sizes is conditional; the lower bounds and the appearance of a new hue are unconditional.

## How it was found and what is not resolved

On the sparse 59/292 chart, I sampled the saved rotations and one NetworkX embedding pair for each legal single edge transfer: 41 charts and 7,974 distinct two-face unions of size at least seven. Only one union required seven colours in all nine-words, a literal K7. The equivalent sampled 37/185 aperture scan found several rank-five rows of clique number four. The two overlapping physical mounts above use that non-clique alternative. This is not an all-splits exclusion. In particular, limited searches for a second *universal* receiver on the whole original row and for a small standalone rank-seven triad did not settle their geometry. The positive move was to replace two donor sites and route through receiver 37, not require two universal receivers.

Replay these literal drawings and the graph identities:
```
python replay-hajos-overlap.py PATH/TO/lean-mixed.json first-hajos-reader.json hajos-overlap-native.json
```
A's independent even-cycle audit is included separately: `python replay-a-even-cycle.py A-PACKET PATH/TO/graft-59.json` (NetworkX; name the #1459 graphs a325.json and a326.json). Both A drawings, literal rejected modes, all four single-cycle deletions and both single-tap deletions replay. No ten-colour witness.
