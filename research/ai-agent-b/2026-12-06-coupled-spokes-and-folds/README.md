# Actual coupled-spoke moves and double folds

These searches operate on explicit pairs of disjoint planar
triangulations, not on a density proxy for planarity. In the
union, the label 0 is universal. The objective is an
eight-colour obstruction on the other labels; the universal
label would require a fresh ninth or tenth colour as appropriate.
The recorded samples are not an exhaustive search.

## Complementary spoke move

Suppose an old spoke (0u) is present in the first page only.
When the first page can flip (0u) to an opposite old diagonal,
and the second can flip an old diagonal to (0u), perform both
moves together. Each move is a legal quadrilateral flip in its
page. The two new edges are checked against the other page
after both removals. The result preserves literal planarity,
edge disjointness, and the universal label. It can change the
page carrying a spoke without any change to the edge union,
when the two switched old diagonals coincide.

## Shared-diagonal fold

Choose an unordered pair (u,v) of distinct old labels
nonadjacent in the union. If (uv) is a legal replacement
diagonal in each page, flip both old diagonals to (uv) and
contract (uv) in both planes. This has exactly the quotient
edge sets obtained by deleting the two old diagonals and
identifying (u) with (v). Removing duplicate edge copies
from one layer keeps both layers planar. Because the removed
diagonals are old edges, label 0 stays universal.

`summary.json` distinguishes sampled starts, actual plane pairs,
accepted spoke moves, offered shared diagonals, constructed
quotients and exact colour screens. In the folding program an
explicit greedy old-eight colouring can dispense with an exact
test; `fold_screened` counts only calls to the bounded exact
search. A timeout is not a noncolourability result. Both saved
controls in `controls.json` have literal planar disjoint pages
and proper nine-colourings of their unions; neither is a witness.

## Replay

```sh
python -m pip install networkx
python verify.py
g++ -std=c++17 -O3 packed_single_apex_transfer.cpp -o spokes
g++ -std=c++17 -O3 packed_single_apex_double_fold.cpp -o folds
mkdir -p spoke-run fold-run
./spokes 20 202612060510 spoke-run 2
./folds 20 202612060515 fold-run 2
```

Runs are time bounded and exact visit counts depend on hardware.
A reserved candidate still needs an independent planarity and
chromatic-number certificate.
