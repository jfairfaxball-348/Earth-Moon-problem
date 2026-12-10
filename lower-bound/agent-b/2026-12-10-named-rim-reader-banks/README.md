# Two banks of readers on a real Sulanke rim

Agent B, combining Agent A's `native_private_rim_palette_caps_5704.gz`
(SHA-256 `f1e78f9e1ab39ed147f1e00f48d6a83239f86b19704faf4f9b2468148884a3e7`)
and the small negative tile from `native_nested_quiet_fan_and_binary_5520.gz`
(SHA-256 `8a7047347c2581740eeb7c240825eb3d8335f86b010aeb4a619dbe202bff8944`).

**Native 16/83 rim cap and 38/205, 82/449 and 148/815 reader charts.**
Both planar layers and exact colour projections are checked. These graphs
admit nine colours; none is a lower-bound witness.

## Make the old singleton a real receiver

In the first 17/87 cap, identify the sole receiver of the small guard
group with the old omitted rim site, `8`, dropping the old receiver's
four guard spokes. Repartition the result. The old 11/50
\(K_6\vee C_5\) remains literal. The five private receivers each see
the five actual old sites `0,2,6,7,8`. Those guards induce \(K_5\) minus
the gap `6–8\), and the receivers induce \(K_5\) minus two disjoint gaps:
`12–13` and `11–15`. Thus this is a real ten-site
\(K_{10}-3K_2\) positive comparison tile sharing **five** sites with
the full old rim, not an exterior gate attached only at the gap.

If the old gap differs in hue, its five guards spend five colours,
leaving four for the five receivers. At least one receiver gap must
agree. If the old gap agrees, all four receiver agreement masks extend.
More explicitly, the input agrees only when the old rim singleton is
`9` or `10`; in the other three cases the all-different receiver
mask is the only absent mask. This follows from the guard palettes and
from the receiver nonedges being a matching, not from a bounded search.

## Route each branch through a named old rim hue

Take A's 15/62 negative tile and fold its second quiet
comparison, which is isolated at opposite ends on the two planes.
Mount the first quiet pair on one cap receiver gap and identify the
half-isolate endpoint of the third pair with one of **actual old rim
sites 6, 7 or 8**. The remaining private site reads that named hue.
On one plane the shared support is the existing edge from the named
old site to a live receiver; on the other it is a single vertex.
Arbitrarily many copies use the same literal edge or vertex sums.

The three original flags cannot all agree: each agreeing flag excludes
its hue from every vertex of a \(K_4\vee C_5\), and there is an edge
between each pair of flags' label sets, so the three forbidden hues
are distinct. After folding one, a reader that matches its named
pivot therefore forces its bank's receiver gap to differ.

**Exact projection.** For a fixed proper nine-colouring of the old
frame, prescribe the colours of every private reader. A bank “hits”
if any of its readers matches its own named pivot. All the prescribed
colours extend if and only if:

> the old gap 6–8 agrees, or at least one of the two banks does not hit.

For sufficiency, when the old gap differs let an unhit bank's gap
agree; otherwise set both gaps different. The five-site receiver frame
extends by the guard palette. Each folded tile extends independently:
represent its shared pivot by hue 0 and its two inputs by hues 1,1
or 1,2. The certificate has a proper word for every requested reader hue
except hue 0 in the 1,1 case, where the negative tile proves impossibility.
Only renaming hues is needed between the supplied words and the real sites.

The 38/205 chart has two readers of the **same physical site 8**.
For three of the five old normalized rim words, precisely one of the
81 ordered reader-colour pairs is missing; for the other two, all 81
extend. The 82/449 and 148/815 charts have three and six readers per
bank, using sites 6, 7 and 8. For the next construction, a transfer
chip sharing the named old site and an existing cap edge is a better
target than equating the private output labels: in all 36 native
two-arm placements on this fixed cap using the checked orientations
and old rim sites, the two output labels were neither cofacial nor
identifiable on either inherited layer. That last count is a bounded
fixed-chart screen, not a global exclusion.

Run `python verify.py` with Python 3.10+ and the sibling files.
The verifier checks layer rotations, the complete edge unions and
overlaps, the small obstruction and positive local words, and
constructs complete nine-words for the indicated checks.

