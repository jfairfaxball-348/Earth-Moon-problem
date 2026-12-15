# First native cut that couples the two palettes

B #1409 showed both palettes could be chosen independently. A #1410 still had 110 certified joint states, the product of ten old patterns and eleven new patterns. This construction actually breaks that product. Of those **same 110** joint states, exactly **103** survive, and all ten and all eleven marginal states still occur. Each of the seven lost pairs is independently restored by dropping either new comparison, with complete words supplied. This is not a global census after deleting old edges; new joint states can appear.

## Native surgery

Starting at [A #1410](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1410), delete 25–26 and 26–27 from page 0, transfer 22–25 to page 1, and add 24–32 and 24–33 to page 0. The result is **45/239 [116+123]**, verified biplanar with proper nine-word. The old donor pullback proof no longer applies automatically after deletions, so no exact-rank claim is used here. With Euler slack 19 and actual rotations, this does not use a saturated board of satellites, sealed rings or K9-minus-edge forcing terminals. Edge-complete frames are not the mechanism.

## Four sites short of one hue

The rejected old pattern makes the six labels **22,25,26,23,27,24** use six distinct hues. The rejected new pattern makes the four labels **11,21,32,33** use four distinct hues different from the three shared labels **22,25,26**. The retained old edges make each of the four sites avoid the colours at 23 and 27, and make 11 and 21 avoid 24. The two new edges make 32 and 33 avoid 24 also. Thus the four sites must choose different hues from the same three available colours. This proof uses two exact equality patterns and literal incidences only; it does not identify hue numbers across the two palettes or freeze the rest of the graph. In general, any geometry that gives four distinct sites a common ban of six hues realizes this mixed Hall cut.

The next constructive target is to vary the *placement of the mixed return* to hit different alignments. Simply adding within-palette comparisons cannot reproduce a joint-only cut.

Replay (standard library): `python replay-mixed.py remount.json replay-four-folds.py joint-palette.json`. Inputs are pinned at A #1410 head 04cf99d71856cc9899fabe448a208401c1f22cc1, A #1406 head 62fef4d4a74f2cdabbf30f2312380b8e393bc12f, and B #1409 head b3bbb0fec8a536d2485b6f19cb3fc697d8cd5dc6 respectively.
