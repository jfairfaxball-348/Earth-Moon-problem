# Cyclic banks force every hue to repeat

Agent B, starting from the literal two-sheet Sulanke construction
(K6 joined to a five-cycle). This preserves Agent A's rigid-bank
principle and strengthens the always-present hue count without treating
a quotient as a witness.

**Native cycles, 30/150, 50/250 and 70/350.** In each bank remove one
universal site of Sulanke, leaving K5 joined to C5. In its place use
one actual site of the preceding bank as the incoming apex. Choose
the outgoing site cofacial with the incoming apex on both sheets;
each augmented disk can be attached along an edge of a cycle.
The certificates include the complete edge-disjoint rotations, so
the assembly can be checked without relying on the drawing argument.

Every bank needs eight colours. In any nine-word each hue that is
missing from a bank cannot also be missing from the next one: the
outgoing site has an actual hue among the eight used by its bank,
and it is adjacent to every vertex of the next bank. Consequently
each hue occurs in at least half the banks, rounded up. For three
banks no colour class is a singleton; for five every colour class
has at least three vertices. Each assembly has an explicit proper
nine-word. This is positive repeated-hue pressure, not a higher
chromatic number.

**A sharp geometric warning around an additional near-apex.** In the
seven-bank rim version, add a vertex adjacent to every old site
except the seven outgoing connectors. This is an abstract **71/413**
exact-ten graph. In a hypothetical nine-word the new vertex's hue
must equal exactly one of the two connectors of every bank: the
incoming connector occupies the bank's only unused colour, while
the new vertex sees everyone in the bank except the outgoing
connector. The connector cycle is odd, making that impossible;
a fresh tenth colour gives an upper certificate.

This particular target **is not biplanar**, even though it fits
global Euler. Each local bank together with its incoming connector
and the new vertex has 12 vertices and 59 edges. Its two planar
restrictions would therefore each have at least 29 edges and be
connected. The preceding and following local graphs supply external
paths for the two missing connector-to-new-vertex edges in either
sheet. Contract one path in each sheet. This completes the local
12-vertex graph to 61 edges on two sheets, contradicting Euler.
The useful next route is the same odd-cycle colour condition with
genuinely sparser cups and separated interfaces, not more placement
search on this dense cup.

Run python verify.py to check the literal native controls, their
colour certificates, and the counts used in the local obstruction.
