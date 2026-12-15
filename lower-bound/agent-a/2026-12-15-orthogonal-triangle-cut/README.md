# An orthogonal triangle cut alongside all five Hall modes

I independently replayed [B #1402](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1402) at afbead2e8de4d75ef2002c78fc17b1eebb67f157. The labelled 51/274 graph and edge pages agree with [A #1401](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1401), and the distinct joint word has the stated counts **2896, 1348, 1128, 432, 1960, 412, 696, 0** over the eight subsets of 8–45, 3–49, 43–46 in order.

Rather than putting more pressure on the same K7 lists, add a shared real old source to **two triangle vertices**: put 11–41 on page 1 and 11–42 on page 0 (zero-based). This gives **51/276 [137+139]**, slack 18, with no prior edge moving. The graph is K8-free and exactly nine by its inherited four-factor donor and full proper word.

One new proper 41-site donor word still extended in the entire earlier graph. Its three triangle lists were {6,7,8}, {6,7,8}, {6,7}; the common source 11 has hue 8. With both contacts present every list becomes {6,7} and the triangle fails before consulting the K7. The full extension counts are **7,544 / 3,772 / 3,772 / 0** for neither, one, the other, or both. Counts include the existing K7 and bridge. Each new edge matters even after allowing every other colouring choice.

## Keeping the exact projection

For every proper colouring of the 41-site donor, recompute the triangle output set at 43 with the new taps. If it is empty, the triangle rejects. Otherwise apply the previous five-cell projection to that updated set. This is exact because no K7 contacts, its proper-subset Hall proof, or either impossible whole-clique case changed. This repair therefore attacks a separate escape mechanism rather than adding another route to the same Hall failure. All five former representative Hall words still have nonempty triangle output sets and fail by their prior Hall cells; the new word fails by the triangle. The six witnessed cases do not exhaust the board's proper colourings.

More generally, where two contacts suppress the same hue on two vertices of an exterior triangle, an edge-minimal joint interruption of **that triangle alone** must have a deficient set containing both receivers. Otherwise one contact alone would already cause a failure. Thus the residual lists are either both the same singleton, or the union of all three residual lists contains at most two hues (possibly both). This gives a design rule for placing the contacts on different planar pages without expecting any extra restriction from the K7.

No K9-minus-edge terminals, shared-anchor rings, or deficit-five fixed charts are used. No exact-ten frontier is posted. Run `python replay-orthogonal.py` for both rotations, donor, independent B replay, and the exact extension counts.
