# Colour-aware face occupancy closes every seven-cycle on the fixed drawings

Keep one of the 163 paired sphere rotations of the labelled order-38 root and its 193 edges. The same literal old nine-colouring extends across any new unicyclic component whose cycle has length seven. Arbitrary trees attached to the cycle can be restored. This does not allow arbitrary old re-embedding or cover connected components with several cycles.

## Why the old face colours matter

The old palette leaves at least two colours available at each new vertex. An odd cycle fails to extend only if every cycle vertex has the same exact two-list, so all vertices must see the same seven old colours. Call that set T. On either page each connected component of the restricted new cycle lies in one old face. At every new vertex, the boundaries of the two chosen faces already have at most seven old colours between them; to supply its contacts they must have union exactly T. In particular all selected faces have boundary colours inside T.

Let r be the cycle length. The cycle and its contacts add at least 8r edges against a 6r increase in the two-page Euler capacity. The old total face excess is 23, so at most 23−2r remains. Consequently the distinct occupied old faces must have total excess at least 2r, where a face of boundary length B contributes B−3. In a pure-page cycle, the side of the new cycle opposite the connected old page contains no old vertices or spokes, giving an additional r−3 excess and increasing the required occupied total by that amount. If a page is disconnected, it can be connected without altering the retained empty old faces or this new-only face; the original deficit is at least the resulting face excess.

For every dihedral cycle page word and target T, the finite search tries page-component face colour masks subject to the union condition at each cycle vertex. Each old face counts only once in the occupancy sum. With several requests for the same face colour mask, use the largest available face excesses first: indices with the same colour mask have identical compatibility and this choice maximizes the sum. If that mask has fewer faces than requests the surplus requests contribute zero, allowing shared faces in the relaxation. No cyclic-order or simultaneous drawing restriction on a selected face is needed for the exclusion.

| Cycle length | Drawing × page-pattern scopes | Ruled out | Still compatible with this relaxation |
| --- | ---: | ---: | ---: |
| 3 | 652 | 122 | 530 |
| 5 | 1,304 | 1,292 | 12 |
| 7 | 2,934 | 2,934 | 0 |

All 1,304 seven-cycle drawing × page-edge-count scopes therefore close. Only twelve five-cycle patterns remain, on drawing IDs 47, 50, 125 and 130. A compatible row is not a drawing or a candidate witness. The checker uses a separate component merger and exhaustive mask assignment with a remaining-face upper bound, and checks every receipt status.

    python search.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json --out /tmp/cycle-mass --seconds 180
    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json status.json.gz
