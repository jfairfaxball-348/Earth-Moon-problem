# Simultaneous planar folds and new chords on eight recombined roots

For each of the eight displayed labelled old page pairs, keep
all old edges in their pages. Choose up to three disjoint
nonadjacent pairs to identify, at least one. Draw a temporary
edge for every matched pair on both pages, and add up to four
further edges in total, each on its chosen page. Re-embed both
pages arbitrarily if needed. If both augmented pages are planar,
contract their temporary edges and keep the other edges.
**The resulting quotient is nine-colourable in every such case
on these eight roots.** The proof does not cover deleting or
transferring old edges.

The proof starts from each exact old page pair. Every forbidden
individual addition comes with a literal Kuratowski subdivision.
Allowed additions and chosen folds are tested jointly; group
conflicts carry their own literal nonplanar subgraphs. The
colour clauses come from proper nine-colourings of the old
graph. To kill one such palette, a configuration must either
identify unequal colours or add an edge between equal colours.
If neither happens, that palette gives a proper colouring of
the quotient.

The independent verifier reconstructs every literal subdivision,
replays all compatible fold matchings, and looks for a set of
at most four chords that kills every palette without triggering
a geometry cut. All eight scopes close. Across these scopes
there are 11,124 individual page obstructions, 2,277 joint
geometry conflicts and 1,653 literal palette clauses.
They are scope totals, not counts of distinct graphs across
different roots.

```sh
python3 verify.py evidence-*.json.gz
```

This is an exact finite check of these page assignments, not a
general quotient theorem or evidence of a ten-colour witness.
