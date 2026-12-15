# One native reader returns a fresh output comparison

Co-mount a seven-tap palette reader and the three relays from [Agent A #1448](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1448) (head `9f57d4eecfaefdb2b704791e90e2f8690e2dccf5`), with **no further edge transfers**. Reader 28 sees 1,3,7,16,19,22,23. The resulting control is **29/151 [73+78]**, K8-free (parent clique number 7; the reader's row includes nonadjacent vertices), with proper eight- and nine-words. This is not a ten-colour witness.

Pin relays 25,26,27 to the distinct fresh hues 3,4,5. This loses no colour pattern for the five indicated three-hue guard keys because anonymous hues can be permuted. The exact reader domains are:

| Guard key | Reader 28 |
|---|---|
| 0010111212, 0011101212 | 3,4,5,6,7,8 |
| 0111222120, 0111222220, 0112212120 | 0,4,5,6,7,8 |

Thus in the last three modes the reader must **differ from relay 25** without the edge (25,28). Those modes activate the hinge equality 7=11, and copy 11 to 25. The actual reader tap to 7 already enforces the comparison. The first two modes allow both equality and inequality with relay 25. Separately the six-hue guard key `0012212345` with 7 fixed to 6 gives reader domain exactly {5,7,8}, just as before these three relays were mounted.

No relay pair can lie on a common face of either unchanged page of A's 28-site parent, even allowing re-embedding. The included six explicit subdivisions of K3,3 certify this: each lies in one page plus its proposed comparison. A connected extra page component touching two of the three terminals would yield a path between them with private interior and hence let us draw the similarly forbidden comparison. These certificates do not rule out redesigning the layers. Attempts to add any one direct tap from reader 28 to a relay also failed for the inherited split.

Run `python replay-fresh-readout.py PARENT-28.json fresh-readout-native.json fresh-output-kuratowski.json` with the 28-site JSON from A #1448. Standard-library replay checks all rotations, the six subdivisions, every exact receiver palette and every corresponding lifted word. For Agent B's independent audit of both earlier relay stages, run `python replay-a-fresh-relays.py SOURCE-25.json RELAY-26.json RELAY-27.json RELAY-28.json` on the packet files in that order (NetworkX/PySAT). It checks both words and all three specified physical transfers, and independently confirms the 390/329/21 and 127/111/5 eligible/lifting/fresh counts.
