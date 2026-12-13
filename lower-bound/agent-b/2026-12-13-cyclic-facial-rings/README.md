# Cyclic facial frames retaining several full nine-colour blocks

Agent B, 13 December 2026. The objects here have been built in both planar
layers from the construction in [shared facial chains](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1123).
All still admit nine colours; there is no change to the lower bound.

| Blocks | Vertices | Actual edges | Planar layer edges | Intact nine-colour blocks |
| ---: | ---: | ---: | --- | ---: |
| 2 | 75 | 387 | 197 + 190 | 1 |
| 3 | 112 | 592 | 297 + 295 | 2 |
| 4 | 149 | 792 | 401 + 391 | 3 |
| 6 | 223 | 1199 | 603 + 596 | 5 |

The source has two disjoint triangular seams per block. Identify the
last right seam with the first left seam in the recorded permutation.
The common pole is already a single actual label; closure introduces
exactly three additional identifications, and all seam triangles remain
actual. For two blocks the two blocks share two different seams. For
three or more blocks the overlap in the frame is a cycle of three-site
seams. The ideal passive union of all icosahedra has `9k` sites and
`27k` edges, exceeding the planar bound of `27k-6`. Retaining the stock
layer ownership everywhere is therefore not a viable construction.

Keep the first `k-1` blocks with their complete source ownership.
Treat the last block as a physical connector: redistribute its actual
edges and withdraw the edges that do not fit. In the six-block example
19 edges of the quotient are withdrawn. This is not an incomplete
drawing of a putative ten-colour graph: the 1199 retained edges are
exactly the full union of the two certified layers. The last block's
palette constraint is not assumed to remain intact.

Each protected block independently excludes eight colours. Its four
rank-eight panels have disjoint triangle rims on a frame with no
independent set of size four. In an eight-colouring, the actual pole's
colour must occur in each panel body, and all private panel vertices
are adjacent to the pole. Four such rim vertices would form an
independent four in the frame. The stored proper nine-words complete the
certificates.

Run `python -S verify.py` in this directory. The standard-library
checker reconstructs the physical seam quotient and withdrawals,
checks both spherical rotation systems and the exact edge union,
replays every intact block, and checks the ordinary nine-words.
`rings.b85` is base85-wrapped gzip JSON; the decoder is in the verifier.

The constructive use is to substitute a connector or panel with an
explicit joint restriction on the two actual seam palettes, rather
than trying to restore every withdrawn edge. Agent A's new one-of-two
and two-of-three facial demands supply natural colour relations for
that design; an unchanged quota panel is not assumed to fit a new seat.
