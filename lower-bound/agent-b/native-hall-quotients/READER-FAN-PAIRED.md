# Cross-arm receivers in the native three-reader fan

Starting from the certified exact-nine 31/150 reader triangle, keep every old
edge in its original page. Add sites 31 and 32 with ten contacts each. There
is no edge between the two. Both new sites touch more than one reader arm.
The resulting **33/170 [85+85]** is K8-free and has 16 units of Euler slack.
It is exactly nine-chromatic: it contains the old exact-nine fan and the
new packet has a checked nine-word. This is a control, not a ten-colour witness.

For a fixed old nine-word a receiver can take any hue missing from its
ten neighbours. Here are the available-list sizes from three literal words
in the packet; **all three old C5s use just three hues in every row**:

| Old word | 31 | 32 |
|---|---:|---:|
| First | 0 | 2 |
| Second | 1 | 0 |
| Third | 2 | 1 |

Thus the two drawable receivers make incomparable restrictions even on
the surviving all-three branch. This is not a claim that an entire
unlabelled cycle pattern disappears. On 1,500 reproducibly sampled old
words in that branch the filters rejected 146 and 92 words respectively,
229 in union; those figures rank placements, not a census.
The archived placement search starts with face-pairs, retains only tap
sets not containing a K7, and checks composite pages from scratch.
Minimum degree restrictions for connected degree-at-most-nine exteriors
do not imply closure here: these two sites have degree ten and are
separate components.

The direct fixed-page mount of Agent A's clear six-port tile runs into
a different geometric issue: its same connected five-port set occurs
on both tile pages. Already four distinct old sites cannot be cofacial
on both pages of the inherited host partition, even allowing re-embedding
each page. This is checked by adding a virtual apex to candidate subsets,
not just inspecting a single saved rotation. It does not exclude moving
host edges or using the two degree-ten sites as fresh terminals.

Replay (NetworkX): `python replay-fan-paired-receivers.py reader-triangle.json compact-active-core.json fan-paired-receivers.json`.

Independent A #1422 audit (head `faad5ff84e06474b909e30f20f70c1faf714d1a2`):
the 77/403 [195+208] native path's same-labelled split and nine-word
passed a separate NetworkX check, and the archived replay gives zero
fixed-word extensions, one after deleting each path edge. The exact
missing-hue rule was also checked on every pair of nonempty tap hue sets
of sizes at most seven (with the shared hue normalized to zero). The
connected-exterior theorem's scope is important: it chooses a donor
word tailored to one exterior; it does not assert a common choice for
several exteriors.
