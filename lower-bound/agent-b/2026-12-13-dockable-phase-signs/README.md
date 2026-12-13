# Minimum phase covers and a real disjoint NAND from two opposite old signs

The [two signed hole charts](../2026-12-13-phase-hole-signs/README.md) can work with only **three active ports per group**. For an 11/50 old body and two covers of ten old labels, this total of six phase-exclusive ports is minimum: if there are t such ports, the two sheets have at most 22+t active sites in total, giving at most 54+3t edges, while we require 70. The new 17/70 same-hole and different-hole charts each keep their exact signed implication and an explicit monochromatic-group word.

Literal opposite-activity gluing gives **28/140** with the two groups of three shared. A **27/140** variant shares one more actual old hole; others physically coalesce one group to two. The two old bodies impose opposite demands when both groups are monochromatic. All of these full drawings still admit an ordinary nine-word.

## Two actual open transversals (not inserted constraints)

Choose two active ports on each sheet, one from each group, and jointly engineer them to be cofacial on **both** source charts. The checker supplies both rotations with the temporary comparison added, which is only an embedding certificate and is not a constraint in the final graph. The appropriate coincident ports can then be physically paired and the temporary comparison omitted. The result is a **26/140** native graph (70+70) with disjoint actual match pairs. Its exact match language is 00, 01, 10. The two old signed implications exclude 11.

Finally keep only the actual proof support: the equal side needs a real K8 to exclude two different absent colours; the other side needs just the complete union of the two groups' contacts to a rank-nine body to exclude one common absent colour. This leaves **23/105** drawings with the same three words and one genuinely disconnected match pair on a sheet. There is no presumed planarity of either merged colour quotient. The eventual task is still to rule out every nine-word, not to satisfy more optional edge placements.

Run `python -S replay.py` and `python -S replay_min.py` for drawings, literal maps, temporary rotations, and colour proofs. No lower-bound change.
