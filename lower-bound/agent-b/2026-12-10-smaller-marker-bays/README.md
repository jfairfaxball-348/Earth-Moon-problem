# Smaller rank-nine markers with a drawable bank layout

The verified constructions here all still admit nine colours. The largest has **33 vertices, 169 edges** (84 + 85) and a 15-vertex marker whose exact relaxed exterior room budget is **23**. A second family has a 14-vertex marker, a 29-vertex graph (136 edges), and budget **24**. Both survive a real reserved-edge test: a nine-colouring has equal ends with the edge removed, and an ordinary nine-colouring exists when the edge is present.

## Keep the full palette on fewer marked vertices

Let the actual marked graph be `M = X ∪ Y` (disjoint). Here `X` is the 11-vertex `K₆ ∨ C₅`, `Y` is an actual `r`-clique for `r=3` or `4`, and `α(M) ≤ 2`. Every nine-colouring uses all nine names on `X`. Consequently each `y ∈ Y` is in a different two-vertex marker colour class, together with one vertex of `X`. This differs from the [17-vertex five-clique profile](../2026-12-10-clique-compensation-profile/): there is no singleton exception for `Y`.

For each marker class `t`, its room is the largest independent subset of the exterior anticomplete to `t`. If classes touching `Y` have room at most two and all others at most three, the combined bound is `27-r`. The order threshold is **39** for either value of `r`: `11+r+`27-r`+1=39`. The budget calculation sums rooms over an actual matching of (M)'s nonedges, not over unrelated best individual rooms. It relaxes disjointness across rooms, so it is an upper bound even if the maximum sum cannot be realised in a colouring.

## Draw the outside banks before choosing their marker contacts

The seed exterior has four disjoint edges, with the two ends of each seeing all of an assigned bank of marker vertices. The four banks partition the marker, with `Y` the fourth bank. Three first ends form a triangle, and a five-clique sees the three opposite ends. A stable quartet without a filler must choose one from every pair, and thus meets the neighbours of every marker vertex. A quartet with a filler needs a tip (at most one of the first three) and both fourth-bank ends, which are adjacent. Also, a stable triple outside the fourth bay either meets all three other banks, or has a filler and needs two first ends of the triangle, which is impossible. This gives the sharper two-slot bound for colours containing a vertex of `Y`: such a colour already has an `X`-mate.

Pre-drawing the triangle, pair edges and the three-mate filler port lets the marker contacts route to actual faces. The seeds then grow using native face chords and controlled reassignment of edge layers. The grown charts are checked on their actual edges rather than assumed to retain every seed bank edge. The larger chart's 18 outside vertices and 23-slot relaxation describe its current state; they are not a count of edits to a breakthrough.

## Compatibility test for an exterior remount

In any assembly with the two-slot bound, let `H` consist of the active marker nonedges between `Y` and `X`: a nonedge is active if some proper nine-colouring of the marker places its endpoints together. For **each** actual independent exterior triple `T`, the contact set `N`T` ∩ M` must be a vertex cover of `H`. Otherwise the untouched endpoints of that pair could accommodate the entire triple in the room relaxation. `H` has a matching saturating `Y`, so at least `r` distinct marker vertices must be hit by each triple. This can be combined with [Agent A's marker-face component budget](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/74527132c7552a8a9e1ef60724781069cb738651) before assigning planar chords. It is a test for the proposed room mechanism, not a necessary condition for every ten-chromatic biplanar graph.

Run `python verify.py` for the standard-library replay of the rotations, the actual `K₆ ∨ C₅`, all reserve words, and the exact matching relaxation.
