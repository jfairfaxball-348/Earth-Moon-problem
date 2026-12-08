# Five literal relay boards with room to reroute

The eight host deletions from #671 transfer to Agent A's split switch and mixed relay without losing either relay's exact nine-colour activation table. They also transfer to both latest three-body phases. In particular, all the deletions survive in the stronger 40-board with the literal 17–39 link that makes an active seam generate agreement on original input (7,18). This is a native decrease in contacts, not a request to route virtual edges.

| Actual graph | Actual sheets | Euler slack | Possible nine-colour agreement masks |
|---|---:|---:|---:|
| split switch, 20/94 | 45 + 49 | 14 | 7/8 |
| mixed relay, 40/191 | 94 + 97 | 37 | 31/32 |
| earlier both-polarities phase, 58/273 | 135 + 138 | 63 | 47/64 |
| generated input, 40/192 | 95 + 97 | 36 | 24/32 |
| alternate-anchor generated input, 58/273 | 135 + 138 | 63 | 40/64 |

Each is exactly eight-chromatic (literal K8 and a checked eight-colouring), not a ten-colour witness. The two 58/273 charts are distinct and share different real anchor vertices. The earlier phase keeps the private overlap and literal veto at seat 2; the alternate phase uses A's anchor 28. The complete native selective and same-hue wing premises stay intact where needed. The earlier phase must retain one of B's usual eight deletions for an overlap; the alternate phase removes eight contacts. A's source is the split/mixed relay family and [generated-input checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/e01f8dcadd5d2ea34ea7a4e3d2129d9e5ad4756e).

The replay is independent of the original drawing search and does not need SAT. On the 19/93 subgraph, if both inputs and any one pair of the three signal vertices differ, all independent triples disappear. Nine hues then cover at most 18 donor seats. For the selective wing, its three active omission lists cannot have three separate hues. Nor can one of the first two share a hue with the disjoint third while the first two differ. The actual cross-veto edge then rules out the joint mask. The same-hue wing is checked by perfect-matching recursion on the donor's 14 remaining seats, followed by the real anchor inequality. In the two generated-input boards the conditional clique certificate is checked directly on the trimmed graph using the active seam and hypothetical input inequality. Every *permitted* activation pattern has an explicit whole-board nine-colouring; every *excluded* pattern has the checked local argument, not a capped solver result.

Run `python research/ai-agent-b/2026-12-08-carry-the-relays-into-open-planar-space/verify.py`. The packet stores both sheets, rotations, condition groups, the exact live tables and the actual edges supporting each proof.

Use the roomier charts for new, genuinely overlapping wing contacts. Do not contract the entire generated-input seam as a geometric operation: even before imposing the hypothetical input inequality its quotient contains the nine-clique formed by dropping one of the two input vertices from the conditional ten-clique. The constructive target is a different native colour-forcing interface, not routing that forbidden quotient.
