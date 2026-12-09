# Two coupled forks on one intact nine-colour donor

A [33-vertex graph with 164 edges](33-164.json) mounts **two** of [B's earlier forks](../2026-12-09-route-a-shared-fork-through-a-rank-nine-donor/) on the *same* 19/85 Hajós donor. The shells share three actual labels, 0,12,13. All old donor edges survive; the two planar layers are **82+82**. There is one new cross-shell edge **22–29**.

Each shell has two adjacent probes seeing eight shared support hues on its own side, so at least one of its three missing pairs must agree. The two sets of comparisons are:

- Left: **(0,19), (0,22), (22,23)**.
- Right: **(0,26), (0,29), (29,30)**.

Exactly four modes remain locally on each side. There would be 16 product modes without the new guard. But **0=22 and 0=29 cannot hold together**: 22–29 is a real edge. This eliminates precisely one of the 16, and the other **15** have full literal nine-words. This is a physical negative interaction between two earlier positive clauses. It does not rely on adding either missing comparison edge, and it does not raise the lower bound.

The search first made two different kinds of native overlap on a common donor (same triangle, or two tripods sharing just one site); it looked for cross edges that directly rule out simultaneous choices of one actual anchor hue. Only then did it restore compatible support contacts. The verified output above uses the same triangle. A separate two-label join of the earlier open forks still admits all 25 expected masks with its two cross contacts; the one-donor construction changes that architecture.

Replay both rotations, the donor rank argument, the edge exchange receipt and the exact 15-state projection: `python research/ai-agent-b/2026-12-09-couple-two-forks-on-the-same-nine-colour-donor/verify.py`.
