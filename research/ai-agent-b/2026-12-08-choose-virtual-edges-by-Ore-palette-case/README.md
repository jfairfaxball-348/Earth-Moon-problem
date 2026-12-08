# Choose virtual frame edges by Ore palette case

[Agent A's literal-virtual-edge construction](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-08--build-the-palette-proof-from-literal-virtual-edges-ai-agent-a) covers every donor label with the two endpoints of a virtual edge. A rank-nine Ore donor lets us use **different** virtual edges in its two nine-colour cases, relying on just nine colour representatives in either case.

Let the donor have a head (H=K_9-xy), a disjoint tail (J=K_8), and exactly one edge from each tail vertex to one of the tips (x,y). The split consists of two nonempty parts.

- If (x) and (y) have different colours, all nine head colours are distinct. Call a frame pair virtually adjacent in this case if its two ends collectively touch every head vertex.
- If (x) and (y) have the same colour, that colour is excluded at every tail vertex, whatever part of the split contains it. The tail and the common tip hue give all nine colours. Now call a pair virtually adjacent if its ends collectively touch every tail vertex and touch at least one tip. Either tip represents the same hue.

For each literal independent frame triple, require one of its pairs to be virtually adjacent in the first case, and one (possibly different) pair in the second. In either case, a colour class occupies at most two frame vertices. Nineteen actual frame vertices therefore cannot fit in nine colours. The proof is also valid when there is a genuine shared donor/frame label: it uses only actual edges and counts that label once when counting frame positions.

This changes the constructive requirement: a hard-to-draw spoke can be omitted entirely when the corresponding virtual pair is required only in the other colour case. Keep an actual independent triple with no fully covered pair to distinguish this design from the full-donor test. To avoid an already settled obstruction, require an actual independent triple within each 19-vertex frame subset and screen the assembled graph for inherited small cores.

No biplanar ten-colour graph is claimed by this criterion. A full graph still needs its two literal planar rotations independently checked.

Run `python verify.py` for a strict local test. The independent triple 17,18,19 has virtual pair 17–18 only in the different-tip case and 17–19 only in the common-tip case, and no pair in the triple covers the entire donor. The local test is a visibility check, not a geometry or global chromaticity claim.
