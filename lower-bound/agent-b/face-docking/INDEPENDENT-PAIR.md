# Two disconnected degree-nine receivers on the 35/188 board

The [connected-exterior gate](../../DEGREE_NINE_EXTERIOR.md) excludes every connected degree-nine exterior on this board, so we tested the **disconnected** case. Retain the nine-contact aperture of site 35 from [A's degree-ten pivot](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/d1332f85f1c17bbdd46e1f705c013023fae34572/lower-bound/agent-a/2026-12-14-native-correlated-bridges), but remove its adjacent mate and their comparison. Mount a second independent degree-nine receiver through a different pair of face openings. The resulting 37/206 graph has **103+103** explicit planar pages, is K8-free, and has a proper nine-word.

The receivers are nonadjacent. Each rejects a proper board word precisely when its nine taps use all nine hues. The certificate supplies all four interactions of the two sets of forbidden old words:

| Board word in JSON | Reader 35 | Reader 36 |
|---|---|---|
| Restriction of full proper nine-word | extends | extends |
| First separate word | rejects | extends |
| Second separate word | extends | rejects |
| Double-block word | rejects | rejects |

Consequently the two genuinely drawable components forbid different sets of old words, with nonempty overlap, but leave some old words intact. This is a CONTROL and raises no bound. It does not contradict the connected gate. The gate does not choose a common old word for disconnected components. A third separate nine-tap aperture was not found in the sampled single-walk face lists of the tested charts; multi-boundary faces and other allocations are not excluded.

Run `python replay-independent-pair.py native-independent-pair.json` in this directory, with no solver dependencies.
