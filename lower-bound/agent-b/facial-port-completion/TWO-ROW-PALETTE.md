# Seven distinct cells in a native two-row palette rectangle

Start from the [four-port two-donor assembly](FACE-PORT-COMPLETION.md).
Remove three comparisons outside both 29/134 donors, (0,12), (10,14),
and (29,40). Rephase the remaining chart and put in seven real new edges
between its private wings. The resulting **54/298 [147+151]** is
K8-free and admits a proper nine-word. Both literal nine-chromatic
donors remain.

The two packaged local words agree at the four shared sites, where they
use four distinct colours. Their seven new comparisons hit seven *different*
cells of a 2×4 forbidden rectangle in the free palettes:

| Left hue | Right hues it cannot match |
|---|---|
| 4 | 5, 6, 7 |
| 5 | 5, 6, 7, 8 |

The missing cell is (4,8). Both rows retain allowed assignments, as do
all columns. Of the 120 permutations of the private palette exactly
**six** can align this pair of words: left hue 5 must match right hue 4;
left hue 4 must match right hue 8; the other three names can permute.
There is no fixed-hue clash. This is not a closed Hall rectangle and is
not a ten-colour witness. The value is that two distinct rows have
geometrically realized constraints rather than one isolated hub.

## Static endpoint gate

For five free hues with no zero row or column, [the Hall budget](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1524)
says eight comparisons can obstruct a matching only if their colour pairs
are exactly a 2×4 or 4×2 forbidden rectangle. The small independent screen
tests whether the graph endpoints can even support that pattern.

For a 2×4 rectangle, split the left vertices of the eight edges into two
independent classes, each owning exactly four edges. Each row must have
four distinct right endpoints. Match the first four to the second four:
shared right vertices must match themselves, and two distinct right
vertices can match only if they are nonadjacent. This is necessary and
sufficient for an assignment of rectangle hues **at the endpoints**,
because the matched pairs define the four distinct column hues. Swap the
two sides to test 4×2. Passing does not guarantee a full donor colouring,
a planar split, or failure of global nine-colourability.

Replay with:

    python endpoint_rectangle.py
    python replay-row-frontier.py

## Closing the rectangle by redrawing

The initial 54/298 chart admits the six alignments above. It has no room
for the chosen eighth comparison in its unchanged page assignments.
Rephase eight old edge owners on the right wing and insert **(22,40)**.
The resulting **54/299 [148+151]** realizes the missing (4,8) cell while
retaining all seven previous cross comparisons. Its two distinguished
left hues now both have the single remaining allowed partner (right hue
4). There is no empty row or column. The two fixed local words therefore
cannot be aligned in **any** of the 120 ways, while deleting any one of
the eight comparisons allows exactly six alignments. The packet contains
a proper nine-word after each deletion, as well as a proper nine-word
of the entire chart. The effect is genuinely multi-hue, but only on
this pair of local partitions.
