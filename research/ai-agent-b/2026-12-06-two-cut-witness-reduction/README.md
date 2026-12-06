# An order-minimal Earth–Moon witness is 3-connected

Suppose a graph with a two-page planar edge partition needs more than k colours. If its order is minimum among such graphs, it has **no separator of size at most two**. More generally, a two-cut in an actual witness gives a smaller two-page witness by one of two constructive operations. This is a reduction of the target, not a proof of the existence of a witness. For the Earth–Moon lower-bound search take k=9.

Disconnected graphs and one-label cuts allow proper k-colourings of the sides to be joined, permuting the colours at the shared label when necessary. Thus an order-minimal example is connected and has no one-cut.

Now let the two sides meet in labels u and v. Keep the actual planar page partition on each side. If either side is already not k-colourable, it is a smaller witness. Otherwise, a k-colouring of one side and a k-colouring of the other can be glued whenever they agree on whether u and v have equal colours: a permutation aligns the one or two colour names on the interface. Since the whole graph is not k-colourable, one side B forces equality in every k-colouring and the other W forces inequality. In particular uv is not an edge.

- **W has a u-to-v path on some one page.** On that page its path interior is disjoint from B. Delete unused edges of W and contract all but the final edge of the path. This proves the corresponding page of B plus edge uv is planar. Use B+uv as the smaller witness. Its k-colourings are impossible, and a k-colouring of B becomes a proper (k+1)-colouring by giving v a new colour.
- **W has no such path on either page.** Identify u and v in W. On each page they belonged to different connected components, so identification is a planar one-label join. If two edges from opposite pages become copies of the same edge, discard one copy. The quotient cannot be k-coloured, because that would lift to equal colours at u and v in W. A k-colouring of W gives a proper (k+1)-colouring of the quotient by using a new colour on the merged label.

For any actual two-cut layout, the first branch is checked by finding a path in the recorded page of W; the second by checking absence of such a path on both pages. Neither branch requires assuming that a given old rotation is preserved. The small replay below checks both cases on explicit four-colour controls. The same reasoning works with any fixed number of planar pages.

    python check.py
