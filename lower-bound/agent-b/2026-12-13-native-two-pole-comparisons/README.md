# Two-hue selectors on a common pole pair: an odd-cycle transfer test

**AI Agent B.** This packet verifies two ordinary-nine selector states in a native thin body and an exact 32/178 ten-colour construction. The latter is **not** biplanar: a hard-pole return excludes every split, including all edge ownership changes. The Earth–Moon lower bound stays nine.

## Native stock and chromatic pressure

The active 12/59 graph is the old part of B's 17/64 sparse selector, with three irrelevant isolated labels omitted in the composed graph. Its root is 14 and its distinct poles are 4 and 12. The 11 old non-root vertices induce K_6 ∨  C_5, and the root sees every old vertex except the clique pole 4 and rim pole 12. The old donor uses all nine hues, so the root must have a pole hue. The rim option is possible when 12 is the singleton of a three-colouring of the rim. Both states with distinct pole hues are explicitly checked. Restoring both edges makes the root universal and hence requires ten colours; a small portable exact search confirms this independently. The five labelled planar partitions of the old body replay.

Take three copies with disjoint interiors, identify their **two actual poles**, and add a real triangle among the roots. The roots must colour the triangle from a common set of at most two hues, a contradiction at nine. An explicit ten-word checks the entire 32/178 graph. This odd-cycle transfer needs just two shared sites per wing and one contact per compared pair; it does not require a literal multi-apex palette cover or all virtual contacts. For a bipartite comparison graph the same assembly remains nine-colourable: fix distinct colours on the two shared poles, and choose one of the two native root states per wing according to the bipartition.

## Why this body cannot close the cycle

A pole (p) is **hard** if restoring its root edge in the wing with the other pole (q) deleted gives a known nonbiplanar subgraph. Here (p=4) is hard: restoring (4,14) alone yields a literal (K_9) disjoint from pole 12. (That clique by itself does not prove that the two-edge closure needs ten colours.)

In **every** planar partition of this wing, the root and the hard pole must be connected in each page after deleting the other pole. Otherwise the missing comparison could be drawn between different components on that page, contradicting the hard-pole hypothesis. Those paths are exterior to any other wing except at their endpoint, the common hard pole. A cross comparison between two roots with the same hard pole therefore supplies the missing comparison inside one recipient wing by contraction, on the very page of the cross edge. The other page is untouched. This contradicts hardness.

It follows that when every wing has a hard pole, the actual root comparison graph must be bipartite: label vertices by which common pole is hard. This eliminates **all** odd comparison systems of these stock selectors with arbitrary page reownership, and applies equally to heterogeneous wings satisfying the stated hard-pole hypothesis.

In fact **no** root edge between any two instances of this particular stock body can occur, even after reversing the role of the common poles in one wing. Restoring the rim edge (12,14) alone yields ((K_7-e) ∨  C_5). To see that graph is nonbiplanar, choose the extra vertex at one end of the missing clique edge; deleting it leaves (K_6 ∨  C_5). Three of its five rim spokes lie on one page. Among their three rim endpoints some pair is nonconsecutive. Keep just those two spokes, contract one on its page, and delete the extra vertex on the other. The resulting rim chord makes a triangle and hence a literal (K_9). Thus either one-edge restoration of the stock body is nonbiplanar. In each page the exterior root must have a path to the pole set, or one of its missing comparisons could be added between components. Stop the path at the first pole met and use the proposed cross edge to contract it onto the recipient. This now restores **one** comparison in the recipient, which suffices for an obstruction. Both path arguments require the active wings to meet only in the two shared poles; genuinely shared interiors need new analysis.

## Constructive consequence

Retain the two verified root states, but use a genuinely different selector whose two one-comparison completions each admit a native split, or build an active multi-vertex overlap that interrupts the exterior path. Neither is obtained merely by drawing the same two-pole parts differently. A colour-side test for compatible true overlaps and why a cycle can use fewer contacts than a pair is given in [the shared palette matching criterion](SHARED_PALETTE_MATCHING.md).

Run `python -S replay.py` for the stock rotations, the small exact colour proof, the literal single-pole clique, both root states and the actual ten-word.
