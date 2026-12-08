# Draw a strict three-port Hajós interface

There is a literal biplanar **24-vertex, 120-edge** graph in which three independent terminals can share a hue in any chosen pair, but **cannot all share a hue in a proper nine-colouring**. Its two planar layers have 60 edges each.

The [native 21/99 Hajós donor](../2026-12-07-hajos-hinge-per-layer/README.md) is unchanged as a graph. Split its 21 labels into three **disjoint actual sets of seven**. Connect each terminal to exactly its own set, using genuine faces on the two sheets. A hue used on all three terminals would be absent on the entire donor, which requires nine hues. Conversely, each of the three terminal pairs has an explicit (different) whole-graph proper nine-word giving that pair the same hue. Thus the contact constraint is irreducibly three-way, not a collection of virtual inequalities.

This is a drawable component, not a ten-colour witness. It does not guarantee common-face attachment. To use it in a larger frame, preserve the physical split of its three terminal neighbourhoods rather than treating all three as a single glue vertex.

Run `python verify.py` to replay the labelled Hajós base and step, the two rotations, the three disjoint contact sets and all three proper nine-words using only the standard library.
