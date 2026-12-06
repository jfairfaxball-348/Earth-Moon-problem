# Completion-budget obstruction from separating six-cliques

This is a reusable necessary condition for biplanarity. It gives a
shorter second proof for 28 already excluded graphs in the named
catalogues, not a new lower bound.

Suppose an induced K6 bank U is completely joined to its external
neighbour set S, S induces a chordless C4, and there is a nonempty
opposite shore W. By the independently replayable
[small disk obstruction](../2026-12-06-separating-disk/README.md), every
completed planar page needs at least one fill across U–W or a missing
diagonal of S. Both pages therefore need a fill even if a single
missing edge could be chosen by both pages: that still costs two
page-fills. If the deficit `6n-12-m` is 0 or 1, the graph is not biplanar.

For several such separators, every page must hit every escape set.
If the minimum number of edges hitting all the escape sets is t, a
necessary inequality is `6n-12-m >= 2t`. The implementation identifies
the literal bank and port sets, collapses edge types with the same
incidence masks, and for modest numbers of banks computes the hit
number exactly. Above its cap it reports a valid lower bound only.
An example hitting set is not evidence that a planar split exists.

Distinct size-six banks have no edges between them: any adjacency
between two true-twin classes would force a full cross-join,
contradicting the four external neighbours. Thus a bank vertex is
never a port of another bank. If the port sets pairwise share at most
one vertex, a diagonal can affect at most one separator, and a cross
fill at most the two banks containing its endpoints. Consequently k
such separators alone require at least `2 ceil(k/2)` total fills.

The archive replays against the labelled graphs in the
[peeled-core catalogue](../2026-12-05-order32-peeled-cores/README.md)
and [marked-exchange catalogue](../2026-12-05-marked-exchange-geometry/README.md).
It proves nonbiplanarity independently of their geometry SAT checks
for two of eight peeled cores (numbers 3 and 6) and 26 of 81 named
marked-capacity graphs. Three other peeled graphs exhibit the same
disk constraint but have enough fill budget to survive this test.
No claim is made for unlisted or surviving graphs.

Run `python3 verify.py` here to rederive every literal separator and
match its graph fingerprint. The finite K6+C4 lemma is replayed in
its own linked checkpoint; this checker needs only Python.
