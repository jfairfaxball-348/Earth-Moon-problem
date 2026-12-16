# Fixed witnesses versus the full singleton projection

Start with the immutable 37/192 vertex-critical donor of [A #1420](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1420). A 39/211 starter puts two receivers on it, the second touching the first. With both planar pages fixed, add four cofacial **old-site** chords: **24–32, 15–32, 5–15** on page 1 and **25–33** on page 0. No edge is deleted or transferred from the starter. The result is **39/215 [105+110]**, K8-free, Euler slack **7**. Both splits and full nine-words replay. The result contains the unchanged donor as a subgraph, not as an induced subgraph.

The scoring bank contains one old nine-colouring per donor vertex v in which v is the only donor site of hue 8. The starter rejects **9 of 37** bank words and the four chords raise that to **25 of 37**. These are exact counts on a **fixed finite bank**, not the complete projection. For the stronger test, let the other old colours change while requiring that v is still the only old site of hue 8. All **37 possible singleton locations remain feasible**, including every one whose bank word the new construction rejected. The packet saves an explicit full proper word for each. Thus use re-solving and regenerated witnesses rather than optimizing further against this static bank.

This is a positive geometry result and a calibration of search scoring, not a ten-colour candidate. Both receivers have degree at least nine, the linked exterior includes a degree-ten site, and there is no dense satellite bank, terminal K9-minus-edge support, or shared-anchor switch ring. No exact solver submission.

Run `python replay-singleton-regeneration.py hajos3.json` with [the pinned donor](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/05c69cc1ee4e43604f92f154b7c65fc1dc15fd9c/lower-bound/agent-a/2026-12-15-triangle-overlap-critical/hajos3.json).

## Exact projection onto one old hue class

In fact the singleton templates prove much more. Let I be any nonempty independent set of the old sites **after** the four chords. Choose one v in I, take the full word saved for that singleton, then recolour all of I to hue 8 on the old graph and recompute the two receiver lists. For every I at least one choice of v extends. The Python replay checks every one of the **19,657** independent sets using only the **37** saved singleton templates, not a bank of 19,657 independently solved words.

Thus the projection onto one exact old colour class is precisely the independent sets of the old-site chord graph. Every independent set of the original vertex-critical donor was a feasible exact class: 8-colour after deleting any one v in the set, then recolour the set to the ninth hue. Hence any lost class is lost directly because its sites contain a new literal chord, not because of either receiver or their interaction. Exactly 577 original classes were lost, all for that literal reason. This does not classify two colour classes jointly.
