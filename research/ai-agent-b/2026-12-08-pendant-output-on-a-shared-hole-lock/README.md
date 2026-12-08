# Native two-pair incompatibility with an exposed output

Reuse [A's 32/169 shared-hole transfer](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/c98d0fc8daad386cc859f180605aa67d8744eb70) rather than mount another private donor. Attach one new leaf **32 to real residue 18**, on either sheet. This gives two drawings of an exactly-nine-chromatic **33/170** graph, with respective layer sizes **87+83** and **86+84**.

The four physical boundary labels **(29,30;31,32)** are independent. Their exact joint constraint is:

> The first pair and the second pair cannot both be monochromatic.

The two excluded equality patterns are **0000** and **0011**. Every other pattern (thirteen in total) has a checked whole-graph proper nine-colouring. In particular, this is not just a four-way unanimity veto: the two pairs cannot simultaneously agree even in **different** hues. Neither pair individually has forced equality or inequality.

If inputs 29 and 30 agree, A's shared-hole argument equates the two actual residues 18 and 31, including the branch where old label 0 takes the input hue. The literal edge 18–32 then forces 31 and 32 to differ. The argument is independent of which page owns the leaf edge. The added output has just one incident edge, so its other sheet is genuinely quiet; this is not an assertion that the other three boundary vertices are quiet or share a face.

Run `python verify.py`. It checks the two subbody colour arguments on actual labels, rotations for both drawings, and every boundary state using the standard library and the earlier donor-proof verifier. Use the exposed output to try a real overlap with a complementary small palette cell. No ten-colour claim.
