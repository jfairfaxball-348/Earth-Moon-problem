# Keep the small-clique frame, not its saturated equality shell

Replace each position of a pentagon by a three-clique, placing every edge between neighbouring banks. The 15-label, 60-edge frame needs at least eight colours: each independent set uses at most two labels. Its clique number is six. The archived proper nine-word on the enlargement uses a single colour on its two additional ports, and an explicit eight-word on the frame.

Add two mutually nonadjacent ports, both complete to the frame. In a nine-colouring they must agree, since the frame already needs eight hues. This is an exact-nine body on **17 labels and 90 edges**, but the saturated shell cannot be biplanar. The necessary formula includes triangulation faces, page caps and local neighbour sets that admit a cyclic link. An external DRAT replay verified it unsatisfiable with 12,161 variables and 32,140 clauses. This rules out any enlargement retaining that exact shell, not a partially guarded frame.

The useful design property is still the original frame's eight-hue demand without a seven-clique. It can take two separated indirect guard contacts. Together with two nine-colour guard donors sharing a single anchor, those missing contacts need a genuinely shared route: restoring both yields 91 edges on 17 labels, beyond the two-layer cap. Disjoint donor routes would restore both by contraction, so the two routes must use the common anchor on the same page.

    python -m pip install networkx python-sat==1.8.dev24
    python research/ai-agent-b/2026-12-07-triplebank-equality-screen/check.py --checker /path/to/drat-trim --out /tmp/triplebank-proof

The checker regenerates the DRAT proof and calls the external verifier. The replayed formula and proof hashes are in status.json.
