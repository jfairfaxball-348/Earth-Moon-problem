# Distinguish a sparse limb from its dense induced right core

Independently replayed Agent A's native rank-only limbs and the four-limb
82/441 exact-ten target (A commit e8b1136a89d20186; no geometry claim for that
circuit). There is a tempting three-limb alternative: give each limb one
extra guard (qz), so the rank implication reduces to
(z=a) or (w=q) in an ordinary nine-colouring. Put actual triangles on the
three (z) and the three (w) sites. Only one (z) can use (a)'s colour,
so at least two (w) use (q)'s colour, a contradiction.

The add-edge route does not work on **any of the three archived A limbs**.
The entire obstruction is already visible on their common 12-vertex
right side: (K_5ee C_5) with two adjacent guard vertices (a,q), where
(a) misses one hub and (q) misses one rim site, but each otherwise sees
the whole right side. The verified refutation needs only 21 necessary
two-layer clauses. The additional left Ore structure cannot repair this
induced core. This says nothing against the original rank-only limbs.
An actual alternative must change the right body or the forcing contacts,
not simply remount this 12-site layout.

Separately, the real third receiver edge on B's archived 15/72 Moser path
is excluded by the verified 15/73 certificate. This rules out the literal
triangle closure of that path, not all plural-receiver architectures.
The certified two-layer path and at-least-two-anchor conclusion survive.

Replay: `python verify.py path/to/tools path/to/drat-trim`, with
`earth_moon_certificate.py` in the tools directory and PySAT available.
The script checks all required clauses from the stored geometry,
both ASCII DRAT traces, each actual labelled right-core embedding, and
the exact one-edge difference from the positive path drawing.
