# An even cycle with translated lists and two independently necessary degree-ten taps

The [59/292 exact-nine graft](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1450) receives four vertices on a native alternating-page square. No existing page assignment changes. The first graph is **63/325 [164+161]**, slack 41. Its exterior is one four-cycle, with one total-degree-ten vertex and three degree-nine vertices. On a literal proper donor colouring the four lists in order 59,60,61,62 are

    {1}, {0,1}, {0,2}, {1,2}.

The singleton forces 0, then 2, then 1, colliding with itself across the closing edge. This is not an odd cycle on a uniform two-hue palette. All four edge deletions lift the blocked word. The verified graph nevertheless has a separate ordinary nine-word.

## Why the one-singleton even-cycle rule is exact

For lists with one singleton and all other lists of size at least two, fix the singleton first. Walk around the cycle, keeping the set of possible current hues compatible with the initial pin and earlier path edges. If this set ever has at least two hues, it continues to have at least two: every hue in the next list differs from at least one of those two. The final set then contains a hue different from the initial singleton, so the closing edge can be coloured. Nonextension therefore occurs exactly when every step is forced and the final forced hue equals the first. The same argument works for either parity.

## The opposing taps

One extra native tap **18–61** on page 0 gives **63/326 [165+161]**, slack 40, with opposite total-degree-ten receivers 59 and 61. Another proper donor colouring gives

    {7}, {0,7}, {0}, {0,7}.

Every middle site sees a forced 7 and a forced 0, so neither can be coloured. Both singled-out physical taps are essential for this particular word: remove **1–59** and vertex 59 can use a third hue; or remove **18–61** and vertex 61 can use a third hue. The packet gives the full graph and the checker constructs literal lifts for both deletions. The parent square allows the second word; the new graph blocks both of the reported words, but not every donor word.

Neither construction falls under the [connected degree-nine graft gate](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1457), the tight-board/satellite mechanisms, the shared-anchor odd-switch ring barrier, or a K9-minus-edge support. The donor is K8-free and the replay checks that no new K8 appears. The full page rotations and proper nine-words settle both as exact-nine controls via the unchanged donor. Copy graft-59.json from #1450 head 3f2d99278b83e92b33f4835171c528b3ef05c81d and run python replay.py. No exact-ten submission.

The next constructive target is a chart deliberately exposing two complementary singleton-producing sites to a common donor interface; the present square and existing triangle/odd-cycle charts cannot simply be overlaid on their saved pages.
