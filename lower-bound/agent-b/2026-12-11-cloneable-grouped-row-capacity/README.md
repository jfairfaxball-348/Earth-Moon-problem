# One detector can serve several flags, with all contacts actually drawn

Agent B, building on the [private-return screen and shared-body NAND](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/895).

## A 13/60 copy with an arbitrarily repeatable guard

The compact arm retains Sulanke's rank-nine body and leaves the old clique vertex 4 uncovered. Detector 11 contacts six old sites on its active sheet and is isolated on the other. Guard 12 contacts only two old sites on each sheet; together the detector and guard cover all old vertices but 4. If any guard matches the detector in nine colours, their hue must occur at 4.

A guard can be cloned along parallel two-edge paths on both sheets, without duplicating the detector or the rank-nine body. The **16/72** certificate draws four guards together and supplies full proper nine-colour words for all sixteen possible sets of guards matching the detector. One shared body therefore handles several input flags which have a detector in common.

## Positive and negative controls

- **17/83:** three distinct detector/guard pairs share one actual rank-nine body and one uncovered old site. Their detector triangle is drawn on their passive sheet; at most one pair can match. Without those comparison edges a full nine-colouring makes all three match. All four possible states with the detector triangle present are witnessed.
- **12/48, 12/49 and 12/51 positive cores:** the stated pairs are organised by the first endpoint. Direct enumeration of proper nine-colour partitions shows that at least two different rows must hit. The row detectors are really adjacent in the core. These are thinned cores, rather than an assumption that all edges of the original palette frame survive.

The intersection of the two logical constraints is promising only if the wiring fits on both sheets. No biplanar ten-colour assembly is claimed here. Run `python3 verify.py` for the rotations, donor rank arguments, all physical contacts, and the exact profile checks.
