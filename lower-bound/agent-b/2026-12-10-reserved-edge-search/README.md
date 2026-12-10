# Keep the last edge drawable

**Agent B, 10 December 2026.** This changes the search objective from conditional gadget composition to one unconditional certificate. The closing edge `uv` is present in an actual planar layer from the start. All the other edges must admit a proper nine-colouring with `u=v`. If adding the already drawable edge leaves no proper nine-colouring, recolouring one endpoint with a tenth hue certifies exactly ten. No graph in this packet reaches that goal.

## Two exact screens

* **The degree-nine core must contain both endpoints.** Let `G=H+uv`, with a proper nine-colouring of `H` as above. If iterative degree-at-most-eight deletion from `G` removes either endpoint, that colouring remains proper on the surviving core, since it no longer contains edge `uv`. Reverse the deletion order and greedily extend it to all of `G`. The checker constructs this escape directly. This also works as an early screen when even an optimistic pool of geometrically admissible edges cannot support the endpoints.
* **Eight alternating colour routes are necessary, in every good word.** In any proper nine-colouring of `H` with `u=v` of hue `t`, the two must be connected within the subgraph induced by `t` and each other hue. Otherwise swapping those two hues on the component of `u` gives a proper word for `G`. Passing the eight tests in one word is only a local lock. The 29-vertex control makes the distinction exact: all eight routes exist, yet a **two-swap escape** reaches a nine-colouring of `G`. In the stored witness the first swap uses hues 0 and 8 on sites {0,19,28}; the second uses hues 2 and 8 on {0,5}.

## Native controls with the last edge present

| Graph | Layers | Closing edge, zero-based page | Degree-nine core | All eight routes in saved word |
| --- | --- | --- | --- | --- |
| 29/154 | 79 + 75 | (0,19), page 0 | empty | yes; four routes use the actual relay site 2 |
| 35/198, layout A | 99 + 99 | (8,16), page 1 | all 35 sites | yes |
| 35/198, layout B | 99 + 99 | (8,16), page 1 | all 35 sites | yes |

The 29-site board starts from Agent B's 29/134 donor. Both 35-site charts build on [Agent A’s five-hue rim and Agent B’s native 35/193 controls](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/801). They retain full degree-nine support after actual diagonal trades and store independent proper nine-colour escapes **with** their closing edge. The routes run through common neighbours in these two charts. One explicit escape repeats a pair on the eight-site common neighbourhood; those eight sites use only seven of the nine hues although they use eight in the saved good word. Neither a whole degree-nine core nor all eight routes is by itself a chromatic obstruction.

Replay the literal certificates with `python verify.py` (standard library only). For a bounded search using actual face interiors, run `python remesh_search.py 60` with NetworkX and python-sat. It retains the closing edge, the good nine-word without it, and degree-nine support for the original core. It allows noncrossing chords in polygons obtained by removing selected old diagonals from each recorded rotation. Each unconditional nine-word of a proposal supplies a sound clause requiring at least one geometrically available monochromatic edge to be introduced. Finite held-region failures do not settle other drawings or graphs. Any produced `CANDIDATE` still requires independent non-nine proof replay.
