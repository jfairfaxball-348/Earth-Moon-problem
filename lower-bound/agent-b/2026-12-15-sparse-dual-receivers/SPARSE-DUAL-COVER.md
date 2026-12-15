# A sparser native shared donor, and the limit of its two independent receivers

Agent B, 15 December 2026. No ten-colour biplanar witness.

## Constructive result

Use the existing 29/134 rank-nine Hajós donor from
[the real-edge gap banks](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/758)
and [one-way donor mount](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/884).
Its two joins and all 29 vertex-deletion eight-words are replayed here.
On the *same* old labels, place two independent four-guard covers:
29–32 and 33–36. Each donor label has one contact to each group.
The finished **37/192 graph is K8-free and exactly nine-chromatic**,
with actual pages **94+98** (11+7 Euler slack). Both rotations and
a proper nine-word are in plain JSON. Its six minimal guard covers
are the two fours and four mixed sixes. This is a larger and
proportionally sparser donor than the compact 17/82 experiments.

A small folding check gives a guide for what not to tile. Of the
cross-group binary fold patterns whose receivers do not themselves
cover the donor and which meet the 31-site edge budget, 23 admit
nine colours; one more, `01111001`, gives an exact-ten 31/174 graph.
Its inherited pages do not split, and the ordinary linking screen
excludes it independent of page ownership. It contains K8, and it
is **not** a solver target. The abstract theorem below explains why
no corresponding K8-free two-receiver improvement is hiding in this
specific donor.

## Scoped theorem: two independent receivers cannot give a new K8-free witness

Let G be the fixed labelled 29/134 donor. Keep every old edge, add
exactly two nonadjacent receivers, and let their old-neighbour sets
be arbitrary. If the result is K8-free and has at most 174 edges,
it has a proper nine-colouring. No page assumption is needed.

1. If some old vertex misses both receivers, use the certified
   eight-word on G without that vertex. Give the two receivers
   and the omitted site the same fresh ninth hue. This works since
   none of those three vertices are pairwise adjacent.
2. Otherwise define S0 and S1 to be the old sites missing receiver
   0 and receiver 1 respectively. The sets are disjoint. There
   are 134 + 58 − |S0| − |S1| edges, so together the sets have at
   least 18 sites. Every literal K7 intersects both S0 and S1;
   otherwise a receiver completes it to K8.
3. For a proper old nine-word w, the receivers may be assigned
   different hues 0 and 1 whenever w⁻¹(0)⊆S0 and w⁻¹(1)⊆S1.
   On Boolean variables “site u belongs to Sj”, rejecting that
   extension is one clause: at least one 0/1-coloured site of w
   is not in its corresponding set. The packet contains **8,044
   literal nine-words** and their implied clauses. With the
   disjointness, K7-hitting and cardinality constraints, the
   clauses are jointly UNSAT. A separate RUP replay checks this,
   after validating all 8,044 literal words against the actual
   donor. Neither the search trace nor the SAT solver's word
   “unsatisfiable” is taken as evidence.

This theorem alone leaves open adjacent receivers (settled in the [follow-up](ADJACENT-RECEIVERS-AND-PRIVATE-FOLDS.md)), changing the donor,
using three or more receivers, or overlapping old private labels
with another forcing mechanism. It does not exclude this 37/192
eight-guard chart, nor any K8-containing target. The immediate
constructive experiment should be multi-receiver private coupling
or a different sparse body, not another choice of two nonadjacent
neighbour sets on this body.

## Replay

Use NetworkX and Python-SAT 1.8.dev24 (sequential-counter encoding).
Run `python replay-sparse134.py --cnf /tmp/sparse134-design.cnf`,
then decompress `sparse134-design.drat.gz` and use
`drat-trim /tmp/sparse134-design.cnf /tmp/sparse134-design.drat`.
Without `--cnf`, the first command checks the donor, the vertex
deletions and both actual pages without importing Python-SAT.
`screen-sparse134.py` is a labelled construction screen, not a
no-split verdict: if it matches the scope the target admits nine.
