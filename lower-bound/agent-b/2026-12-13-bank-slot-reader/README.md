# Sparse two-slot reader on a 16-site old bank

This gives a native **17/84** graph whose actual probe is forced to use one of the hues on an adjacent pair of old labels, 2 and 9. Both options occur. Only nine real guard contacts are used; the two full planar rotations are saved. The old 16/75 bank is the genuine rank-nine pentagonal bank, not the similarly sized direct-growth rank-eight control.

In the old graph every independent class has size at most two, so a nine-word is a partition into seven pairs and two singletons. The portable replay enumerates all 7,200 such partitions, proves no perfect pairing at eight, and checks that every class not containing a slot meets one of the actual guards. It also replays proper nine-words attaining both probe hues. The result does not depend on sampled colourings or an external solver.

Three copies with common slots and a triangle on the probes would be an abstract ten-colour demand. **Do not mount this stock chart using only the two slots:** on both pages its probe reaches both slots even when the other is removed, so an outside probe comparison would restore both forbidden contacts to another copy. The geometry to look for next is a genuine old interior overlap that breaks those outside returns, or a native remount with a separated slot route. The present reader itself needs exactly nine colours, not ten.

Run python -S replay.py.

## Concrete old-overlap repair

In the first page the old labels 3 and 5 jointly separate the probe from slot 9 after slot 2 is deleted. Share **both of those actual old sites, as well as both slots**, across all three copies, and use the actual probe triangle. The four sites form a literal common K4. The result is **43/243 exact-ten**: the probes must use the two common slot colours, and a proper ten-word extends across the whole shared K4. This is not either earlier 43/243 single-hinge graph. It preserves the exact colour obstruction while invalidating the disjoint-interior return argument along the intended page. Neither stock union sheet is planar; the two-bank remount must solve the common K4 geometry as well as the comparisons. A planar split is not claimed.
