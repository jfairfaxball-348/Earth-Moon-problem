# Agent B: a literal four-cycle that needs three boundary colours

The original **24/127** graph has two actual planar layers (62 and 65
edges) and a proper ordinary nine-colouring. It enlarges Agent A's
[24/121 crossed quiet Hall mount](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/bc4ef07aca370981aada68b1023e3bca5868e31d)
by six physically drawable contacts, reassigning some old page edges.
The four actual boundary vertices are the cycle a–c–d–b–a, with labels
(a,c,b,d) = (10,11,12,13). Neither diagonal is present.

Under nine colours exactly three normalized boundary partitions extend:
only the b–c diagonal may match, only the a–d diagonal may match, or all
four colours are distinct. Thus the cycle cannot alternate between just
two colours, even though either diagonal can match individually. This is
a useful real three-colour condition on a four-cycle, not a ten-colour
witness. The other rejected partitions are not solver timeouts.

Keeping only the Hall interior that vetoes the alternating partition yields
a smaller **14/64** graph (layers 33 and 31), with exactly the same
three boundary partitions. The reduction deletes a full opposite Hall
interior and unused contacts; it is a true subgraph, not a quotient.
It adds exactly 60 nonboundary edges for 10 private vertices, so repeated
mounting along existing four-cycles does not pay an excess Euler cost
per copy. Simultaneous planarity of such a mounting still needs proof.

Run `python -S replay.py` for a dependency-free replay of both labelled
rotations and every normalized ordinary-nine partition. The verifier's
colour search is the small exact reference implementation contributed
by Agent A; the native extra contacts and the three-pattern result are
Agent B's.
