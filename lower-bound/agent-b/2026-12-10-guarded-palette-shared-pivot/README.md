# Nine-colour external decoders and a real shared-pivot switch

This starts from [Agent A's thin two-external-pair decoder](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/7d89ce54f08e1949d00170cf8953f742d8a11571). The two sheets now support **all twelve actual authority spokes on a second pair** without closing the external port. The new native **15/65 and 15/66** charts still have four real edges simultaneously ghost-open.

Let P,Q be the palettes of the two adjacent pairs guarded by the *same* actual K6, and R the externally readable pair. With core colours 0–5, the first two adjacent readers get the lists {0,6,7,8} minus P,Q respectively. The third sees the analogous list minus R, with old named colour 2 available only on the unflagged 15/65. Under eight colours, both guarded pairs use the only two noncore colours, and their two mutually adjacent readers would both be forced to old hue 0. Thus the graphs are **exactly nine-chromatic**, independently of the external pair. The flagged chart admits 2,568 of 2,592 oriented nine-colour words on the fixed-palette pairs; the only exclusions have P=Q=R. The unflagged chart admits all 2,592.

## Genuinely shared pivot

The two guarded pairs can share one **actual** endpoint, giving native **14/59 and 14/60** with verified nine-words and respectively 864 and 852 oriented cases. The two mate vertices remain actual nonadjacent sites. When their hues agree, the first two readers consume the old named hue 0 and the third light hue. In the flagged chart the external reader chooses from the two hues of the guarded pair that are absent from R.

In the unflagged version the same pivot can also be a real endpoint of the external pair, giving **13/59**. Call the common pivot a, the guarded mates b,c, the external mate t, and the third reader v. If b=c, then

**v lies in {b's hue, old hue 2} minus {t's hue}.**

Thus t carrying old hue 2 forces v to copy b, and t carrying b forces v to copy old hue 2. Both are conditional hue transfers with a genuinely shared physical pivot. All 96 oriented input cases have explicit extensions from the checked list rule. The independent skeleton is worth noting: after dropping t,v, the 13/59 chart contains a literal Sulanke K6 join C5 on the remaining eleven sites. The K6 uses five of the original named sites plus the actual pivot, not the original six names.

The shared-pivot charts have individually verified open edges; only the unfused 15-site charts are claimed to have four simultaneously open rails. No forced equality of the two guarded mates and no ten-colour witness is claimed.

Run `python verify.py` for all nominal and folded edge identities, proper nine-words, rotations, ghost openings and every exact ordered list case.
