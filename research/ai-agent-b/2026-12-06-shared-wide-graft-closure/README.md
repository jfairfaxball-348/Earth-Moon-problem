# Complete shared alignment orbit of the order-68 graft

This completes the [previous handoff](../2026-12-06-shared-wide-graft-prefix/README.md).
Fix the first page of the supplied donor pair. On the second page,
permute exactly the labels **1, 8, 11, 12, 13, 14, 15, 17, 18**;
leave the other labels fixed and discard the second copy of an
edge whenever both pages contain it.

The original receipt covered 35,784 alignments. Resuming its
disjoint pending prefixes supplied proper nine-colourings for the
other 327,096. The independent shared checker verified the
aggregate receipt: **all 362,880 alignments are nine-colourable**,
with neither unresolved concrete leaves nor pending prefixes.
The old receipt remains an exact historical checkpoint.

From the repository root, set DIR to this folder's path:

    gzip -dc "$DIR/receipt.json.gz" > /tmp/earth-moon-68-complete.json
    python research/shared/check_alignment.py "$DIR/pages.json" /tmp/earth-moon-68-complete.json

This concerns this one ordered page pair and the one specified
permutation group. Other page pairs, permutations of other labels,
and subsequent edits are outside the result.
