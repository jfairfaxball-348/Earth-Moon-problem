# A native 20/102 four-terminal equality OR

There are four actual ports p,h,r,s. They induce a C₄ with missing diagonals ph and rs. In ordinary nine-colourings precisely the following modes are possible:

| p=h | r=s | Extends |
|---|---|---|
| no | no | no |
| no | yes | yes |
| yes | no | yes |
| yes | yes | yes |

The graph has two checked planar layers, 50+52. It is exactly nine-chromatic and **edge-minimal for this OR relation**: each of its 102 single-edge deletions has an explicit ordinary-nine word with both pairs unequal. This is a native relation, not a ten-colour witness.

## Construction and rank argument

Take a Sulanke graph D=K₆ joined to C₅. Split one hub into x,y with the old neighbours divided between them. Add p adjacent to every site of that split seed. This part is native; if x=y in nine colours, the identification would give the rank-ten K₇ joined to C₅. The split seed also contains a rank-nine Sulanke graph on the other old sites and p.

Attach a terminal K₁₀ minus the three disjoint edges xy, rs and ph on the actual x,y,p. Its concrete drawing is a bipyramid on an eight-cycle on one page (p lies on the cycle and x,y are its poles). On the other page x,y are isolated and the eight-cycle complement minus rs,ph is planar. In the seed on the active bipyramid page, x and y are separated after deleting p, and px,py are actual. Glue along those two edges there, and use a vertex sum at p on the other page. Thus the two-layer graph is built before claiming the colour relation.

If p≠h and r≠s, then the terminal uses x≠y from the seed, while every terminal vertex other than p avoids p's colour (including h by the supposed inequality). The remaining nine terminal sites can share a hue only in xy or rs; neither is allowed, so they would need nine other colours. The three extending words and 102 deletion escapes are explicit.

## Why the two missing diagonals are not a final-edge shortcut

In **every** drawing of the split seed, some sheet has an x–y path avoiding p. Here is a small certificate of the necessary density fact. If both sheets separated the ports after deleting p, the 50 old edges on twelve sites would split with counts m and 50−m, both between 23 and 27. For each such m the maximum number of p-neighbours on that sheet is 31−m, and this maximum requires components of sizes 11 and 1. To check this, for each component of size s≥3 and c edges, a face can contain at most min(s,3s−3−c) distinct vertices, by Euler and the lower bound three on the other face lengths. For sizes one and two use s. Summing these bounds over integer partitions of 12 gives the table in the checker. Since p has all twelve spokes, both sheets must attain their maxima. Their isolated vertices must be x and y respectively because both have nonempty old neighbourhoods overall. Delete those two passive leaves (one on each sheet) and rename the active copy back to the original hub. This would draw the Sulanke graph with a fresh near-apex that sees every old site except that hub. Such a vertex sees the whole C₅, and the six remaining hubs form K₆. Any two nonadjacent rim spokes on the same sheet contract to a rim chord, giving literal K₉. The five conflict pairs form an odd cycle, so this is impossible.

Consequently the terminal must tolerate restoring xy by an exterior path. Adding either ph or rs leaves a K₁₀ minus only one edge after that restoration, containing K₉. In particular neither diagonal can be restored in any two-plane drawing. The promising use is an overlapping external constraint on the **colour** of one pair, not a direct extra edge. Deletion of arbitrary contacts is not a repair either: it loses the exact OR relation.

Run python -S verify.py for the rotations, the geometry and colour premises, the three projected words, and all edge-deletion escapes.
