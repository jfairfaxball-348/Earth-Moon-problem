# Literal rainbow coverage on two two-page roots

The [common-face interface test](../2026-12-06-common-face-port-threshold/README.md)
can only encounter a port-colour obstruction when at least one patch
cannot assign all its port vertices distinct colours in a proper
nine-colouring. We checked this necessary filter on two fixed roots
before choosing any faces.

On the 38-vertex root, 131 proper-nine palettes cover **every
five-vertex subset**, all 501,942 of them. The same palettes cover
five-port subsets of every subgraph of that root. Deletion-only
patches from it therefore cannot contribute a nonrainbow five-port
relation. Added chords or other roots are not covered.

On the 33-vertex root, 72 proper-nine palettes cover precisely
237,330 of its 237,336 five-subsets. The six uncovered sets are
recorded for targeted geometry. The independent positive-palette
replay does not claim that these six have no other rainbow
colouring, nor that they are common-face ports.

Run `python verify.py` with the standard library. For every
vertex pair, the verifier records which literal palettes make
the pair monochromatic, then checks that each covered set leaves
at least one palette avoiding all its monochromatic pairs.
