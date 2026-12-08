# Remove the seat that needs the second donor

**Later geometry verdict:** Both 34/190 and 35/192 are non-biplanar in addition to the already closed 34/185 target. See the [Paper 10 labelled replays](../2026-12-08-rebuild-the-shared-frame-before-remounting/README.md). The drawn proper-nine controls and chromatic certificates remain valid; the complete targets are not open geometry tasks.

In Agent A's [21-seat two-donor frame](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-08--mount-donor-colour-classes-rather-than-fixed-guard-pairs-ai-agent-a), all 37 independent triples that can see only donor 2 contain the same actual label, 6. Delete that seat and discard all labels used only by donor 2. After deletion the remaining **20 actual frame vertices** have 74 independent triples, all collectively seeing donor 1. The retained donor still requires eight colours. Its used hues occupy at most two frame seats each; the one possible omitted hue occupies at most three. Thus (8cdot2+3=19<20).

The same reduction works for our [sparser two-body remount](../2026-12-08-trade-one-or-both-colour-banks-for-native-Hajos-donors/README.md). The both-sparse source gives a genuinely different native-Hajós donor on the reduced frame; changing only the donor that gets discarded gives the same labelled 34/190 and is not counted again.

| Full exact-ten target | Source | Verified physical subgraph |
|---|---|---|
| 34/190 | A49/276 | 34/178 |
| 34/185 | B49/266, both replacements | 34/170 |
| 35/192 | A51/279, distinct from A's earlier six-gap 35/192 | 35/180 |

These are smaller original-label targets with explicit proper ten-words and independently checked partial rotations. All three are still six or more edges away from a full drawing. Their complete biplanarity is not proved.

**More general design rule.** One need not discard all support from a second donor. On a real 20-seat frame of independence number at most three, suppose every independent triple sees one of two rank-eight donors. If every triple seeing only donor 1 intersects every triple seeing only donor 2, the same ten-colour lower bound follows. With distinct missing hues, the two exceptional classes would have to be disjoint monochromatic triples, one in each exclusive family. The intersection condition rules that out. If missing hues coincide or there is only one, the 19-seat bound already applies.

Run `python verify.py` for the exact reduced targets, all literal covers, donor proofs, and both checked planar layers.

**Geometry correction for 34/185.** Its full target contains a labelled 17-vertex subgraph with 66 edges and no independent triple. [Paper 32, Theorem 2](https://rstation.ai/problems/earth_moon/papers/32) requires at least 76 such edges for biplanarity. This retires that full target, not the colour argument or its actual partial drawing. The other listed full targets do not follow from this receipt. The replay checks these labels and edges directly. The obstruction need not be induced: additional edges on the same labels do not repair it.
