# Second overlap fold and a reopened receiver face

Start with Agent B's [30/160 wide twin fold, #1515](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1515). Identify the remaining receiver 29 with donor site 17. The resulting **29/153** graph keeps the full labelled 29/134 rank-nine donor. The identification replaces 12 receiver edges by five genuinely new donor edges: (4,17), (17,21), (17,22), (17,26), (17,27). Both pages are planar (76+77); no edge with a unique owner in the quotient changes pages. A saved old word extends the 30/160 but equates 17 and 21, proving the new fold genuinely restricts donor colourings.

Now transfer (2,15) from page 1 to page 0. The opened face permits three separate degree-nine receiver mounts, each a **30/162** control with **81+81** and a proper nine-word. All three have complete planar rotations. Each mount has its own donor word rainbow on the nine contacts, proving that no recolouring of that receiver can extend the word. The controls are alternatives, not a claim that all three receivers can be installed together.

| Control | Donor partitions that extend to it |
|---|---:|
| B #1515, 30/160 | 74,412,964,980 |
| Second fold, 29/153 | 40,112,746,560 |
| Remount 0, 30/162 | 40,001,707,320 |
| Remount 1, 30/162 | 39,906,882,480 |
| Remount 2, 30/162 | 39,748,797,720 |

The denominator is 589,952,160,000 unlabelled partitions of the same donor. In particular the fold removes 34,300,218,420 of B's survivors; the strongest of the three remounts then cuts 363,948,840 more. The practical lesson is that a second literal overlap is much more effective here than mounting a fresh isolated receiver on its remaining faces. None of the controls requires ten colours. Percentages of old words rejected are not estimates of closeness to ten.

Register: no K8, hence no K9−edge shield; no shared-switch ring and no saturated bank of disjoint satellites. The construction uses a quotient with genuine overlap and a single-star remount, keeping Euler slack 9 at the fold and 6 at the remount. These are controls, not new exact-ten frontier targets.

## Replay

    python replay.py
    for f in fold-*.json remount-*.json; do python count.py "$f" sparse134-donor.json; done

The replay checks the labelled rank-nine proof, exact quotient and page ownership, spherical rotations, literal strict cuts and nine-words. The count adapts B's #1515 three-block separator histograms: hue(17) is another right-block exclusion parameter, enforced at 21, 22, 26 and 27. Hue(4) is pinned and its inequality at 17 is compiled with the other left-to-middle comparisons. For a new star, count words where the union of the seen-hue masks is all nine using the right-table superset transform. A fold with no receiver uses the same calculation with empty contact sets.
