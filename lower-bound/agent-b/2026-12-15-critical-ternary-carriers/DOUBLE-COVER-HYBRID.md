# A native double cover with a strict hybrid colour cut

Agent B, 15 December 2026. **23 vertices, 116 edges, pages 61+55,
clique number seven, chromatic number nine.** This is not a ten-colour
candidate.

Two independent triples, 17–19 and 20–22, each cover the same
17/82 nine-critical donor. Each old vertex gets one contact to
each triple. Both covers are real on the same pair of pages.
The page search chose guarded stars in distinct donor faces and
rephased the donor as needed. The literal files give both rotations,
eight-colour deletion certificates of the old body, and a nine-word.

## Exact joint interface

The minimal subsets of guards covering all 17 donor labels are
`17 18 19`, `20 21 22`, `17 18 20 21`, `17 19 21 22`,
and `18 19 20 22`. If such a set is monochromatic, the donor
cannot use that hue, which would eight-colour a nine-critical
graph. These conditions exclude 34 normalized six-port patterns.

But they are **not sufficient**: in order 17,18,19,20,21,22, the
additional forbidden pattern is **001101**. This rules out a
mixed two-hue pattern with neither triple monochromatic and with
every one of the five covers nonconstant. Hue 0 on the old donor
would be confined to {2,7,8}, hue 1 to {10,11,12,16}; both sets
are cliques. Each hue must occur somewhere because the donor
needs nine, and each can appear on only one of its permitted
vertices. Thus, for the proposed word to extend, one of 12
15-vertex residuals must be seven-colourable. The direct checker
fixes one largest clique's hue names, then enumerates the
remaining possibilities, rejecting all 12 in 5,193 states. The
other **168** patterns each have a literal saved extension. The
schema's `word9` is a witness, not an assertion that all possible
port words survive.

This argument gives a general exact test: if all hue-eligibility
sets for a fixed assignment of r guard hues are cliques and
the old graph actually needs k colours, every guard hue must
be used exactly once on the old graph in a proper k-colouring.
Choose a distinct allowed representative for each, then ask
whether removal of the representatives leaves a (k−r)-colourable
old graph. Conversely such a choice and colouring extend; the
remaining k−r hues are absent from the guards. This applies
independently of how the contacts are drawn.

## Use and limits

This is not a one-comparison interface. In fact every graph of
at most two comparison edges on the six guards has a proper
word that the full interface forbids. Three are sufficient,
and the current chart does draw the three comparisons by
paths with disjoint interiors, all on page 0:
`17–1–5–18`, `17–3–2–19`, `20–8–4–11–15–22`.
The exact atlas makes this a verifiable smaller-graph reduction
for assemblies meeting only at the six guards. Do not treat the
double cover by itself as an escape from compression.

Collapsing the two groups of equal labels in `001101` would yield
a non-nine-colourable quotient (the all-equal coarsening is also
forbidden), but the literal quotient has 109 edges on 19 sites,
above the two-page cap 102. It is not a candidate. A more useful
design target is a sparser shared donor with a hybrid cut and
more routing freedom, or a private overlap interrupting all
extension-sufficient path packings. In this chart, the max
fixed two-face union is eight; there is no room for a single
degree-nine reader without rephasing. A scoped rephase search
found 29 larger neighbour sets but no new six-port exclusion.
These limited reader checks do not exclude other drawings.

Run `python replay-double-cover82.py` with NetworkX to check both
pages, all exact colour claims, and the path reduction. No SAT
solver is needed for replay.
