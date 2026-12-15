# Complementary annuli and a real exterior K6

On the 31/148 Hajós nine-colour donor, mount five new labels in two actual faces of lengths six and seven. In each page the five form a pentagon, in complementary orders: 31–32–33–34–35–31 and 31–33–35–32–34–31. Connect each pentagon to its old boundary by a triangulated annulus. A monotone walk from (0,0) to (5,L), advancing one of the two cyclic indices at each step, records the cross edge at each visited state. This supplies 5+L cross edges. The recorded allocations are disjoint and the five private vertices induce K5. Result: **36/181**, planar pages **91+90**, proper nine, K8-free.

Insert vertex 36 inside the second pentagon, with its five wheel spokes on page 1. Give it four taps on page 0, at 11,14,15,21. The six exterior vertices now induce **K6** in the actual union. Result: **37/190**, planar pages **95+95**, proper nine, K8-free. The host has much more insertion slack than the dense 37/205 relay.

On one proper old board word, the old neighbours of each exterior vertex carry the same four hues; more precisely the six available lists are four copies of {4,5,6,7,8} and two copies of {4,6,7,8}. This prohibits an extension of that word. Every one of the **15** private comparison edges is indispensable for this particular obstruction: deleting it restores 72 or 96 extensions. This is not universal; an explicit full nine-word is in the same artifact. Unlike an odd quota, this construction makes a genuinely nonplanar exterior with an internal wheel and distinct layer roles.

Replay: `python replay-annulus-wheel.py native-annulus-k5.json native-annulus-wheel.json`. No SAT solver is needed for replay.

## Preserve both earlier relay layouts

The [B detached receiver](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1385) and [A remounted receiver](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/44ff0d4ec9582e756c73a95d64c33ec4c28ac3ec/lower-bound/agent-a/2026-12-14-relocated-odd-quota/relocated.json) are not ordered by word rejection. The verified B/A extension counts on two proper board words are **0/466** and **114/0**. Replay with `python replay-relay-incomparable.py relay-incomparable.json native-odd-relay.json relocated.json`, obtaining the pinned A artifact at the link.

## Opposed second wheel

The first centre lives inside the page-1 pentagon and reads old hues on page 0. The second lives inside the page-0 pentagon, and it can read 2,3,8,15 on page 1 after a single transfer of old edge 2–15 to page 1. Both centres coexist. They share the five private rim vertices, but are not adjacent. The actual result is **38/199**, planar pages **99+100**, with an ordinary nine-word. Its exterior is K7 minus the edge between the centres.

The two colour constraints really are distinct. On the original blocked old word, the new centre alone lets 144 extensions through, while the original alone gives zero. On a second old word, the original centre alone allows 192 extensions, while the new centre alone gives zero. The combined graph blocks both and has proper nine-colourings elsewhere. Replay with `python replay-annulus-double.py native-annulus-wheel.json native-annulus-double.json`.
