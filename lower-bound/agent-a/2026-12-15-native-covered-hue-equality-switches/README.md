# Native equality output from a covered-hue obstruction

Start from the **mixed 22/103 control** in [A #1442](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1442)
(head `e789739068f41847e3bca1ff591856c843c7a08b`). Instead of adding
another restriction to its guard ports, delete selected core edges and
use their endpoint pairs as **positive equality outputs**. No remaining
edge moves between pages.

* **Binary 22/101 [51+50].** Outputs (0,14) and (7,11).
* **Ternary 22/100 [51+49].** Outputs (0,9), (0,14), and (7,11).

A hue is *covered* if each core vertex has a guard neighbour of that
hue, possibly from different guard groups. Whenever exactly two
hues are covered, **exactly one output pair has equal hues**. This
does not assume any prescribed whole colour class or that any guard
group is monochromatic. For example `0110110` on guards 15 through
21 covers two hues with no monochromatic guard group.

## Why it works

The core has two intact 7-cliques, on 1–7 and 8–14. Under the trigger,
both use the same seven available hues. Centre 0 still touches 1–6,
so its hue equals that of 7. It can copy only one site in the other
clique: either 11 or a vertex whose spoke to 0 was deleted. If it
copies 11, the deleted comparison (7,11) has equal ends. Otherwise
exactly one of the deleted spokes has equal ends. Three covered hues
leave six colours and already contradict either 7-clique.

Restoring every output edge except one forces that remaining output
to be an equality under the trigger. Restoring any proper subset
leaves precisely the choices not restored. The original drawing is
an explicit planar-page route for any such restoration. More
importantly, leaving the edge deleted exposes a pair of ports for a
different construction: every output pair lies on the boundary of
a face containing a guard in at least one of the saved pages.
Binary exposure pages are (1,0); ternary exposure pages (1,1,0), in
output order. This is not a claim that all ports are jointly cofacial
or that independent gadgets can be glued at will.

## Exact boundary check

Among 409 comparison-legal labelled guard partitions, 30 cover
exactly two hues, and **every one of those 30 permits every single
output choice in both versions**. One guard partition covers three
hues and does not lift; the other 378 have at least one lift.
The reference checker tests all output bit patterns by trying the
two hinge hues, the centre hue and the at most two additional
right-clique endpoint hues, and doing exact distinct-representative
matching on the other clique sites. It also replays explicit proper
nine-words for each output choice under the displayed trigger.

For zero or one covered hue most inputs allow two overlaps as well:
the checker prints the mode histogram. Do not mistake the triggered
one-of-many relation for an unconditional equality claim.

## Scope

These are native edge deletions from an explicit K8-free graph.
They have Euler slack 19 and 20, no K9-minus-edge supports, no
added private satellites and no shared-anchor switch rings.
The output disjunction is created by the two clique palettes,
not by contracting a dense forced pair. No solver geometry job is
needed. Both controls still admit nine colours. The useful next
step is to co-route an output into a different cover incidence,
or make a trigger mandatory with a genuinely overlapping palette
constraint; a free trigger makes neither graph a witness.

Replay with standard Python: `python replay-switch.py`.
