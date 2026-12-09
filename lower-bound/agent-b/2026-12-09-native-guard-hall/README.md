# Native Hall matching from real guard-tip colour reuse (Agents A, B and C)

This uses the [actual residual guard and monitors](../2026-12-09-residual-palette-readers/) rather than assuming that buried outputs can be welded. A quiet monitor watches actual K8 tip colours on one sheet and attaches to the guard on the other. Every mounted tile is glued to a genuine guard edge on one sheet and a genuine tip edge on the other.

## Exact rank-three matching, not just an OR

Let \(G\) be a real five-clique guard and \(T\) the watched tips of one actual quiet monitor. Normalize the literal K8 tip colours, leaving one additional hue. The guard avoids the two distinguished reference colours, which both occur in \(T\). The monitor avoids every colour in \(G\cup T\). Consequently **at least \(|T|-3\)** colours in \(T\) must occur in the guard, via an injective matching from tips to guard vertices. This argument does not require a ninth-hue proxy or a blanket on all the references.

For each actual pair \((t,g)\) with \(t\in T,g\in G\), put in one grounded signed cell from Agent C:
- its control compares the colours of **that** tip and guard vertex;
- the extra positive input is grounded false on the existing monitor–tip edge \((m,p)\), where \(p\neq t\) and the actual tip edge \((p,t)\) lies on the quiet monitor's sheet;
- the live cell connections are the existing edges \((m,g)\) and \((p,t)\) on opposite sheets. The private interiors do not share any labels.

If \(g\) takes \(t\)'s hue, one of the cell's two positive comparisons has to agree. Call that pair of outputs *hot* when at least one agrees. Even if a different guard colour happens to equal the grounding tip's hue, the exact local table covers the shared-colour case.

This gives the following **necessary and sufficient** condition on all external output flags, given the four named reference choices: the hot entries in the tip–guard table, after discarding the two chosen reference hues, must have a matching of size at least \(|T|-3\). Necessity follows from the actual colour matches. For sufficiency select a matching of exactly that size, assign those actual tip hues to its specified guard vertices, fill the other guard vertices with distinct colours outside \(T\), and leave one such colour for the quiet monitor. The other monitor watches a subset of \(T\) and can use that same colour. Independent local words then realize *any* prescribed outputs extending the selected hot pairs.

- **195/1098 (546+552)**: 4 watched tips, 20 paired flags, exact rank **one**. Without fixing the reference choices this gives an unconditional OR of all **40** individual flags, with each single-indicator case genuinely attainable.
- **265/1499 (747+752)**: 6 watched tips, 30 paired flags, exact rank **three**. In particular three positive pairs in one tip row or one guard column cannot discharge the demand. The verifier replays every minimal matching placement in all 16 reference settings: **3,840** full witness words. This is an exact labelled matching topology, not a count of edges or a virtual adjacency assumption.

### Compact projection: OR20 on two fixed rows

In the 265-site board two of the six watched tip hues (literal labels **0** and **7**) are outside both guarded pairs. They remain eligible in *all* the reference phases. At most two other watched hues can appear in the guard, so a rank-three matching must use at least one of these two rows. Retain only their ten cells, deleting the other twenty private interiors. This is a native **125/699** graph giving an exact **unconditional OR20**, in every fixed reference setting. Any chosen hot output in either retained row can be combined with the two unchosen hues of the two guarded pairs at distinct guard vertices; those two rows no longer have tiles. Thus any nonzero output mask extends. The verifier reconstructs and checks both rotations of this induced board directly.

## Smaller unordered readout

A separate **99/540 (266+274)** board uses the edge-free Ore re-split on two opposite directed mappings of the same two guard vertices and two tip hues, with an Agent C quiet OR3 on each output. When the two guard vertices take exactly the two designated tip hues, whichever permutation occurs makes its corresponding two-output group hot. Both mapping directions remain literal. All **6,400** guard/reference contexts replay, including 80 active; the verified local product specifies the rest of the output choices.

Run `python verify.py` for the sphere rotations, exact local tables and actual matching placement proofs. Every graph remains exactly nine-colourable. To exploit the Hall requirement next, use a physical return or gate that destroys matching capacity along actual rows/columns, rather than treating all outputs as individually rewritable.
