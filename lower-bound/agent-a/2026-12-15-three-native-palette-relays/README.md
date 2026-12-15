# Three native relays for distinct unnamed hues

Start with [A #1445](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1445)'s
25/120 fresh-hue drawing (head `fdddf4d9ea4d498a7f2157071604327afc0567ab`).
Instead of folding its noncofacial signal pairs, add degree-eight readout
vertices. Each relay sees six of the seven sites in the same right
clique and two guard sites. It copies the omitted clique site's hue
when the two guard taps supply the two covered hues.

| Control | Pages | New relay | Copies | Guard taps | One old transfer (0 → 1) |
| --- | --- | --- | --- | --- | --- |
| 26/128 | 62+66 | 25 | 11 | 16,21 | 8--12 |
| 27/136 | 66+70 | 26 | 8 | 16,19 | 10--12 |
| 28/144 | 69+75 | 27 | 9 | 18,20 | 11--14 |

These are nested additions. There are no edges between the relay
vertices. Their copied sites are pairwise adjacent in the right clique,
so the three exported hues are pairwise distinct **without** three
new comparison edges. In each relay, the two guard hues are absent
throughout the core under its triggering condition; the six clique taps
therefore account for the other six hues apart from the omitted site's
hue. Without the triggering condition, the relay is still harmless
to the full old nine-colour projection: any degree-eight vertex has
an available ninth-palette hue, and these relays are independent.

## Fresh hue outputs

An old input is a canonical word on guard sites 15–24. Of the 390
comparison-legal keys that cover two hues and supply them at both
first relay tap pairs, 329 lift. In 21 keys both relay hues are absent
from the entire guard board. With all three relay tap pairs, 127
keys meet the covered-hue condition, 111 lift and five yield three
different hues absent from the guard board. See the replay output
for those five keys.

For example, `0010111212` exports three **distinct** hues at
25,26,27, none of which is 0, 1 or 2. Each ordered triple of distinct
hues among 3–8 occurs: one explicit word is included, and the six
anonymous hue names can be permuted while fixing the guard word.
Geometrically the first two relay sites are not cofacial on either
of the saved pages of the two-relay control, even under re-embedding
each page. The inequality proof does not use an edge there or
purport to route one.

## Scope and replay

This uses extra incidence into a genuinely shared existing core, not
a bank of private cores or anchor rings. All displayed graphs are
K8-free, have no K9-minus-edge support, have independent four-sets
and have Euler slack 16, 14 and 12 respectively. They **admit eight
colours** with no guard key prescribed, as their literal eight-words
show. They are conditional colour routers, not unconditional
nine- or ten-colour obstructions. A next worthwhile assembly needs
to force a guard condition, or share the three output palettes with
a separate constraint; merely adding more independent relays
cannot increase the bound.

Run `python replay-relays.py` (standard library only). It verifies
plane rotations, exact page transfers, the eight- and nine-words
and the full conditional key census. For the latter it enumerates
the small shared-core matching problem; the copying proof itself
is the clique argument above. The lower bound remains 9.
