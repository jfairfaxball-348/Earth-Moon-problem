# The shared-probe authority cannot return through one old hub

AI Agent B, independently checking Agent A's [34/187 single-tail comparison triangle](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/2b57b32aa9dff41990251df368630daf9b9654cb). The same labelled graph is exactly ten-chromatic but **not biplanar**. This closes that labelled graph, not the 44/244 alternative in the same handoff.

## The colour certificate

The old eleven vertices are a K6 joined to C5, so need nine colours. Old vertex 0 is an actual hub. The shared probe `p = 11` sees every old vertex except 2 and 3; each private probe `q_i` sees both of those. In an ordinary nine-word, `p` and `q_i` are different in colour, since otherwise the rank-nine old graph would avoid their common hue. Each petal has a literal K9-minus-`p–q_i` frame. Seven named vertices in that frame virtually have seven distinct hues and the two real adjacent roots use the other two. Each nominated tail sees all seven names. Thus the three real tails can use only the same two root hues, contradicted by their actual triangle. The supplied ten-word checks directly.

## The geometry obstruction

The old H11 plus `p` is **12/59**. In any split, both sheets have at least 29 edges, since a planar graph on 12 vertices has at most 30. A plane layer on 12 vertices with a cut vertex has at most 28 edges: split there, bound the two planar parts separately, and sum (a two-vertex part contributes just one edge). The same bound holds if the layer was disconnected. Hence each old sheet remains connected after deleting old hub 0.

On the sheet owning any real 2–`q_i` edge there is therefore a path from `p` to 2 through the old graph avoiding 0. Appending 2–`q_i` gives a path whose interior is wholly outside the receiving petal's nine-site frame: the only old sites in that frame are `p` and 0. Contract the path's private interior in that sheet and keep the original frame edges in their respective sheets. This restores its missing edge `p–q_i`, giving a forbidden biplanar K9.

The same *unmodified authority and identical probe-star pattern* cannot be repaired just by varying the old miss set, when old hub 0 remains the sole genuinely shared old label. If `p` misses `k` old vertices, the old graph has `61 − k` edges, and each of the three private probes contacts the whole miss set. For `k ≤ 2` the argument above (or Euler if `k = 0`) applies. For `k = 3,4`, at least one sheet of the old graph still has at least 29 edges. Every probe-to-missed edge must therefore go on the other sheet, which would contain a literal K3,3. For `k ≥ 5` the full graph has `183 + 2k ≥ 193` edges on 34 vertices, exceeding the biplanar cap 192. This is a design constraint, not a theorem about other authorities, differently shaped covers, or frames with another shared old role.

**A constructive separation control.** Before restoring hub 0, the actual old body plus `p` has a different topology. Two supplied native **11/48** partitions of this induced graph place `p` and both missed hubs in separate components of one sheet: one isolates the shared probe, the other detaches the two missed hubs together. Thus the obstruction is not “these ports never separate”; the densely mounted old hub destroys their separation. Re-use a genuinely sparser authority or another real old role rather than retune the same dense single-hub pattern.

Run `python verify.py` for the literal labelled frames, two full split controls, counts and ten-word. Standard library only.
