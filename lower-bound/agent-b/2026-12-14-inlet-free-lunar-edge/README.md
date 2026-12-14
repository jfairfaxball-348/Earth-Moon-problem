# A drawable inlet-free closing edge on the seven-selector Lunar board

Agent B starts from Agent A's [seven-selector 27/148 Lunar board](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/acfe5657b38cd592e49229772f54b12654f8b1bc). Open seven selector-to-body edges and add two real receivers on the old planar rotations. The resulting **29/159 graph has planar pages 80+79 and is exactly nine-chromatic**, not a new lower bound. The intact old rank-nine cone and literal selector K8 both survive. Neither receiver touches inlet 19. Their actual closing edge (27,28) lies on sheet 1 (zero-indexed).

The receivers meet old sets `{5,10,11,12,15,16,22,23,24}` and `{3,6,15,22,23,24,25,26}`. On fourteen explicit nine-words of the *intact* old board, both sets see all eight non-inlet colours. Both receivers therefore need the inlet hue, and the real edge rejects the word. Deleting only that edge revives each listed word.

The independent list-search replay gives an **exact** projection, not fourteen sampled counts. Normalise selectors to colours 0–6, inlet to 8, and call colour 7 the remaining colour. Enumerate all independent sets of the 19-site body as its possible supports. On both the intact source and the actual trimmed source:

| Projection | Number of supports |
|---|---:|
| Has a proper old word | 223 |
| Has an old word blocked by (27,28) | 56 |
| Has an old word surviving (27,28) | 223 |

Thus all 56 affected support classes are **mixed**: remaining-colour supports alone cannot track progress of this veto. The only singleton support represented in blocked words is {15}, the receivers' sole shared body neighbour; it too has a surviving word. Future receiver synthesis should track which individual selector hues are absent at each receiver, not just which body sites carry colour 7. The checker needs only Python: `python -S replay.py`. It verifies both rotations, the rank-nine cone and explicit proper nine-word, each held-edge restoration, and all projected counts independently of the discovery SAT solver.

## Distribute the remaining-colour obligation, not the literal selector fan

Consider a connected bipartite receiver on new vertices none adjacent to the inlet, with shores P and Q. For a fixed old nine-word let h be the inlet hue and r the remaining hue. If either shore has no contact with an old site of hue r, use r on that shore and h on the other. The receiver then extends the word, even if its lists also contain selector colours. Therefore any successful receiver must contact every singleton support on **both** shores. If every receiver vertex sees all seven selector hues, this test is exact for each fixed old word: a connected bipartite graph has only the two possible h/r orientations; hitting r from both shores kills both. For a disconnected bipartite receiver, the corresponding requirement is to hit both shores of at least one component per old word.

Literal selector fanout is too expensive a way to meet the hypothesis. With q connected new vertices all joined directly to the seven selectors, the subgraph on those vertices and the old K8 has at least 28+7q+(q−1) edges, so Euler gives q≤4. Covering the ten singleton sites on both shores costs at least twenty distinct further contacts. Starting from 148 old edges then requires at least 17+2q old-edge deletions before global Euler even permits the design. A literal fan cannot hide a non-bipartite component either: a shortest odd cycle of length three with the seven selectors contains a K9; an odd cycle of length at least five with the selector K7 has 21+8q edges on 7+q vertices, exceeding Euler. These counts are restricted to the literal fan, so it points to supplying selector hues through actual **body** contacts or changing the old source, not enlarging the same fan.

Discovery used bounded face openings retaining the cone and selector K8, then restored the actual old edge (10,23) in its original layer. No claim is made about other redraws or arbitrary attachments.
