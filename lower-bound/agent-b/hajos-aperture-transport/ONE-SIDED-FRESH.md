# Turn one fresh branch into an unconditional fresh output

In Agent A's native 38/196 graft reader ([#1467](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1467), exact parent b61a14026e4a80882ce6ca7b4db5b47de46ddd6f), the seam is (7,0,8) and the bridge exits are 5 and 33. The bridge already forced one exit to use a colour outside the seam's palette, but either exit could supply that colour.

The real comparison **(7,33)** is now placed on page 1 after moving old edge **(31,32)** from page 1 to page 0. No other inherited ownership changes. This gives **38/197 [100+97]**, with explicit full rotations. Exit 33 is now adjacent to every seam vertex and is fresh in **every** nine-word. Literal whole-graph colourings verify that exit 5 can still use either the hinge hue or a second distinct fresh hue. In particular the old (left fresh, right hinge) alternative has been eliminated **completely**, not just for a selected donor word. Adding edges preserves the nine-chromatic lower bound of A's graph, and the new proper nine-word proves equality.

```
python replay-one-sided.py FRESH-CONSUMER-FROM-A-1467.json one-sided-fresh-reader.json
```

The next return cannot simply be assumed: the complementary chord (5,7) alone was ruled out at transfer radius two from the original ownership, and a two-chord version did not split within the checked radius-four screen. This is not a global nonbiplanarity verdict. The progress here is an actual directional fresh-hue port, not a witness at ten.

**Wire docking requires a real overlap.** In the displayed 38/197 pages, the other exit 5 and hinge 7 have vertex connectivities 4 and 3 respectively. A disjoint-interior split-apex wire that forbids the chord in its active page cannot join these terminals in either orientation: a same-page host path would supply the chord inside the wire. To reuse such a wire its shared wire-interior labels must meet a host vertex separator in the active page. An attempted overlap over the smallest separator `{1,2,3}` on page 1 checked all 1,980 injections of the three wire interiors into the cut and both terminal orders, with no split for the saved ownerships. This bound does not exclude a redraw or a larger shared set.
