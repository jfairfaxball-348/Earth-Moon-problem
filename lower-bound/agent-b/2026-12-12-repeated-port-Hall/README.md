# One actual K7 and one drawn edge rule out four whole six-port patterns

The [earlier six-port construction](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1027) rules out one normalized port pattern. This **15/66** construction uses its same seven actual clique sites and no extra vertices. Eleven new contacts from the six ports to the same K7, and changes of page ownership, strengthen the relation. It is not a conjunction of disconnected copies of the original tile.

The exact relation is especially simple: the two actual old edges **(1,2)** and **(4,5)** must carry different unordered pairs of colours. This is a compact counterpart of earlier native palette-mismatch constructions, not a new type of relation.

With the held edge (8,14) removed, every one of the 17 port partitions compatible with the induced port graph extends to an ordinary nine-colouring. Putting that actual planar edge back removes **012012, 012021, 012312 and 012321** and nothing else. In particular, for each of those four complete port patterns all private colours can vary; the incompatibility persists. The full graph still admits nine colours.

For a set S of private clique vertices, let B(v) be the set of colours already seen at v's real port neighbours. The union of the available lists for S has size 9 minus the size of the intersection of B(v) over v in S. Hall fails exactly when some S has at least 10 minus |S| common forbidden colours. The verifier checks the four failures from the actual adjacency lists and independently enumerates all 17 patterns before and after. This is a chromatic relation ready for native co-design; it does not establish a new lower bound.

The page ownership of rim edges differs from the original wheel tile. It is not claimed to be a plug-in replacement in any fixed embedding used for the 114-vertex mount.

Run `python -S verify.py` for both plane rotations, held-edge certificate, and exact projection.

A single common endpoint cannot be created by identifying one endpoint of each observed edge in this layout. For each of the four choices, the merged label and original site 3 are adjacent and together with the unchanged K7 form a literal K9. The clean comparison thus needs to retain two disjoint actual edges in this template. This is a restriction of the labelled construction, not of every implementation of the colour relation.
