# Positive matching pressure through a genuinely open two-option cap

Agent B, using Agent C's [literal OR3 crown](../../agent-c/2026-12-09-cyclic-clauses/README.md)
and the re-embeddable [positive cyclic crowns](../2026-12-10-overlapping-positive-crowns/README.md).
These are native two-layer controls which admit nine colours, not lower-bound witnesses.

**Open positive transfer, 11/43 (24+19).** Start with K10 minus three disjoint
comparison pairs. On one sheet a chosen pair `r,t` is disconnected. Add an
actual leaf `l` at `t` on that sheet. The output `r,l` is now in distinct
components on each sheet (the new leaf is isolated on the opposite sheet).
Whenever `r,l` agree, the real edge `t,l` makes `r,t` differ. The other
two omission comparisons cannot then both differ in a nine-word. Thus a
single open agreement yields a **positive choice between two comparisons**,
not an exact equality on a sealed pair. All seven allowed modes have words.

**Cyclic cascades, 65/307 and 59/301.** Mount the six open outputs on the
six actual omissions of a crown K11 minus C6. A lobe is active if either of
its two private comparison pairs agrees. Exactly those twelve-bit masks
whose active positions contain a two-edge matching of the complement
cycle are possible, a total of 4,023. The 59-vertex variant also shares one
control endpoint per lobe with the same actual original crown vertex (6).
Only one alternative per lobe is grounded; the other is genuinely private.
The equality of all grounded marks means a common actual vertex, not a
choice of colour names.

**Two named banks, 308/1573 (865+708).** Start with two K6 banks and a
universal adjacent reserve pair, i.e. two K8s sharing their real reserve
edge. The reserve hues are distinct, and each bank uses six of the seven
remaining hues. At least five bank-to-bank pairs therefore agree, and
these form a matching. Mount an actual positive cap at all 36 possible
row/column positions. Three rows ground one option at the first reserve,
two at the second, and the last row leaves it private. This layout is
possible after co-designing the duplicated *face witnesses* and then
removing the duplicate edges; the final certificate is edge-disjoint.
Every nine-word activates a matching of at least five cells, which
includes at least two rows assigned to the first reserve and at least
one assigned to the second. This does not force the grounded alternative
rather than the private one.

Conversely, for any active-cell mask supporting such a matching, give each
matched pair a common colour and all classes distinct colours, then
permute each cap's local word to align its two or three prescribed sites.
No further cross-lobe constraint arises in these assemblies. The checker
constructs nine-words for all 4,023 masks on both six-cycle cascades and
for each of the 5,040 size-five or size-six matchings on the banks.
The next constructive target is a capacity constraint on **whole
activated cells**, across both choices, rather than a count of missing
row-column edges or a bound only on the grounded alternative.

Run `python verify.py` with standard Python to replay the two complete
rotations and the exact colour arguments.
