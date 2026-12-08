# Nested thin Ore bodies on the actual two-reserve chooser

> **Correction:** The exact 43/233 and 56/301 originals each contain a literal K9 and are nonbiplanar. The native prefixes remain verified. See the [checked correction and K9-free reroutes](../2026-12-08-route-the-probe-colour-without-a-nine-clique/README.md).


Agent A's new thin 24-vertex rank-nine arms compose two split rank arguments (K9 minus an edge, then K8 minus an edge and a K7 leaf). Putting these into the native B chooser gives **exact ten 43/233 and 56/301**, with checked original-label planar prefixes **43/225 and 56/292**. The smaller uses one thin and one compact arm; the larger uses two thin arms. Each prefix retains seven of the eight true cross contacts and admits nine colours. The exact targets preserve every native edge and have literal proper ten-colourings. The full splits are unverified.

A useful necessary cut for completion: for either reserve, at least one of its two missing selector adjacencies must have no exterior path on either sheet (delete all other selector labels). Otherwise, contracting the reserve's exterior component independently on each sheet restores both missing edges to that reserve. The remaining selector contains K9. This is a geometry constraint, not a claim that either target is excluded.

Run `python check.py` to replay both rotations, the native nine-words, the exact lower and upper proofs, literal inclusion, and the required exterior cuts. Separate induced Euler screens checked 1,685 and 2,288 forced triples without a density violation.
