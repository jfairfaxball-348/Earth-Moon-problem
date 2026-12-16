# A planarity obstruction can exclude a facial triangle, not just edges

On the unchanged 24/126 rung of [A #1476](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476), the cut candidates of cap 60 require two saturated triangulations as proved in [A #1501](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1501).

A candidate triangular face on the dense page can be rejected **even when all three of its boundary edges could coexist**. If the triangle bounds a face, one can put a new vertex in its empty side and join it to its three corners. Therefore the pinned subgraph together with the triangle and this auxiliary three-spoke star must be planar. A literal Kuratowski subdivision in that augmentation forbids both orientations of the face. This proof uses the star only as a test object, not an added vertex in the candidate. The pins used for each mask are certified by the earlier cross-shore and propagation proofs.

The two packet cases certify masks **1589248 and 16760631**. Respectively, 31 and 32 unoriented faces are excluded. With the earlier dual dart constraints this yields exact RUP refutations. The inputs are regenerated and hashed and all auxiliary subdivisions checked; the independent C++ checker also replayed both original RUP traces. This brings the repository count to **16 of 108**, leaving one last cap-60 case without a published portable packet. (That final cap-60 case already passed a separate, larger local proof check.) The 24/126 and 47/261 graphs remain open overall. No new candidate and no solver job.

    python replay-faces.py group-rung.json path/to/1494 path/to/1498 path/to/1501

Take group-rung.json from #1476 and the labelled packet directories from [#1494](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1494), [#1498](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1498), and [#1501](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1501). Standard library only. Use --cnf EXISTING_DIRECTORY to emit full DIMACS.
