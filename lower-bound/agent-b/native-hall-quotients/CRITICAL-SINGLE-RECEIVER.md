# One receiver and a 17-site eight-critical core explain the two-class cut

The joint colour-class restriction from [B #1434](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1434)
does not need either the second receiver or the comparison edge.
Keep only sites 0 through 37 in A #1431's unchorded starting control.
This gives the literal **38/201 [99+102]** K8-free split, with 15 units
of Euler slack. It inherits the old 37/192 nine-critical donor and has a
proper nine-word. Site 37 taps **10, 11, 12, 20, 21, 30, 31, 33, 35**.

Here is the useful reduction. If an old colour class is prescribed
**exactly**, none of the other old sites can use its hue. A new site
touching that class cannot use the hue either. In particular, for a
single new site touching each of two prescribed exact old classes, the
restriction extends precisely when the graph left after deleting both
classes is seven-colourable (the prescribed classes must be disjoint
and independently legal). The two names can be restored afterward.
This is about exact colour classes, not merely forcing some sites to
be monochromatic.

In our packet the prescribed sets are **{2,13,21,32}** and **{10}**.
Site 37 touches them at 21 and 10. Deleting the five prescribed old sites
leaves a subgraph containing a native **17/67 [30+37] eight-critical**
core. The checker verifies its inherited pages and proper eight-word,
checks all 67 proper seven-words after single edge deletion, then
exhausts the seven-word search with a literal K7 fixed. Separately,
every one of the nine receiver taps is essential to the original
restriction: nine saved full words reinstate the two prescribed classes
after deleting exactly one tap each. No new lower bound follows.

This gives a compact object to mount elsewhere: if two old hue classes
reserve colours against its old vertices and against the new site,
then a 17-site obstruction already suffices. The reduction does not
assume that the rest of the donor has a unique colouring.

Independent A #1435 audit (head `f7a23e570e7a0f0e9d4b272ab8b8d76378f76ed5`):
all 197 singleton words replayed; all 20,234 one-colour classes on its
two critical-donor controls and 59,075 on each of its three ladder
controls are accounted for, in agreement with the distinction between
single and joint projections.

Replay (NetworkX):

```sh
python replay-critical-class-single-receiver.py hajos3.json \
    critical-class-single-receiver.json critical-eight-residual.json
```
