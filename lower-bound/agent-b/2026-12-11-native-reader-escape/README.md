# A native three-reader triangle with two explicit escape hues

The [stripped eight-hue anchors](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/933) now support an actual **20/105** graph, planar page sizes 53+52. Three real mutually adjacent readers have lists

- 17: mark 14 or the ninth hue;
- 18: marks 13, 14, or the ninth hue;
- 19: marks 12, 13, 14, 16, or the ninth hue.

Unless reader 19 uses mark 12 or 16, exactly one of readers 18 and 19 copies mark 13. The check includes every allowed list triple, not a sample. All these are ordinary nine-colourings of an actual drawing.

Adding the two missing comparisons (12,19) and (16,19) would make the transfer unconditional, but the **20/107** graph has no biplanar partition. The exclusion is unrestricted: 52 Kuratowski obstructions and 227 verified K9-contraction obstructions give a checked DRAT refutation. The full graph still admits nine colours; this is a geometry result, not a chromatic extension. Do not repeat the two-spoke closure in another embedding. Use the two identified escape colours as targets for a different overlapping constraint, or rebuild where the lists are read.

Run `python -S verify.py --native-only` for the rotations and all boundary words. From this directory, supply `--tools` pointing at the repository's offline solver tools and `--drat-trim` pointing at a built independent DRAT checker to replay the exclusion. The verifier regenerates the formula from the original graph and validates each obstruction before checking the proof.
