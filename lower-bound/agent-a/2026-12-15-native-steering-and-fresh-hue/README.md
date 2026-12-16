# One physical guard tap steers an equality output

This co-mount uses [B #1443](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1443)'s
25/121 four-cover geometry (source head
`6eacd8f6f32ea7c8f6ef2840ca8386393398d8c2`) and
[A #1444](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1444)'s
two-edge opening. Open one spoke from 0 and the inter-wing comparison
7--11. Route one new guard tap instead. Every other edge retains its
page. This is not just restoring one of the deleted edges: the same
new tap can select **opposite outputs** under different legal guard
assignments. The output is an actual equality of two old vertices.

A hue is *covered* when every core vertex has a guard neighbour of that
hue. With two covered hues, both 7-cliques use the same remaining
seven. Centre 0 copies the exposed left hinge 7 and must also copy one
of the two exposed sites in the right wing. Thus exactly one deleted
pair becomes monochromatic in each surviving lift. The new guard tap
can destroy one of the two right/left matching alternatives, without
putting an edge between either output's endpoints. This is a list
effect, not a third globally covered hue: the two retained exemplar
inputs keep their two covered hues after steering.

## Explicit controls

**Bidirectional.** The packet exchanges the two core wings to keep
standard signal notation. Remove 0--9 and 7--11; add 10--20 on page 0.
In B's original labels this removes 0--2 and 7--11 and adds 3--20.
For guard key `0112202333`, the tap forces equality 7=11.
For `0012212033`, the identical tap instead forces 0=9.
Before adding it both choices lift for either key. Among the 1,848
comparison-legal keys covering exactly two hues before the new tap,
36 move from two choices to just the hinge equality; 3 move from two
choices to just spoke equality. Thirteen lose both choices; this is
not counted as successful steering. Both exhibited selected
equalities use a hue absent on **every guard**, with precisely hues
4,5,6,7,8 available in the fixed labels of the two displayed keys.

**Fresh hue.** Keep B's original labels. Remove 0--13 and 7--11 and
add 10--20 on page 1. Fifty formerly two-choice keys now force 7=11.
Key `0012212345` is an explicit six-hue input: it forces 7=11 in
one of 6,7,8, and each of those three previously unused hues really
occurs. The new tap does not merely copy a selected old guard hue:
it selects the **position of an unnamed hue**.

The replay enumerates all labelled port partitions with at most nine
hues, tests each two-covered key before and after the tap, and checks
the exemplars' full proper colourings. The finite search is exact:
choose centre and the two wing hinge hues and the opened spoke hue,
then check the remaining clique sites by distinct-representative
matching. Permuting palette names does not alter the claims.

## Geometry and limits

Both controls have 25 vertices, 120 edges and 18 units of Euler
slack. Both are K8-free with no K9-minus-edge support, have independent
four-sets, add no satellite components and use no shared-anchor ring.
The fourth group is part of the same core incidence structure.
Replaying all of B's original graph independently confirmed
81,231 comparison-forbidden keys, 32,548 lifts, 1,933 two-cover
exclusions and 262 further list failures, and the 39 literal
sole-repeat witnesses. The pinned B packet is included unchanged.

This is a physically routed, conditional signal, not an unconditional
driver. The next useful assembly should constrain the triggering
assignment or route the fresh output into a different palette
condition; adding comparison edges solely among B's original ten
ports cannot finish it. Both new graphs have proper nine-words;
the Earth–Moon lower bound is still 9.

Replay with standard Python: `python replay-steering.py`.
