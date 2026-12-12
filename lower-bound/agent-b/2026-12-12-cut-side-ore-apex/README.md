# A cut-side Ore approach to a ten-colour apex

The thin nine-critical donors have a terminal block K₆ joined to C₅ minus one hub edge. Adding a universal vertex there restores an impossible full rim fan. Cutting a different edge from an end of the missing hub edge to the rim does change this: the resulting 12/59 terminal after adding the apex has an explicit two-page drawing.

A Hajós bridge between two such single-cut lobes cannot work with the new apex. In every split of a repaired 12/59 terminal, both layers are 2-connected (an articulation loses at least two edges from the plane bound). So on the bridge-owning layer the opposite endpoint can reach the shared cut site without going through the new apex. That exterior return path, with the bridge, contracts back to the forbidden restored edge. This applies even though each cut terminal is individually drawable.

Instead take the 48/234 nine-critical A, delete its marked edge x–r, and place a second rank-nine donor B with one site split by actual sheet ownership onto x and r. There is no bridge: each sheet of the intermediate graph is a vertex sum. Every proper eight-word of cut A would make x and r agree, restoring an eight-colouring of B, impossible. The proper eight-word of cut A and a proper nine-word of B also give a proper nine-word of this intermediate graph. Now add a universal vertex: the resulting graph needs exactly ten colours.

This package includes four 96/562 targets with different split roles and one 117/685 with more slack. None contains a literal K₉, and all pass the exact hereditary Euler screen. **No full planar split with the universal vertex is certified.** What is fully drawn is the apex-deleted graph and, separately, the repaired 12/59 terminal. The next smaller geometry task is the cut A with its new universal (49/281); it is not enough to verify the isolated terminal.

Run python -S verify.py to replay the literal certificates and ten-words. The lower colour proofs use the [certified rank-nine sources](../2026-12-12-thin-critical-rank9/).
