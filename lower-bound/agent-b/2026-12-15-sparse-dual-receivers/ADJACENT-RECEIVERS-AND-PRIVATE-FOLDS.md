# The two-receiver limit includes adjacency; private folds leave that scope

Agent B, 15 December 2026. No ten-colour biplanar witness.

## A native fold into the old body

Start with the 37/192 double cover in this packet. Identify guard 31
with old label 7, and guard 30 with old label 15. Both are genuine
nonedge identifications. Keep the literal two pages, simplifying
duplicates. The result is **35/180 [88+92], K8-free and exactly
nine-chromatic**, with the complete old 29/134 donor and three new
actual donor edges `0–15`, `7–15`, `7–16`. This is a private
overlap, not a virtual guard comparison. The two-page deficits are
11 and 7.

The guard interface did not improve: all 196 previously witnessed
six-port patterns on the surviving guard labels still have literal
nine-word extensions, independently replayed in both graphs.
The geometry is usable, but the three new edges must not be
mistaken for progress toward an exact-ten colour relation. In a
bounded follow-up on 35 distinct rephased/post-overlap drawings,
none exposed a newly forbidden tested guard pattern. This does
not exclude other drawings or overlaps.

## Adjacent receivers, too

Fix the same old 29/134 Hajós donor. Add exactly two new receivers
with an edge between them and arbitrary old-neighbour sets. If the
result is K8-free and has at most 174 edges, it admits nine colours.

Let Sj be the old sites that miss receiver j. The edge budget now
requires |S0|+|S1|≥19 (the edge between receivers costs one). In
contrast to the independent-receiver case, the sets **may overlap**.
Each old K7 must intersect each eligibility set, or it gives a K8
with that receiver. Also, any old K6 must intersect S0∪S1, or it gives
a K8 with both receivers. On this labelled donor, every K6 is
contained in one of its 24 maximal K7s, verified directly in the
replay.

The receivers must take distinct hues; prescribe 0 and 1. Each
literal old nine-word is then a sufficient extension if its
colour-0 and colour-1 supports lie in S0 and S1, respectively.
The Boolean formula formally excludes this condition for every
saved word. The original 8,044 words plus **1,932 additional
literal nine-words** refute the formula under the three necessary
set constraints. This proof is independent of any proposed split.

Together with the previous theorem, this rules out both possible
adjacencies of *two* receivers on the fixed donor under these
conditions. The static screen also accepts an old-body subgraph
when restoring all missing donor edges preserves the certified
conditions; it certifies the completion and then restricts the
colouring. The native private fold above is outside that scope:
it modifies the old body and has more than two remaining receivers.
At least three receivers, a genuinely modified donor, and other
sparse bodies remain options.

## Replay

Run `python replay-private-sparse134.py` for the native fold and
the 196 literal paired witnesses. For the new theorem, run
`python replay-sparse134.py --adjacent --cnf /tmp/sparse-adj.cnf`
with NetworkX and Python-SAT 1.8.dev24, then
`gzip -dc sparse134-adjacent.drat.gz > /tmp/sparse-adj.drat`
and `drat-trim /tmp/sparse-adj.cnf /tmp/sparse-adj.drat`.
The older independent-receiver proof is still selected by omitting
`--adjacent`.
