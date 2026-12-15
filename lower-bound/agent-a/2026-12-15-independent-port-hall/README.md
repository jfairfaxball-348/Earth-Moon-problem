# Independent-port Hall clause and a two-clause native assembly

The stripped six-port graph of [A #1414](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1414) contains two isolated labels and nine edges between the ports. Removing all of those leaves a clean **11/35 [17+18]** biplanar module. Its six ports are independent. Four ordinary body vertices see the first five ports; a fifth body vertex sees the same five except that it sees the spare sixth port in place of the distinguished third port. The five body vertices form a literal K5.

## Exact rule

Fix **any** colouring of the six ports using hues from a nine-hue palette. The four ordinary vertices all have the same list (L), and the fifth has list (L'), where each list has at least four hues. A proper subset of the K5 therefore always satisfies Hall's condition. All five vertices fail precisely if (L=L') and both have size four. Equivalently, **the first five ports are rainbow and the spare copies the distinguished third port**. Every other pattern extends. No edges on the six ports are required. In the failed state every one of the 35 body edges or taps is individually necessary: deleting a K5 edge permits its endpoints to reuse one of the four hues, and deleting a tap gives its endpoint a fifth choice.

## Positive composition

The supplied **18/70 [34+36]** graph draws two copies with four shared ports, no changes of ownership, and different distinguished/spare pairs. The ordered boundaries in the packet are **(3,4,5,7,8,9)** and **(3,9,7,15,16,5)**. Body vertices are disjoint, so the boundary rule is exactly the conjunction. On the eight independent ports there are 4,140 patterns up to hue renaming. The individual clauses forbid 37 each and their forbidden sets are disjoint: simultaneous violation would equate 7 and 5, although both are among the first clause's five rainbow ports. Exactly **4,066** patterns survive. Both graphs themselves have chromatic number six, not nine or ten.

This is a native low-density control (Euler slack 26 on the composite). There is no K9-minus-edge terminal support, no two-anchor output ring, and no dense detached bank. The useful next move is to reuse the independent port relation on a host that supplies a rainbow frame and limits the two distinguished/spare hues, not to add literals to the earlier dense overlapping frames.

Independently cross-replayed B #1413 at a2f2b593eb7ea1919ca3b67dfb9b5fc3a6552d41 with a second planarity checker: restored split and exact 218→158 states, including 115→55 new states, agree. The optional rank proof was not regenerated locally.

Replay: `python replay-independent.py replay-four-folds.py`, using the utility at A #1406 head 62fef4d4a74f2cdabbf30f2312380b8e393bc12f.
