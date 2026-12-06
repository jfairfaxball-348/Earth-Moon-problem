# Shared aligner handoff: order-68 graft

The first donor page is fixed. The second permutes exactly these labels:
**1, 8, 11, 12, 13, 14, 15, 17, 18**. The input is a fresh
order-68 graft, not one of the previously checked small donor pairs.

The shared checker independently verified the bounded prefix receipt:
**35,784** alignments are explicitly nine-coloured; **327,096** are
still pending, with **no unresolved concrete leaves**. This is not a
complete orbit, and none of the pending prefixes has a verdict.

From the project root, set DIR to this checkpoint's path:

    gzip -dc "$DIR/receipt.json.gz" > /tmp/earth-moon-68-receipt.json
    python research/shared/check_alignment.py "$DIR/pages.json" /tmp/earth-moon-68-receipt.json

To resume, choose a prefix from the receipt's pending list and pass it
as comma-separated targets. Keep the original pages and group order:

    python research/shared/page_alignment.py "$DIR/pages.json" --group 1,8,11,12,13,14,15,17,18 --prefix YOUR_TARGETS --nodes 1850

This uses the [shared donor-page runner](../../shared/README.md).
Page permutations can alter contacts to vertices outside the group;
the fixed-root eight-port insertion exclusion does not cover them.
