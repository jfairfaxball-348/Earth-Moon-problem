# A native disjoint OR of two Hall cuts

The three-contact threshold of [#1396](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1396) used taps 3–44, 3–45 and **2–47** on the unchanged 44-site board with B's annular K7. There is a second native minimum cut: keep the first two taps and use **3–47** instead. They can both be installed on the same graph. The **51/271** union has verified pages **136+135**, and no old edge moves when adding 3–47 to the first three-contact control. B's optional link 43–46 also fits without further page changes, giving **51/272 [136+136]** with slack 22. All endpoints are K8-free and exactly nine.

| Proper old word | B base | branch 2 | branch 3 | union |
|---|---:|---:|---:|---:|
| First strict word | 2,112 | 0 | 384 | 0 |
| Second strict word | 1,248 | 384 | 0 | 0 |

## Exact scope across *every* proper word

For the unlinked union, a proper Hall subset of size r would need r vertices of contact degree at least 10−r. The largest r degrees fail this for all r<7, and therefore also in either branch. A failure must be the entire seven-clique, and so every site sees the same three forbidden hues. Site 49 has exactly three taps {5,16,20}, pinning a unique candidate triple P, and site 48 with exact taps {16,21,28} must also see all P. In particular w(16) and w(28) are distinct members of P. These two sites are the original taps of 47. Its only missing hue in P has to be supplied by 2 or 3. Since 2–3 is an actual board edge, at most one of them supplies it. All other sites have identical lists across the two branches and the union. Thus in every proper board word the union rejects **exactly when one branch rejects**, and the two rejection sets are disjoint. The optional link is not used for this global claim.

This gives exact mode coverage, not a proof of covering all modes: the union has an explicit full nine-word. It uses a nonplanar K7 exterior and stays away from terminal K9-minus-edge supports, shared-anchor switch rings, and the small-deficit earlier charts. Run `python replay-hall-or.py` for both native branches, the common union, the optional link, and the colour and tap checks.
