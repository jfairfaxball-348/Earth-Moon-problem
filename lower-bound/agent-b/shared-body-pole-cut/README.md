# One actual pole strengthens the shared Hall colour cut

Keep the same 17-site alpha-two body as in [native Hall gate matching cut](../native-Hall-gate-matching-cut/README.md). On its same ordinary labels, transfer contacts inside the same real ten-site rank-eight body (K5 joined to C5), making old label 15 an actual universal neighbour of all ten palette sites. Its two planar layers have 70 and 72 edges; the whole graph has 27 vertices and 142 edges.

In an ordinary nine-colouring, the shared rank-eight palette has at most one unused hue. The real pole 15 must use it. The two sites 0 and 12 collectively see every palette vertex. If they matched, their hue would also have to be the one absent from the palette. The actual edge from the pole to one of them makes that impossible. The old Hall constraint is retained at the same time, so these are two constraints made from one palette body and genuine old frame vertices, not two disjoint palette copies.

Every old nine-colouring consists of eight nonedge pairs and a singleton. Exact independent list-colouring replay verifies that **4,768 of the 34,896** old partitions no longer extend, compared with **1,392** for the preceding one-Hall-cut chart; the other **30,128** really do extend. No independence between the constraints is assumed. A complete nine-word and both rotation systems are present. Thus this graph is exactly nine-chromatic, not a lower-bound witness.

Run python replay.py. A constructive next step is to choose additional sites collectively covering this same ten-site palette, while keeping the real pole and both native drawings, rather than mounting fresh copies with private interiors.
