# An unbounded native inequality fan from one repaired compact wing

This combines [Agent A's actual seam-change reader](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/63d0f28f3cfc7ffdd6a2e369912a4c7fd4486337) with the [native 12/59 spoke-cut wing](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1070). It uses one literal body for arbitrarily many forced nonedges rather than a different dense body for each comparison.

The body \(B\) is literally \(K_4\vee C_5\), needing seven colours. Its two actual universal neighbours \(r,z\) are adjacent, so they use two hues absent from \(B\) in any ordinary nine-word. The hub \(u\) is adjacent to \(r,z\) and to all of \(B\) except two actual sites \(a,b\), themselves adjacent. Consequently \(u\) must have the hue of exactly one of \(a,b\): otherwise \(B\) would have at most six hues. Both hub choices occur (hub matching the missed body guard in the supplied word; alternatively colour the seven outer hubs distinctly and match the hub to the missed rim site's hue, colouring the remaining rim path with two further hues).

Now attach any number of actual independent ports, each adjacent only to the three real sites \(r,a,b\). In a nine-colouring no port can use the hub's hue, even though no hub–port edge is present. **Both forced nonedges of the 14/65 chart use the identical body, cap and hub.** Each port's three neighbours form an actual triangle and exclude three distinct hues.

The supplied **14/65, 15/68, 19/80 and 24/95** examples have independently verified literal layers and proper nine-words. They need nine colours already on \(B\cup\{r,z\}\). The infinite construction keeps one port's **2+1** distribution: on its two-contact page, draw another copy alongside its degree-two path between the same ends; on its one-contact page attach a leaf. Neither operation requires the hub and a port to be cofacial.

## Simultaneous geometry is the remaining problem

Two of these fans can supply four missing comparisons in a ten-label frame. The included **30/165** graph needs all ten colours and has a proper ten-word; it has no literal K9. It overlaps the two fans with the actual corresponding four frame sites and keeps their private interiors disjoint. This is a colour certificate, **not a full two-layer split**.

There is a geometry condition on the ports, beyond individual page planarity. When every forced pair has a path in some sheet through private labels, avoiding the reader and any other frame sites, those paths within one fan can be shortened into a star about its hub. The two disjoint private wings can then restore the original K10. For the supplied phased fan layouts all four missing comparisons have such private returns, so these layouts cannot simply be welded to the frame. A geometry-first alternative needs a genuine silent return relative to the other shared sites, or a different overlap structure. Bounded rematch tests did not certify a split.

Run `python -S verify.py` to check the actual rotations, exact colour mechanism and labelled 30-site construction.
