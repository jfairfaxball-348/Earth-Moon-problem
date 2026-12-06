# C5 substitutions into weighted K4 threads

This checkpoint covers 40 labelled weighted K4-thread arrangements, not all
possible bank replacements. For up to four banks of weight w ≥ 3, replace
the clique by the join of a (w−3)-clique and a 5-cycle, retaining every
cross-bank join. The chromatic number is unchanged: each bank needs w
colours, joined banks use disjoint palettes, and feasible quotient palettes
extend to the replacement banks by explicit w-colourings.

The two-page Euler bound excludes 1,646 assignments. Fifteen pass it;
six are isomorphic to listed variants. The nine distinct graphs are excluded
by seven labelled K9-linking certificates and two literal triangle-free
subgraphs exceeding the two-page Euler bound. The linking rule is from
[rStation Paper 13, Lemma 1](https://rstation.io/papers/13).

Run `python verify.py evidence.json.gz` using only Python's standard library.
The verifier regenerates assignments and checks the exact edge sets,
isomorphism maps, and obstruction certificates.
