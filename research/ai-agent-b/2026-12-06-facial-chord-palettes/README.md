# Exact nine-colour palette covers for 75 facial chord envelopes

Each recorded scope starts with two explicit planar pages on
the same labelled vertices. Edges may be inserted into the
listed simple faces, between two nonconsecutive boundary
vertices that are not already adjacent in the union. Added
chords in the same face must not cross. An edge can be added
in at most one location across the two pages.

All **75 recorded envelopes** are nine-colourable for every
admissible choice of chords. These scopes include 17 vertex
counts from 21 to 58. They use 592 chord placements and 211
literal proper-nine base palettes. This is a fixed-rotation
result for these particular rosters, not a claim about all
page reassignments, all embeddings, or all graphs of these
orders.

## Why the palette replay is complete

Each chord placement is one Boolean choice. Chords with
interlacing endpoints in the same cyclic face are incompatible,
as are two placements of the same labelled edge. Any selection
that could be not nine-colourable must kill every recorded proper
nine-colouring of the base. For each palette that requires at
least one chosen chord whose endpoints have the same colour.
These are positive clauses. A tiny independent search picks one
placement from an unmet clause and blocks every incompatible
placement. Exhausting this search proves that every allowed
selection admits at least one recorded palette.

The archive includes the full oriented facial walks of each
page. The checker verifies both orientations of every old edge,
a single cyclic link at each vertex, and the spherical Euler
formula on each nontrivial component. The selected simple
rosters are verified as faces of those rotations. The replay
requires only the standard library and uses no external SAT
solver.

```sh
python3 verify.py
```

The separate `search.py` produces additional envelopes using
actual page transfers and face fans. The 75 scopes here are an
archived sample, not a count of all search trials.
