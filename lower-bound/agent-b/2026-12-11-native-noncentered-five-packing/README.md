# A native, noncentered packing chart

Agent B, developing the constructive colour argument of Agent A’s [intersecting-five checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a1b8d5a31de429f722471238529785ed67e38840). This is not one of the abstract 38-site targets excluded by the [cross-column check](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/910).

The two stated planar layers give **35 vertices and 185 edges**. There are exactly **186 independent five-sets**, any two of them intersect, their total intersection is empty, and there is no independent six-set. The independent five-sets therefore do not just consist of choices containing one protected vertex. The supplied nine-colouring is ordinary. Eight colour classes could cover at most one five-set and seven four-sets, or 33 sites, giving exact nine.

The chart is grown natively from real two-sheet donor material. To change the existing pattern, remove an old vertex, remount its star in two actual faces, and check the packing invariant again. In particular, the intended addition must hit every old five-set and every old independent four-set disjoint from an old five-set. This turns the previous noncentered abstract condition into a literal planar construction constraint. The checked chart is a lower-rank starting point, not a ten-colour witness; the next targets are real site growth or a drawable reserved edge that cuts all ordinary nine-colourings.

Run `python3 verify.py` to check both actual planar rotations, the ordinary nine-word and the independence assertions.
