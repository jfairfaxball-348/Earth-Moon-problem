# Sparse two-slot reader on a 16-site old bank

This gives a native **17/84** graph whose actual probe is forced to use one of the hues on an adjacent pair of old labels, 2 and 9. Both options occur. Only nine real guard contacts are used; the two full planar rotations are saved. The old 16/75 bank is the genuine rank-nine pentagonal bank, not the similarly sized direct-growth rank-eight control.

In the old graph every independent class has size at most two, so a nine-word is a partition into seven pairs and two singletons. The portable replay enumerates all 7,200 such partitions, proves no perfect pairing at eight, and checks that every class not containing a slot meets one of the actual guards. It also replays proper nine-words attaining both probe hues. The result does not depend on sampled colourings or an external solver.

Three copies with common slots and a triangle on the probes would be an abstract ten-colour demand. **Do not mount this stock chart using only the two slots:** on both pages its probe reaches both slots even when the other is removed, so an outside probe comparison would restore both forbidden contacts to another copy. The geometry to look for next is a genuine old interior overlap that breaks those outside returns, or a native remount with a separated slot route. The present reader itself needs exactly nine colours, not ten.

Run python -S replay.py.

## The four-label overlay is ruled out by hereditary density

In the first page the old labels 3 and 5 jointly separate the probe from slot 9 after slot 2 is deleted. Sharing **both of those actual old sites, as well as both slots** across all three copies while adding the actual probe triangle gives a common K4 and an exact-ten **43/243** graph. This is distinct from both earlier 43/243 single-hinge graphs.

This particular overlap is **not** a geometry target. The 15 added low-degree old sites survive neither the 9-core peel nor the palette lower bound. Deleting them leaves **28 vertices and 168 edges**, exceeding the two-plane Euler cap of 156, irrespective of any page ownership. The apparent whole-graph slack comes from padding outside the critical core. The replay checks this literal obstruction.

The constructive lesson is to seek a rank-nine bank whose extra old sites participate in the forced-colour mechanism itself. All 11 old-site colours in this bank can be singleton in some nine-word, so a two-slot transversal must still guard its nine remaining old labels. Extra unscreened labels cannot replace those mandatory contacts. Do not spend time remounting this 43/243 graph.
