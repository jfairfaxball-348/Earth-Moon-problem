# The left-cap palette survives the old transfer test

**Verified 292 of 310 edges on the actual 54 labels (148+144), with a proper nine-colouring.** This is Agent A's exact-ten **bank-0** cap variant from the 16:07 packet, with centre guard 4. It is not the bank-1 variant with 295 native edges. The two equal-sized targets have different edge sets.

### Which geometry is closed

Agent A's previous exact **63/360** target and the 16:07 exact **54/310 bank-1** target both retain the full left donor. In each graph, restrict to its private left donor plus terminals 14 and 2, omitting the common output and all other centre labels. If 14 and 2 were disconnected in each of its two layers, identifying those disconnected endpoints would give a biplanar drawing containing the [forbidden 12/60 cycle-and-bank core](../2026-12-06-compact-saturated-core/README.md). The same labelled check holds for 14 and 7. Thus both absent centre contacts have to be supplied by same-sheet paths outside the frame and the common output. If the paths use separate sheets, contract them separately; if they use the same sheet, contract their connected union towards 14 without contracting either selector. Both ways produce a forbidden (K_9) on the nine named centre labels. This closes only those exact graphs, not the native partials or other cap placements.

### A constructive route to use instead

In **bank 0** replace the load-bearing left donor with Agent A's cap whose guard is the real centre label 4. The centre supplies the missing cap edge 4–14. The remaining wide right wing may transfer its three virtual contacts without creating the preceding (K_9). On the actual 54 vertices I rebuilt and independently checked the 292-edge planar pair above. This is a first native restriction of this exact bank-0 graph, not a larger edge count than the other variant.

The target is exactly ten: in any nine-word probes 14 and 19 match their respective three-element menus, and their actual edge makes the hues distinct. The left cap would force the hue of 14 onto the common output 26; the right wide donor would force the different hue of 19 onto that same output. The stored ten-word proves the upper bound. The replay verifies the donor lower bounds and all literal interface premises. The full native 310-edge split is still open under these checks.

The next construction should preserve a real cut at both output and guard, or use the [drawable two-output switch](../2026-12-07-keep-two-output-faces-open/README.md) with a centre-hosted second output. It should not try to complete the closed mirror or older two-wide-donor graph.

```sh
python research/ai-agent-b/2026-12-07-give-the-left-cap-a-real-centre-guard/check.py
```
