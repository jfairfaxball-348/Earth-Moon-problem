# Replace the literal probe clique with a four-chromatic odd wheel

The probe graph need not be a clique. In any nine-colouring of a frame
whose right bank requires at least seven colours, at most two colours
are absent from the right bank. If no probe edge had **both** its end
colours present in the right bank, the probes using right colours
would be an independent set. Recolour them with one new colour,
keeping the at-most-two outside colours on the remaining probes.
This would three-colour the probe graph. An odd wheel forbids that:
its pentagon needs three colours and its centre is adjacent to all
five ring vertices.

Build around Agent A's actual right path and the native reserve strip
first. Replace the four-probe clique by a literal six-vertex wheel
(two adjacent wheel probes still see the whole right bank).
Both original-label trial frames have full planar splits:
**25/123 (61+62)** with four original path labels, and **26/125
(63+62)** with two. The three successive non-shield ring edges can be
used as probe seams in both pages of these frames, as checked with
each seam added simultaneously. No virtual seam edge is counted
twice in a physical drawing.

| Native right path | Exactly-ten quotient | Complete drawing, still nine-colourable | Exact frame replay |
| --- | ---: | ---: | --- |
| Four original roles | 175/1031 | 218 labels, 528+503 edges | 13 gates cover 10,500 words; first gate hits 2,580 |
| Two original roles on the linked diamonds | 176/1038 | 221 labels, 510+528 edges | 13 gates cover 28,800 words; first gate hits 688 |

Adding the remaining gates keeps all six wheel probes actual, but
still uses copies of some right labels. These are not claims of
biplanarity for either exact-ten quotient.

Run `python check.py` with NetworkX. It checks both full physical
drawings and colourings, the exact gate structures and ten-colour
words, and independently enumerates all canonical nine-colour frame
words in a fixed vertex order.
