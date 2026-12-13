# Three true old labels on every panel, and an eleven-comparison closure

We refine the [mixed 27-vertex construction](../2026-12-13-mixed-old-seam/README.md) using Agent A's soft K5-joined-to-C5 panel alongside two literal-K8 panels. A structural screen shows why the previous 27-vertex comparison portfolio will not mount, and gives a different actual overlap and a weaker comparison graph. Four labelled **26/144 exact-ten** graphs replay. The [saturation proof](SATURATION.md) rules out all four two-page splits; the old-overlap idea is not itself excluded.

## Frame ports and exact comparison rule

The outputs q,r are actual adjacent old vertices. Each of the three panels has an apex pair with a true edge, joined to every old site except q,r. The soft old body and the literal old K8 both need eight colours. With nine colours each apex pair must therefore use at least one slot hue. Optional edges from a slot to an apex remove that apex's eligibility for that hue; optional inter-panel comparisons forbid matching hues.

The projected rule is exact even with a common actual old site x in all three panels. Any frame assignment satisfying the pair demands can extend across the three old bodies: choose x outside the two slot hues and at most three outside-slot apex hues. Then each old body has eight available hues including its specified shared old sites. K8 uses them individually; K5 joined to C5 allocates five to the clique and three to the cycle, accommodating x in either position.

A valid assignment can always use precisely one slot hue per panel, by giving the other apex a fresh outside colour. Thus for each two panels and a hue, if the third panel can use the opposite hue, all pairs of eligible same-hue apices across the first two panels must be compared to exclude nine. This is a small exact design test, not a count of missing planar edges. A literal panel cannot take two optional guards in one row or column: either restores a literal K9.

## Why the old one-sided overlap cannot close this way

In the old 27-vertex baseline, the soft panel shares x with the first literal panel but shares only q,r with the second. Every sheet of the soft panel has at most 30 edges. Any sheet with at least 29 edges is 2-connected: a cut vertex costs at least two edges from the planar maximum. No soft-to-second comparison can live on such a sheet. Otherwise the soft endpoint reaches both outlets there, each time avoiding the other outlet. Contracting those outside paths and the comparison restores both missing contacts of the comparison's literal endpoint, creating K9 on its local labels.

- With zero added soft guards, the exact palette test requires all four comparisons to the second literal pair. All must occupy the one soft sheet with at most 28 edges (it has at least 27). If any soft apex reaches either outlet there, it restores that outlet to both literal apices, creating K9 by a column rather than a row. Hence both apices must be in different components from both outlets. The page then splits into two sides of size at least two, allowing at most 25 planar edges. Contradiction.
- With one added soft guard, the other soft apex is still eligible for both hues, so both comparisons from it to the second pair are necessary. Its weak sheet has at least 28 edges and is connected. Again an outlet return makes a K9 column.
- With two or three added soft guards, both sheets are 2-connected, but at least one comparison to the second pair is still required by the exact palette test. With all four guards the local soft panel already contains K9.

This rules out the prescribed guard/comparison redesigns **on the fixed one-sided overlap**, not all mixed panel constructions.

## New true overlap and exact target

Share x in **all three** panels, making the old seam a literal triangle. Within the soft panel guard q from both apices, so one must hit r. Compare both soft apices to just the unique r-eligible apex of each literal panel. Both literal panels now must hit q; compare their eligible q carriers. Depending on whether one or both literal panels have a unique q carrier, this uses either two or one comparison between the literals. Guard and comparison counts sum to eleven in either case. The saved ten-words and literal edge maps verify exactness. Two choices put x in the soft rim or in its old clique.

There is a precise geometric target. The 12/59 soft panel needs a 29-edge weak sheet and a 30-edge strong sheet. Comparisons to literal apices cannot go in its strong triangulation, which stays connected after deleting the two old shared labels to be avoided. Moreover the second literal's r-carrier already guards q. Both weak soft apices must be detached from r after deleting x and q, or an outside path gives that carrier its other slot guard and restores K9. This cut must be the genuine shared edge xq in the weak sheet: if xq were absent, outside paths through another component make it addable inside each piece, putting the sum of their planar maxima below 29. With xq present the weak page is exactly two triangulations joined at xq. This is the mounting test that led to the [saturation obstruction](SATURATION.md). A next design needs more slack in the soft local chart and a different placement of the returning probes, not superficial variants of these four fixed targets.

Run python -S replay.py for the reconstructed whole graphs and their ten-words.
