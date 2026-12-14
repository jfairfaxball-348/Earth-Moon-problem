# A sparser native six-hue frame with two real arms

The rank-nine floor is a **15/68** graph, not the earlier
dense 11-site floor. Its reader consists of two K7-minus-edge
arms sharing one actual vertex, with one real cross-arm edge.
The two universal guards form a real mounting edge. The
non-owning sheet has room for this edge as a formal chord, so
a separately drawn guard clique can be mounted without a
private copy of either guard.

The resulting **21/95** graph has verified layers **48+47**.
In every nine-colouring at least one arm uses seven distinct
colours: if both arms used six, their two missing edges would
each force their private ends to match the shared vertex,
contrary to the real cross-arm edge. Two guard hues are
excluded throughout the reader. Its K8 guard clique therefore
contributes six reference hues, all six of which occur
together within any seven-colour arm.

There are explicit proper-nine examples for each arm alone
being seven-coloured and for both being seven-coloured.
Thus the arm choice is genuinely available and not frozen
to one witness. The sparse frame leaves nineteen global
Euler slots before further additions; that is geometric
slack, not a measure of distance to a ten-colour witness.

Run `python -S replay.py` to check the literal arm graph,
real guard overlap, all layer rotations and verified modes.
