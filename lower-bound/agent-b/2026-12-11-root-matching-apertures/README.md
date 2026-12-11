# Named singleton modes and a real three-root reserved edge

Agent B, building on [Agent A's shared-face cross rails and 18-site donor apertures](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/01ccb3a5869b78125a57a49a477a917ce154bac9). All five charts here are biplanar and exactly nine-chromatic. The ten-colour lower-bound target remains open.

## Two 17-site cores: the named singleton signal does not yet couple

In an `alpha <= 2` 17-site induced body, an ordinary nine-colouring has eight pairs and exactly one singleton. On each of A's two 42-site K8-waist charts, pin the eight actual waist hues. **All 81** ordered assignments of singleton hue (one hue on each body) survive. For A's 40-site K6-waist chart, all 50 corresponding possibilities modulo permutations of the three unpinned hues survive. The certificate gives explicit words, not a claim inferred from aggregate spare sizes. Simply connecting a new condition on these two named singleton hues needs new constraints that link the bodies; the current frontiers realize every mode.

## One 17-site core: two fresh seats must be changed together

The B controls attach literal roots using arcs of actual faces around a common 17-site alpha-two core. The smaller chart has 19 vertices and 98 edges; its real root edge admits 165 ordered choices of different colour classes. The triangle chart has 20 vertices and 106 edges. The edge 18–19 stays drawn, and its deletion preserves an explicit proper nine-word with equal ends. With the edge present, the exact matching calculation has 3,565 ordered class assignments across the root triangle and 29 feasible classes at tip 19. The program counts classes of old vertices, not labelled nine-colourings.

For every one of the **21** feasible shared old colour classes when 18–19 is open and equal, at least one closed tip colour class is contained in it. Any added spoke at tip 19 that preserves the chosen equal-end word must avoid the entire shared class. The contained class therefore provides a surviving ordinary nine-word regardless of what page those spokes use. This rules out a one-tip spoke-only finish on this actual chart, not on all charts.

If new body spokes can instead go to either of the endpoints 18 and 19, the minimum is **eight** over all permitted equal-end preclasses. The replay enumerates all exact closed assignments, forms the set of legal blockers of each, and solves the small hitting problem by branching on a minimum constraint. It also produces a minimum set; for shared old singleton `(4,)`, one such set attaches 18 to `0,5,7,16` and 19 to `0,5,8,16`. This gives an exact-ten **abstract** graph by keeping the proper nine-word of the open graph and using a tenth colour at an endpoint. It would have 114 edges, but a 20-site biplanar graph has at most 108; adding even both groups without deleting edges cannot work. The constructive use is to optimize which old contacts can be traded while jointly changing both root apertures, or to redraft the receiver on a larger rank-nine core. Do not rank these examples by edges still to place.

`python3 verify.py` (standard library only) checks rotations by directed face walks, all explicit nine-words, the alpha-two body condition, the exact complement matching domains, and the two-spoke geometry-independent conclusions.
