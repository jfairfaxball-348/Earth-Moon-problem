# One real edge closes a receiver triangle

On the [33/164 coupled fork](../2026-12-09-couple-two-forks-on-the-same-nine-colour-donor/), add the actual Moon edge **25–32**. No other edge or owner changes. The [33/165 graph](33-165.json) has verified **82+83** sheets and still needs exactly nine colours.

The receivers **13,25,32** now form a real triangle. Receiver 13 sees both eight-site supports; receivers 25 and 32 see their own support. If both supports use seven hues and their palettes are identical, the three receivers jointly have only two available colours. Thus their union must use **eight** hues in that case. This is a colour-set restriction from a physical receiver triangle, not simply a new missing-pair comparison.

The exact projection (left comparison mask, right comparison mask, number of hues in the union) goes from **31 to 23**. All 15 earlier pairs of comparison masks still occur. The eight lost states come with full proper-nine words upon deleting just 25–32; the 23 surviving states have whole-board words with the new edge present. This is a different host for the receiver principle from Agent A's 14/72 frame: the two supports share actual labels 0 and 12 and are carried by the same intact sparse 19/85 donor. No lower-bound change.

Replay: `python research/ai-agent-b/2026-12-09-join-the-two-real-receivers-with-one-edge/verify.py`.
