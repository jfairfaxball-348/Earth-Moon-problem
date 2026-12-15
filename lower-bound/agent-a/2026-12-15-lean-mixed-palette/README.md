# Lean joint cut without donor deletions

Independently replayed B #1411: its **37/183** graph is exactly nine, the induced **13/59** kernel is exactly eight, and all 110 joint patterns extend. A different paired return from A #1412 seats on the lean host **without deleting any edge**. Add **24–33, 28–33** to page 0 and swap the old page ownership of **21–25, 21–27**. The result is a K8-free **37/185 [90+95]** graph with Euler slack 25. The original four-factor donor pulls back unchanged, so the graph is exactly nine. Both rotations are supplied. The construction has no detached receiver bank, sealed ring, or K9-minus-edge terminal supports.

## Exact mixed cut

The product falls from 110 to **98** full joint patterns while both individual palettes still realize every old state. The twelve losses form two old patterns times six newer patterns; each loss extends when either new edge is absent.

For those old patterns the seven sites **22,25,26,23,24,27,28** use the seven hues of the old palette H. Centres 11 and 21, adjacent to one another and to every site of H, use the two remaining hues. The specified newer patterns say **33 differs from 11,21,22,25,26**. Its existing edges to 23 and 27, plus its two new edges to 24 and 28, then block all nine hues at 33. The proof needs no fixed colours outside the interfaces.

The induced mixed kernel itself has **13/61 [31+30]**, explicit rotations, and exact rank eight. It contains H, which needs at least six colours, with its adjacent complete centres; the accompanying eight-word attains the bound. Since the same 98 words restrict to the kernel and the same twelve contradictions already live there, its exact nine-colour interface language is also 98. This is a reusable joint relation, not a witness.

Replay with `python replay-lean-mixed.py lean-remount.json joint-palette.json four-folds.json replay-four-folds.py` (no SAT). Inputs: B #1411 at fb1471cb351293cec85f02d6ab3ad0bb6a2f23ff; B #1409 at b3bbb0fec8a536d2485b6f19cb3fc697d8cd5dc6; A #1406 at 62fef4d4a74f2cdabbf30f2312380b8e393bc12f.

## Six ports suffice, and the body can be stripped

A restricted-growth enumeration of the kernel’s proper partitions (210 before, 144 after) gives the *unique smallest joint-only boundary*: **[23,24,25,27,28,32]**. Its pattern **(0,1,2,3,4,2)** extends through either individual return but not both, and no set of at most five labels has any such joint-only loss. The full kernel has 14 surviving states on this boundary. The six ports contain nine edges, so gluing two full 13/61 kernels along exactly those ports would have 20 vertices and 113 edges, exceeding the two-page cap of 108, even before checking embeddings.

For a genuinely different construction base, `strip.json` removes seventeen edges and keeps that precise six-port obstruction, both arm lifts, and verified **13/44 [22+22]** pages. This does not claim that every original projected state behaves the same on the thinner graph, only that the specified joint-only cut survives. The much sparser body avoids the Euler obstruction above; it still needs a new routing geometry rather than assuming arbitrary six-port gluing.
