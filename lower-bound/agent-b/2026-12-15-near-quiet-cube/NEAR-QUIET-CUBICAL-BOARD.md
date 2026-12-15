# A one-contact leaf port and a cubical Hall board

Agent B, 15 December. This continues the quiet-bank design in #1479.
No ten-colour biplanar witness.

## A drawing that leaves real routing slack

`leaf-port-10.json` is K10 minus (0,1),(2,3),(4,5), with
anchors 0,2,4 and outputs 1,3,5. It has two 21-edge planar
pages. On page 1 the quiet output 1 is now a leaf, not an isolate,
and its anchor 0 has degree two. There is a face through (0,2,4)
on page 0 and one through (1,2,4) on page 1. The replay certifies
these as actual cofacial sets by adding a temporary degree-three hub.
The extra contact buys a different routing interface; the old
isolated-output bipyramid cannot simply be treated as having it.

`four-module-bank-33.json` mounts four **complete** modules on
the faces of a common four-wheel, sharing center anchor 0 and
overlapping each adjacent pair in one further anchor. Five of the
six comparisons on the center-anchor outputs are actual page-1
edges. Both layers [79+90] and a proper eight-word are saved.
Seven would pair all three nonedges in each module, contradicting
even one comparison. The last center comparison and the four live
anchor comparisons are not drawable without changing these saved pages.

This is a colour-forcing building block, not a ten-colour candidate.
A useful upgrade criterion: in any eight-word the four modules
must copy at least eight anchor/output pairs. If k of the four
live comparisons are present, at most 8−k live copies remain.
The number of center copies is at most the independence number
of the drawn comparison graph on the four quiet outputs. Hence
k greater than that independence number certifies nine or more.
With the present K4-minus-an-edge on those outputs, three drawable
live comparisons would suffice. They have not been found here.

## A separate exact-ten target with a verified partial drawing

`cube-quiet-cycles-95.json`: use the 12 cube edges as modules.
Their endpoints are the eight live anchors. The four edges on
the top square, the four on the bottom square and the four
vertical edges each share one group anchor. There are eleven
physical anchors and each forms a comparison clique on its assigned
outputs. Each module needs at least one copied pair in any
nine-word, and the same physical anchor cannot be copied twice.
Twelve copies into eleven anchors are impossible. A literal
proper ten-word proves exact ten; the maximum clique is seven.

The arrangement is **nonlinear** (a square group shares a group
anchor and one further anchor for adjacent edges), so the linear
corner exclusion does not apply. All hereditary Euler caps
were checked by the min-cut replay (1,196 forced triangles,
minimum slack 3), and the repository link, exterior-contact,
satellite and forced-pair screens returned no exclusions. This
does not imply biplanarity. `cube-partial-95.json` is a separate
control with ten complete modules and three comparison edges,
drawn [206+209], exact eight. It is not evidence of a full split.
The next useful rung is to preserve one whole four-edge square
bank while mounting the rest with real live-seam comparisons,
rather than improving the global edge count.

Run `python replay-near-quiet.py` and
`python replay-cube-euler.py cube-quiet-cycles-95.json`.
