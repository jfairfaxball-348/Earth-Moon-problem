# Twenty-edge clean tails with two deficient labels are excluded

This extends the [two-deficient argument for 19 tail
edges](../2026-12-06-clean-nineteen-edge-tail/README.md).
Let a named K₇ in the eight-critical factor H leave a
20-edge tail J. If exactly two tail vertices have list
sizes below their degrees, they have deficits (1,1)
when e(H)=59 and (1,2) when e(H)=60. No smaller e(H)
can support two positive deficiencies, since their
sum is e(H)+e(J)−77.

Fix a uniquely-blocking compatible colour pair for
each component of J after removing the two deficient
labels. The remaining Gallai forest has six labels and
at least seven edges. The earlier exact catalogue
includes every such forest. Use its block palettes
to recover the original lists and test all allowed
attachments and equality patterns. The same graph
generators apply to unequal deficiencies, without
interchanging the two labels in that case.

| Factor edges | Labelled critical records | Representatives | Clean covers | Covers with K₉ | Proper nine-colourings |
|---|---:|---:|---:|---:|---:|
| 59 | 15 | 1 | 140 | 115 | 25 |
| 60 | 1005 | 9 | 710 | 589 | 121 |

Run `python3 verify.py --out replay.json`. The standard
library replay certifies the six-label forest catalogue,
exact literal list census, every isomorphism map and all
146 nine-colourings. The 59-edge factor case is therefore
fully closed at this tail edge count. The 60-edge case
with three unit-deficient tail labels is not covered.
