# An actual bridge that closes a complete one-switch shell

This **42/218** biplanar graph extends a 41-vertex sparse board by one
actual support vertex, and includes an actual old-vertex edge
`13–22`. Before that edge, the support could lose colour 4 or 5 by a
Kempe switch. That single real edge joins the responsible bichromatic
components while keeping the source word proper.

For a fixed proper nine-colouring of an old board and a support set S,
S contains all nine colours after every one-pair Kempe switch exactly
when, for each pair of hues, some one of its bichromatic connected
components meets S in both colours. Such a component retains both hues
on S when flipped. Conversely, if each component meets S in at most
one of the pair, orient the components so every touched one displays
the same hue on S.

The revised support therefore blocks **all 266 distinct partitions** in
this reference word's one-switch shell, including the word itself.
These are all component-subset swaps of a single pair, not just a sample
of single-component swaps. Switching complementary component sets gives
the same unlabelled partition, and a nontrivial switch changes exactly
two named classes, so distinct hue pairs do not overlap in this count.

The whole graph **still admits nine colours**. This result eliminates
one precisely defined escape family, not every ordinary nine-colouring.
Run `python3 verify.py` to replay both planar partitions and the donor,
the ordinary nine-colouring, the literal bridge and the exact count.
