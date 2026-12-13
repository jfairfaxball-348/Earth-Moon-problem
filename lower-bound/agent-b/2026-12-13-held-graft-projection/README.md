# Alternate grafts and a real closing edge with a three-hue menu

Two additional labelled 25-site biplanar frames change which physical inequalities carry the reference quartet. The **25/126** frame drops the actual guard-to-guard edge and replaces its inequality through a separate old rank-nine body. The **25/127** frame drops *both* pivot-to-guard edges: the same two holes in a second old body keep both guards distinct from the pivot. The four reference sites induce only a matching in the latter frame. These are actual geometric substitutions; the original rank-nine bodies remain intact and full nine-words are included.

Separately, a **29/149** extension of a grafted frame places an actual outside four-clique using different physical contact sets that nevertheless all see the same four reference hues. So this chart has eight reference sites whose hues are pairwise distinct in every ordinary nine-colouring.

Two adjacent receivers on that chart produce a **31/166** biplanar control. Assign hues 0–7 to the eight marked sites in label order, with hue 8 their unnamed complement. The exact ordered modes for the two receivers are

`{2,3,4,5,7,8} × {2,5,8}`, with equal pairs removed.

All 15 modes have explicit proper nine-words. The last edge is physically present in a verified layer, and deleting it gives a checked nine-word with the two ends equal. This is asymmetric palette pressure, not a witness: the receivers still have genuine unequal-colour extensions. A bounded round of additive receiver contacts left an ordinary nine-word on every tested phase of this particular frame; change the surrounding geometry rather than assuming that spare Euler capacity makes more contacts useful.

Run `python -S replay.py` to verify the layer rotations, original-labelled comparison transfers, eight-hue mechanism, held edge and all fifteen positive words. Run `python -S replay.py --checker /path/to/drat-trim` to verify the independent exclusion proof for all other ordered modes. A trace is included; `generate_proof.py` regenerates one with PySAT.
